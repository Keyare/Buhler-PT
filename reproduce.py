"""PT3.51 numerical verification and original graphics; Python 3.10+ stdlib only.

All inputs are illustrative and dimensionless. No experimental force is fitted.
Run from any directory: python reproduce.py. Outputs are written beside this file.
"""
from __future__ import annotations

import csv
import json
import math
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent
SQ6 = math.sqrt(6.0)


def require(condition, msg):
    if not condition:
        raise AssertionError(msg)


def logistic(s):
    return 1 / (1 + math.exp(-s)) if s >= 0 else math.exp(s) / (1 + math.exp(s))


def b_gate(u, beta=1., delta=1.):
    return 2 * math.atanh(math.tanh(beta*u) * math.tanh(delta))


def rotor_w(u, v, lam, order=24):
    # c_n coefficients of (1-u*t^2-v*t^3)^(-1/2). The orientational
    # partition functions are sum c_n (+/-lambda)^n / (3/2)_n.
    c = [1.0, 0.0]
    term = 1.0
    plus, minus = 1.0, 1.0
    for n in range(2, order+1):
        cn = (u*(n-1)*c[n-2] + (v*(n-1.5)*c[n-3] if n >= 3 else 0))/n
        c.append(cn)
        # Explicit product avoids dependence on special functions.
        term = lam**n / math.prod(k+1.5 for k in range(n))
        plus += cn*term
        minus += (-1)**n*cn*term
    return math.log(plus)-math.log(minus)


def invariants(z, sites, tags, angles=None, amplitude=.25, ell=1.):
    if angles is None:
        angles = [0.]*len(sites)
    a = [amplitude*math.exp(-abs(z-s)/ell) for s in sites]
    y = sum(ai*ti for ai, ti in zip(a, tags))
    xx = sum(ai*math.cos(2*psi) for ai, psi in zip(a, angles))
    xy = sum(ai*math.sin(2*psi) for ai, psi in zip(a, angles))
    r2 = xx*xx+xy*xy
    return (r2+y*y)/2, y*(y*y-3*r2)/(3*SQ6)


def loop_force(sites, tags, *, angles=None, amplitude=.25, ell=1.,
               G=1., beta=1., delta=1., lam=None, n=4000, margin=16.):
    """Dimensionless signed force -integral p dw over the spatial loop."""
    lo, hi = min(sites)-margin*ell, max(sites)+margin*ell
    h = (hi-lo)/n
    last_w = last_p = None
    f = 0.
    for i in range(n+1):
        u,v = invariants(lo+h*i, sites, tags, angles, amplitude, ell)
        w = G*v if lam is None else rotor_w(u,v,lam)
        p = logistic(w+b_gate(u,beta,delta))
        if i:
            f -= .5*(p+last_p)*(w-last_w)
        last_w,last_p = w,p
    return f


def profile_fields(sheets):
    # Unit-normalized raw field jumps at equally spaced boundaries. Enforce mean 0.
    f = [0.]
    for q in sheets:
        f.append(f[-1]+q)
    m = sum(f)/len(f)
    return [x-m for x in f]


def profile_tags(fields, x=0., chi=.2):
    # Reference field RMS of the common zero-bias field profiles.
    scale = math.sqrt(24/5)
    return [chi*(e/scale+x)**2 for e in fields]


def leading_two_face(x, S, M, *, spacing=1., amplitude=.25, ell=1.,
                     chi=.2, G=1., beta=1., delta=1.):
    q = math.exp(-spacing/ell)
    Dq = 1+10*q+q*q
    B = .5+(1-q)**2/Dq
    K = 4*G*beta*math.tanh(delta)*amplitude**5*q*(1-q)*Dq*chi/(15*SQ6)
    y = x+M
    return K*S*y*(1-3*chi*chi*(y**4+B*S*S*y*y+S**4/16))


def rates(u,w,beta,delta,k0=1.):
    ap = k0*math.exp(beta*u+w/2+delta)
    am = k0*math.exp(beta*u-w/2-delta)
    bp = k0*math.exp(-beta*u+w/2-delta)
    bm = k0*math.exp(-beta*u-w/2+delta)
    return ap,am,bp,bm


def smul(A,B):
    return [[sum(a*b for a,b in zip(row,col)) for col in zip(*B)] for row in A]


def spin_k(j, diagonal):
    """Real symmetric K for diagonal H, in the Jz basis (hbar=1)."""
    n = round(2*j)+1
    ms = [-j+i for i in range(n)]
    plus = [[0.]*n for _ in range(n)]
    for i,m in enumerate(ms[:-1]):
        plus[i+1][i] = math.sqrt(j*(j+1)-m*(m+1))
    minus = [list(r) for r in zip(*plus)]
    xp = [[(plus[i][k]+minus[i][k])/2 for k in range(n)] for i in range(n)]
    # Jy = (J+ - J-)/(2i); Jy^2 = -(real antisymmetric part)^2.
    yp = [[(plus[i][k]-minus[i][k])/2 for k in range(n)] for i in range(n)]
    xx, yy = smul(xp,xp), smul(yp,yp)
    h1,h2,h3 = diagonal
    return [[h1*xx[i][k]-h2*yy[i][k]+(h3*ms[i]**2 if i==k else 0.)
             for k in range(n)] for i in range(n)]


def tr(A):
    return sum(row[i] for i,row in enumerate(A))


def spin_partition(K, lam, order=28):
    n = len(K)
    p = [[float(i==j) for j in range(n)] for i in range(n)]
    Z = 1.
    for k in range(1,order+1):
        p = smul(p,K)
        Z += lam**k/math.factorial(k)*tr(p)/n
    return Z


def write_csv(name, header, rows):
    with (ROOT/'results'/name).open('w',newline='',encoding='utf-8') as f:
        wr = csv.writer(f); wr.writerow(header); wr.writerows(rows)


PALETTE = ['#116b8b','#c14b30','#58735d','#7052a2']


def chart(filename, title, subtitle, xlab, ylab, series, *, xlim=None, ylim=None):
    """Small editable SVG chart. Series = [(label, [(x,y),...]), ...]."""
    W,H = 1000,560
    l,r,t,b = 104,40,108,104
    points = [p for _,s in series for p in s]
    xmin,xmax = xlim or (min(p[0] for p in points),max(p[0] for p in points))
    ymin,ymax = ylim or (min(p[1] for p in points),max(p[1] for p in points))
    if ymax==ymin: ymax+=1
    def X(x): return l+(x-xmin)/(xmax-xmin)*(W-l-r)
    def Y(y): return H-b-(y-ymin)/(ymax-ymin)*(H-t-b)
    def fmt(n): return f'{n:.3g}'
    el = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="{escape(title)}">',
          '<rect width="100%" height="100%" fill="#ffffff"/>',
          '<g font-family="Arial, sans-serif" fill="#163247">',
          f'<text x="36" y="39" font-size="27" font-weight="bold">{escape(title)}</text>',
          f'<text x="36" y="67" font-size="16" fill="#526475">{escape(subtitle)}</text>']
    for i in range(6):
        y=ymin+i*(ymax-ymin)/5
        el += [f'<path d="M{l} {Y(y):.2f}H{W-r}" stroke="#dde5e9"/>',
               f'<text x="{l-12}" y="{Y(y)+5:.2f}" text-anchor="end" font-size="15">{fmt(y)}</text>']
        x=xmin+i*(xmax-xmin)/5
        el += [f'<path d="M{X(x):.2f} {t}V{H-b}" stroke="#eef2f3"/>',
               f'<text x="{X(x):.2f}" y="{H-b+24}" text-anchor="middle" font-size="15">{fmt(x)}</text>']
    if ymin<0<ymax:
        el.append(f'<path d="M{l} {Y(0):.2f}H{W-r}" stroke="#9aabb5" stroke-dasharray="5 5"/>')
    el += [f'<path d="M{l} {t}V{H-b}H{W-r}" stroke="#243e50" fill="none" stroke-width="1.5"/>',
           f'<text x="{(l+W-r)/2}" y="{H-b+52}" text-anchor="middle" font-size="16">{escape(xlab)}</text>',
           f'<text x="26" y="{(t+H-b)/2}" transform="rotate(-90 26 {(t+H-b)/2})" text-anchor="middle" font-size="16">{escape(ylab)}</text>']
    for i,(label,seq) in enumerate(series):
        color=PALETTE[i%len(PALETTE)]
        pp=' '.join(f'{X(x):.2f},{Y(y):.2f}' for x,y in seq)
        el.append(f'<polyline points="{pp}" fill="none" stroke="{color}" stroke-width="3" stroke-linejoin="round"/>')
        if len(seq)<=12:
            el.extend(f'<circle cx="{X(x):.2f}" cy="{Y(y):.2f}" r="4" fill="{color}"/>' for x,y in seq)
        lx=110+i*(840/max(1,len(series)))
        el += [f'<path d="M{lx:.2f} 535h28" stroke="{color}" stroke-width="3"/>',
               f'<text x="{lx+37:.2f}" y="540" font-size="15">{escape(label)}</text>']
    el.append('</g></svg>')
    (ROOT/'figures'/filename).write_text('\n'.join(el),encoding='utf-8')


def main():
    for p in ('figures','results'):
        (ROOT/p).mkdir(exist_ok=True)
    summary = {'status':'Numerical verification of conditional mathematical model only', 'checks':{}}
    checks=summary['checks']
    # Algebraic rate balance and positive cycle dissipation (nondimensional k0=1).
    u,w,beta,delta=.42,-.19,.8,.65
    ap,am,bp,bm=rates(u,w,beta,delta)
    p=(ap+bp)/(ap+am+bp+bm)
    Jp=ap*(1-p)-am*p; Jm=bp*(1-p)-bm*p
    require(abs(p-logistic(w+b_gate(u,beta,delta)))<1e-14,'stationary rate identity')
    require(abs(Jp+Jm)<1e-14 and abs(math.log(ap*bm/(am*bp))-4*delta)<1e-14,'cycle affinity')
    require(abs(Jp-2*math.sinh(2*delta)/(ap+am+bp+bm))<1e-14 and 4*delta*Jp>=0,'dissipation')
    checks['stationary_rates']={'p':p,'J_plus_per_k0':Jp,'affinity':4*delta,'dissipation_per_Theta_k0':4*delta*Jp}
    # Matched sheet profiles: total, centered first moment, boundary and energy.
    sheets=[[2,0,3,1],[1,3,0,2],[3-math.sqrt(3),math.sqrt(3),math.sqrt(3),3-math.sqrt(3)]]
    fields=[profile_fields(s) for s in sheets]
    for s,f in zip(sheets,fields):
        require(abs(sum(s)-6)<1e-13 and abs(sum((i*.2-.5)*q for i,q in enumerate(s,1)))<1e-13,'charge and centroid')
        require(abs(sum(f))<1e-13 and abs(sum(e*e for e in f)-24)<1e-13,'mean and energy')
        require(abs(f[0]+3)<1e-13 and abs(f[-1]-3)<1e-13,'face fields')
    sites=[-2,-1,0,1,2]
    lam=(105/8)**(1/3)  # Match leading G=1, without fitting any force.
    f0=[loop_force(sites,profile_tags(f),n=16000) for f in fields]
    f0r=[loop_force(sites,profile_tags(f),n=8000,lam=lam) for f in fields]
    require(abs(f0[0]+f0[1])<1e-12 and abs(f0[2])<1e-12 and abs(f0[0])>1e-6,'profile mirror and null')
    require(abs(f0r[0]+f0r[1])<1e-12 and abs(f0r[2])<1e-12,'rotor mirror and null')
    require(abs(loop_force(sites,profile_tags(fields[0]),delta=0,n=8000))<1e-11,'drive null')
    require(abs(loop_force([-0.5,.5],[.5,.5],n=8000))<1e-11,'equal site null')
    checks['matched_profiles']={'raw_fields':fields,'cubic_force':f0,'matched_rotor_force':f0r,'lambda':lam}
    convergence=[loop_force(sites,profile_tags(fields[0]),n=n) for n in (4000,8000,16000,32000)]
    require(abs(convergence[-1]-convergence[-2])<1e-9,'spatial quadrature convergence')
    checks['spatial_convergence']=[[n,f] for n,f in zip((4000,8000,16000,32000),convergence)]
    # Fixed charge: verify low-amplitude analytical two-face asymptote.
    x,S,M=.6,1.,.22
    y=x+M; tags=[.2*(y-S/2)**2,.2*(y+S/2)**2]
    asym=[]
    for a in (.25,.125,.0625):
        numerical=loop_force([-.5,.5],tags,amplitude=a,n=32000)
        leading=leading_two_face(x,S,M,amplitude=a)
        asym.append([a,numerical,leading,abs(numerical-leading)/abs(leading)])
    require(asym[1][3]<asym[0][3] and asym[2][3]<0.0005,'weak-amplitude convergence')
    checks['two_face_asymptote']=asym
    # Three-reading bound for increasing g with positive coefficients.
    for i in range(1,19):
        M=.35+.025*i; x=.01+.014*i; a,b,c=1.,.06,.04
        g=lambda y:a*y-b*y**3-c*y**5
        if a-3*b*(M+x)**2-5*c*(M+x)**4>=0:
            fp,fz,fm=g(M+x),g(M),g(M-x)
            require(2*(fp-fz)<=fp-fm+1e-12<=4*(fp-fz)+1e-12,'retention inequality')
    checks['three_reading_bound']='18 deterministic synthetic cases; applicable rising cases passed'
    # Fixed-energy charge ratio, weak response and illustrative full model.
    ratio_rows=[]
    for r in (1.,1.25,1.5,2.,2.5,3.,4.,6.,8.):
        # E1^2+E2^2=2 (dimensionless); tags=chi*E_i^2.
        tags_r=[.4/(1+r*r),.4*r*r/(1+r*r)]
        val=loop_force([-.5,.5],tags_r,n=6000)
        ratio_rows.append([r,(r*r-1)/(r*r+1),val])
    require(abs(ratio_rows[0][2])<1e-12,'equal charge null')
    checks['fixed_energy_ratio']=ratio_rows
    decay=[]
    for t in (0.,.25,.5,.75,1.,1.5,2.):
        tags_d=[tag*math.exp(-2*t) for tag in profile_tags(fields[0])]
        fd=loop_force(sites,tags_d,n=8000)
        decay.append([t,math.exp(-2*t),fd/loop_force(sites,profile_tags(fields[0]),n=8000)])
    checks['retention_decay']=decay
    # Time reflection exchanges two identical sinusoidal tags; check cycle mean.
    # This tests the quasistatic special case only, not finite-frequency propulsion.
    frf=[]
    for delay in (.0,.7,math.pi/2,math.pi):
        vals=[]
        for i in range(48):
            ph=2*math.pi*i/48
            vals.append(loop_force([-.5,.5],[.4+.15*math.cos(ph-delay/2),.4+.15*math.cos(ph+delay/2)],n=1000))
        avg=sum(vals)/len(vals)
        require(abs(avg)<1e-12,'quasistatic equal-amplitude RF phase null')
        frf.append([delay,avg])
    checks['equal_amplitude_phase_null']=frf
    # Orientational anisotropy and exact rotor correction.
    angs=[0,30,45,60,90]
    angvals=[loop_force([-.5,.5],[.25,.75],angles=[0,math.radians(a)],n=16000) for a in angs]
    require(angvals[0]>0 and angvals[2]<0 and angvals[-1]>0,'orientation changes sign')
    require(abs(loop_force([-.5,.5],[.25,.75],angles=[.24,.24+math.pi/4],n=16000)-angvals[2])<1e-12,'common rotation invariance')
    checks['orientation_force']=[[a,f] for a,f in zip(angs,angvals)]
    h=[-.8,-.4,1.2]; u=sum(e*e for e in h)/2; v=sum(e**3 for e in h)/3
    rot=[]
    for lam0 in (.05,.1,.2,.4,.8):
        exact=rotor_w(u,v,lam0,order=24)
        cubic=8*lam0**3*v/105
        fifth=cubic*(1-4*lam0*lam0*u/55)
        rot.append([lam0,exact,cubic,fifth,abs(cubic-exact)/abs(exact),abs(fifth-exact)/abs(exact)])
        require(abs(fifth-exact)<abs(cubic-exact),'fifth order improvement')
        require(abs(rotor_w(u,0,lam0))<1e-13,'planar spectrum null')
        require(abs(exact-rotor_w(u,v,lam0,order=30))<1e-13,'partition series convergence')
    checks['rotor_expansion']=rot
    # Spin traces from explicit generators; not reliance on the derived formula.
    spin=[]
    for j in (0,.5,1,1.5,2,2.5,3):
        K=spin_k(j,h); K2=smul(K,K); K3=smul(K2,K); q=j*(j+1)
        m2,m3=tr(K2)/len(K),tr(K3)/len(K)
        target2=q*(4*q-3)*u/15; target3=q*(4*q-3)*(4*q-15)*v/70
        require(abs(m2-target2)<1e-10 and abs(m3-target3)<1e-10,'quantum trace moments')
        if j==1.5:
            require(max(abs(K2[i][k]-(3*u if i==k else 0)) for i in range(4) for k in range(4))<1e-12,'spin 3/2 exact null identity')
            require(abs(spin_partition(K,.7)-spin_partition(K,-.7))<1e-12,'spin 3/2 partition symmetry')
        spin.append([j,m2,m3,q*(4*q-3)*(4*q-15)/210])
    checks['quantum_spin_traces']=spin
    # Depth contrast closure, passive same-kernel Cauchy bound.
    def contrasts(d,h):
        modes=[(.19,.4),(.7,-.12),(1.6,.8),(4.,.23)]
        N=D=0.
        for k,weight in modes:
            U=math.exp(-2*k*h); A=weight*math.exp(-2*k*d)
            N+=A*(1-U)*(1-U*U); D+=A*(1-U)*(1+U*U)
        return N,D
    errors=[]
    for d in (.1,.5,1.,2.):
        N,D=contrasts(d,.17); N2,D2=contrasts(d+.34,.17)
        errors.append(N+N2-D+D2)
        require(abs(errors[-1])<1e-13,'depth contrast closure')
    ds=[(.3,1.,.5),(-.4,1.5,.6),(2.,.9,.27)] # (k, omega, positive weight)
    T=300.; gamma=sum(k*k*m for k,o,m in ds); Kt=sum(o*o*m for k,o,m in ds)/T; a=sum(k*o*m for k,o,m in ds)/T
    require(T*a*a<=gamma*Kt,'passive kernel Cauchy bound')
    checks['near_field_comparator']={'depth_null_residuals':errors,'Cauchy_ratio':T*a*a/(gamma*Kt)}
    # Plot data; exact rotor and leading approximation use the same parameterization.
    xs=[-.4+i*.04 for i in range(21)]
    curves=[]
    for x in xs:
        curves.append([x]+[loop_force(sites,profile_tags(f,x),n=6000)*1e5 for f in fields])
    write_csv('profile_bias.csv',['normalized_bias','A_force_times_1e5','B_force_times_1e5','C_force_times_1e5'],curves)
    write_csv('profile_fields.csv',['interval','A','B','C'],[[i+1]+[f[i] for f in fields] for i in range(5)])
    angles=[]
    for a in range(0,91,3):
        angles.append([a,loop_force([-.5,.5],[.25,.75],angles=[0,math.radians(a)],n=6000)*1e6])
    write_csv('orientation.csv',['relative_axis_degrees','normalized_force_times_1e6'],angles)
    write_csv('rotor_expansion.csv',['lambda','series24_w','cubic_w','fifth_w','relative_error_cubic','relative_error_fifth'],rot)
    write_csv('spin.csv',['spin_j','trace_K2_mean','trace_K3_mean','cubic_coefficient_div_lambda_cubed'],spin)
    write_csv('charge_ratio.csv',['charge_ratio','weak_relative_factor','normalized_full_force'],ratio_rows)
    write_csv('retention.csv',['time_div_charge_lifetime','weak_relative_force','full_relative_force'],decay)
    chart('profiles.svg','Matched internal field profiles','Equal total charge, first moment, face fields and field energy; idealized profiles.',
          'Interval (left to right)','Raw normalized field',[(s,list(enumerate(f,1))) for s,f in zip(('A','B (mirror)','C (symmetric)'),fields)],ylim=(-3.3,3.3))
    chart('bias.svg','Charge order changes signed force','Calculated leading cubic model, identical geometry and electrical coefficients. No measured data.',
          'Applied field / reference field','Normalized force x 100,000',[(s,[(r[0],r[i+1]) for r in curves]) for i,s in enumerate(('A','B (mirror)','C (symmetric)'))])
    chart('orientation.svg','Rotation of relative material axes','Two unequal response tags (0.25, 0.75); all other model parameters held fixed.',
          'Relative material-axis angle (degrees)','Normalized force x 1,000,000',[('Cubic model',angles)],ylim=(-1.8,5.8))
    chart('rotor.svg','Microscopic expansion: approximation error','Reference: converged 24th-order orientational partition series; illustrative eigenvalues.',
          'Coupling lambda','log10(relative error)',[('Cubic',[(r[0],math.log10(r[4])) for r in rot]),('Fifth order',[(r[0],math.log10(r[5])) for r in rot])])
    chart('spin.svg','Quantum selection rule','Pure rank-two interaction, equal opposite coupling; sign depends on branch convention.',
          'Spin j','Cubic coefficient / lambda^3',[('Analytical coefficient',[(r[0],r[3]) for r in spin])])
    chart('retention.svg','Conditional retained-charge decay','At clamped zero bias, common exponential charge decay, maintained external drive.',
          'Time / charge lifetime','Force / initial force',[('Weak response',[(r[0],r[1]) for r in decay]),('Full cubic model',[(r[0],r[2]) for r in decay])],ylim=(0,1.05))
    (ROOT/'results'/'verification.json').write_text(json.dumps(summary,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(summary,indent=2))
    print('PASS: all conditional algebraic, symmetry, convergence and selection-rule checks.')


if __name__=='__main__':
    main()
