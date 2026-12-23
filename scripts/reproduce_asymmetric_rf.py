#!/usr/bin/env python3
"""Time-asymmetric RF drives in conditional PT3.51. No measured calibration.
Run: python scripts/reproduce_asymmetric_rf.py --output-dir PATH [--verify]
"""
import argparse, csv, json, math
from pathlib import Path
from xml.sax.saxutils import escape
ROOT = Path(__file__).resolve().parents[1]
TAU = 2*math.pi
SQ6 = math.sqrt(6)
SHAPES = {"sinusoid":(0.,0.), "even bichromatic":(.5,0.),
          "asymmetric +90":(.5,90.), "asymmetric -90":(.5,-90.)}
def meshes(n,s,g,dx,tail=16):
    sites=[(i//2)*(s+g)+i%2*s for i in range(n)]
    edges=[-tail,*sites,sites[-1]+tail]
    for lo,hi in zip(edges,edges[1:]):
        k=max(2,math.ceil((hi-lo)/dx-1e-10)); h=(hi-lo)/k
        for j in range(k):
            z=lo+(j+.5)*h; L=H=Lz=Hz=0.
            for i,x in enumerate(sites):
                a=.25*math.exp(-abs(z-x)); az=a if z<x else -a
                if i%2:H+=a;Hz+=az
                else:L+=a;Lz+=az
            yield L,H,Lz,Hz,h
def tag_params(r):
    return .4/(1+r*r),.4*r*r/(1+r*r)
def field(theta,m,eta,shape):
    a,psi=SHAPES[shape]
    f=(math.cos(theta)+a*math.cos(2*theta+math.radians(psi)))/math.sqrt(1+a*a)
    return math.sqrt((1-eta)*m)+math.sqrt(2*eta*m)*f
def samples(r,eta,phase,shape,M):
    a,b=tag_params(r);phase=math.radians(phase)
    return [(field(TAU*(j+.5)/M,a,eta,shape)**2,
             field(TAU*(j+.5)/M+phase,b,eta,shape)**2) for j in range(M)]
def local(m,a,b,delta=1):
    L,H,Lz,Hz,_=m; x=L+H;xz=Lz+Hz;y=L*a+H*b;yz=Lz*a+Hz*b
    u=(x*x+y*y)/2; v=y*(y*y-3*x*x)/(3*SQ6)
    vz=((y*y-x*x)*yz-2*y*x*xz)/SQ6
    gate=2*math.atanh(math.tanh(u)*math.tanh(delta))
    p=.5+.5*math.tanh((v+gate)/2)
    k=2*(math.exp(v/2)*math.cosh(u+delta)+math.exp(-v/2)*math.cosh(u-delta))
    return p,k,vz,v
def static(n,s,g,r,dx=.02):
    a,b=tag_params(r)
    return sum(-(p-.5)*vz*m[-1] for m in meshes(n,s,g,dx)
               for p,k,vz,v in [local(m,a,b)])
def calculate(n,s,g,r,eta,phase,shape,freqs,dx=.06,M=96,tail=16,delta=1,custom=None):
    wave=samples(r,eta,phase,shape,M) if custom is None else custom
    M=len(wave); vals={str(w):0. for w in freqs}; bound=0.;pmin=1.;pmax=0.
    maxratio=0.
    for m in meshes(n,s,g,dx,tail):
        ps=[];ks=[];wzs=[];ws=[]
        for a,b in wave:
            p,k,vz,v=local(m,a,b,delta)
            ps.append(p);ks.append(k);wzs.append(vz);ws.append(v)
        bound+=sum(abs(x) for x in wzs)*m[-1]/(2*M)
        # sampled diagnostic, not rigorous derivative bound: max slope over one interval divided by local rate
        maxratio=max(maxratio,max(abs(ps[(j+1)%M]-ps[j])*M/TAU/min(ks[j],ks[(j+1)%M]) for j in range(M)))
        for omega in freqs:
            if omega==0:
                avg=-sum((p-.5)*wz for p,wz in zip(ps,wzs))/M
                pmin=min(pmin,min(ps));pmax=max(pmax,max(ps))
            else:
                dt=TAU/(omega*M); dec=[]; one=[]; A=1.; B=0.;total=0.
                for p,k in zip(ps,ks):
                    kd=k*dt; d=math.exp(-kd); o=-math.expm1(-kd)
                    A*=d; B=B*d+p*o;total+=kd
                    dec.append(d);one.append(o)
                start=B/(-math.expm1(-total)); avg=0.
                for p,k,wz,d,o in zip(ps,ks,wzs,dec,one):
                    mean=p+(start-p)*o/(k*dt)
                    avg-=(mean-.5)*wz/M
                    pmin=min(pmin,start,mean);pmax=max(pmax,start,mean)
                    start=p+(start-p)*d
            vals[str(omega)]+=avg*m[-1]
    return dict(F=vals,halfTV=bound,minP=pmin,maxP=pmax,
                maxSampledTargetSlopeOverRatePerOmega=maxratio,
                meanTagL=sum(t[0] for t in wave)/M,meanTagH=sum(t[1] for t in wave)/M)
def build(out):
    out=Path(out);(out/"results").mkdir(parents=True,exist_ok=True);(out/"figures").mkdir(parents=True,exist_ok=True)
    rows=[]; freqs=[0,10,100,1000]; static_cache={}
    # Controlled shape comparison and directed-force searches.
    for n,s,g in [(2,.415,0),(24,.2,.05),(24,.265,.05),(24,.3,.05)]:
        for r in ([1] if n==2 else [1,1.5,8]):
            static_cache[n,s,g,r]=static(n,s,g,r)
            for shape in SHAPES:
                for phase in [-90,-60,-30,0,30,60,90,120,180]:
                    c=calculate(n,s,g,r,.25,phase,shape,freqs)
                    for omega in freqs:
                        base=static_cache[n,s,g,r];F=c["F"][str(omega)]
                        rows.append(dict(n=n,within=s,between=g,r=r,eta=.25,shape=shape,phase_deg=phase,
                                         omega_over_k0=omega,F=F,static=base,relative=(F/base if abs(base)>1e-8 else None),
                                         half_TV=c["halfTV"],ratio_slope_per_omega=c["maxSampledTargetSlopeOverRatePerOmega"]))
    # Refine chosen comparisons on identical spatial/temporal grid.
    def refine(n,s,g,r,shape,phase):
        kwargs=dict(n=n,s=s,g=g,r=r,eta=.25,phase=phase,shape=shape)
        a=calculate(**kwargs,freqs=freqs,dx=.03,M=192)
        b=calculate(**kwargs,freqs=freqs,dx=.015,M=384,tail=20)
        chosen=dict(n=n,within=s,between=g,r=r,shape=shape,phase_deg=phase,refined=b,
                    coarse=a,static=static(n,s,g,r,.015),error=max(abs(a["F"][str(w)]-b["F"][str(w)]) for w in freqs))
        return chosen
    symmetry=[refine(24,.265,.05,1,shape,phase) for shape,phase in [
        ("sinusoid",90),("even bichromatic",90),("asymmetric +90",90),
        ("asymmetric +90",-90),("asymmetric -90",90),("asymmetric +90",0),("asymmetric +90",180)]]
    # Counterexample independent of the harmonic waveform: three different
    # tags in a periodic sequence, offset by one third of a cycle.
    tw=[(0.,.2),(.2,.4),(.4,0.)]
    reverse=[(h,l) for l,h in tw]
    three=calculate(2,.415,0,1,0,0,"sinusoid",[0],dx=.01,M=3,custom=tw)
    three_reverse=calculate(2,.415,0,1,0,0,"sinusoid",[0],dx=.01,M=3,custom=reverse)
    # Highest coarse signed candidate and ratio for r>1, using identical
    # mean field proxy and identical geometry. Refine each, not entire grid.
    candidates=[x for x in rows if x["n"]==24 and x["r"]>1]
    bestsigned=max(candidates,key=lambda x:x["F"])
    bestratio=max(candidates,key=lambda x:x["relative"])
    bestasym=max([x for x in candidates if x["shape"].startswith("asymmetric")],key=lambda x:x["F"])
    picks=[]
    for name,x in [("signed",bestsigned),("ratio",bestratio),("asymmetric signed",bestasym)]:
        c=refine(x["n"],x["within"],x["between"],x["r"],x["shape"],x["phase_deg"])
        f=c["refined"]["F"][str(x["omega_over_k0"])]
        picks.append(dict(rank=name,screened=x,refined=c,refinedForce=f,refinedRatio=f/c["static"]))
    f=lambda i,w=0:symmetry[i]["refined"]["F"][str(w)]
    verify=dict(sinusoid_quasistatic_null=abs(f(0))<1e-10,
        even_bichromatic_quasistatic_null=abs(f(1))<1e-10,
        time_asymmetric_quasistatic_nonzero=abs(f(2))>1e-8,
        opposite_phase_reverses=all(abs(f(2,w)+f(3,w))<1e-9 for w in freqs),
        time_reversed_shape_quasistatic_reverses=abs(f(2)+f(4))<1e-9,
        zero_and_pi_null=all(abs(f(i,w))<1e-9 for i in [5,6] for w in freqs),
        three_state_counterexample=abs(three["F"]["0"])>1e-9 and abs(three["F"]["0"]+three_reverse["F"]["0"])<1e-10,
        population_and_TV_bounds=all(-1e-12<=x["refined"]["minP"]<=x["refined"]["maxP"]<=1+1e-12 and all(abs(y)<=x["refined"]["halfTV"]+1e-10 for y in x["refined"]["F"].values()) for x in symmetry+[c["refined"] for c in picks]),
        matched_mean_tags=all(abs(x["refined"]["meanTagL"]-tag_params(x["r"])[0])<1e-12 and abs(x["refined"]["meanTagH"]-tag_params(x["r"])[1])<1e-12 for x in symmetry+[c["refined"] for c in picks]),
        numerical_refinement=all(x["error"]<max(3e-7,.004*max(abs(y) for y in x["refined"]["F"].values())) for x in symmetry+[c["refined"] for c in picks]))
    if not all(verify.values()):raise RuntimeError(verify)
    report=dict(schemaVersion=1,scope="Synthetic prescribed local fields, unit structural weights; no measured RF or absolute thrust.",
        assumptions=dict(A0=.25,G=1,beta=1,delta=1,k0=1,ell=1,eta=.25,shapeParameters=SHAPES,
                         frequencyScale="omega/k0",phaseConvention="H waveform advanced relative to L",screenCount=len(rows),
                         within_2=.415,within_24=[.2,.265,.3],between_24=.05,ratios=[1,1.5,8],
                         screen_dx=.06,screen_phase_samples=96,refine_dx=.015,refine_phase_samples=384),
        symmetry=symmetry,threeStateCounterexample=dict(tags=tw,forward=three,reversed=three_reverse),
        bestCoarseThenRefined=picks,assertions=verify,allPassed=True)
    with (out/"results/rf-asymmetric.csv").open("w",newline="",encoding="utf-8") as file:
        w=csv.DictWriter(file,fieldnames=list(rows[0]),lineterminator="\n");w.writeheader();w.writerows(rows)
    (out/"results/rf-asymmetric.json").write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
    figure(out/"figures/rf-asymmetric.svg",rows,symmetry)
    return report
def figure(path,rows,symmetry):
    W,H=980,630;L,R,T,B=92,42,132,76;X=lambda x:L+(x+90)/270*(W-L-R)
    chosen=[x for x in rows if x["n"]==24 and x["within"]==.265 and x["r"]==1 and x["omega_over_k0"] in [0,100] and x["shape"] in ["sinusoid","asymmetric +90","asymmetric -90"]]
    yMax=max(abs(x["F"]) for x in chosen)*1.13;Y=lambda y:T+(yMax-y)/(2*yMax)*(H-T-B)
    e=['<svg xmlns="http://www.w3.org/2000/svg" width="980" height="630" viewBox="0 0 980 630" font-family="Arial,sans-serif" role="img"><title>Conditional RF waveform-shape response</title><rect width="980" height="630" fill="white"/>']
    def txt(x,y,s,sz=16,color="#18354b",weight=400,anchor="start"):
        e.append(f'<text x="{x}" y="{y}" font-size="{sz}" fill="{color}" font-weight="{weight}" text-anchor="{anchor}">{escape(str(s))}</text>')
    def line(x1,y1,x2,y2,col="#d3dfe4",sw=1,dash=""):
        e.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{sw}" stroke-dasharray="{dash}"/>')
    txt(28,38,"RF waveform shape changes the calculated response",27,weight=700)
    txt(28,66,"24 response sites · equal mean tags · within 0.265ℓ, between 0.05ℓ · normalized quantities only",16)
    txt(28,101,"Solid: quasistatic (Ω=0)     Dashed: finite rate (Ω=100)",15)
    for phase in [-90,-60,-30,0,30,60,90,120,180]:
        line(X(phase),T,X(phase),H-B);txt(X(phase),H-B+24,phase,13,anchor="middle")
    ticks=[-1,-.5,0,.5,1]
    for f in ticks:
        y=f*yMax;line(L,Y(y),W-R,Y(y),"#91a6b1" if f==0 else "#d3dfe4");txt(L-8,Y(y)+5,f"{y*1000:.2f}",13,anchor="end")
    colors={"sinusoid":"#274c77","asymmetric +90":"#c55a32","asymmetric -90":"#187f79"}
    for i,(shape,col) in enumerate(colors.items()):
        txt(480+i*155,100,shape,13,col,700)
        for w in [0,100]:
            pts=sorted([x for x in chosen if x["shape"]==shape and x["omega_over_k0"]==w],key=lambda x:x["phase_deg"])
            points=" ".join("%.2f,%.2f"%(X(x["phase_deg"]),Y(x["F"])) for x in pts)
            dash="" if w==0 else "7 4"
            e.append(f'<polyline points="{points}" fill="none" stroke="{col}" stroke-width="2.7" stroke-dasharray="{dash}"/>')
    txt((L+W-R)/2,H-24,"Relative waveform phase (degrees)",16,anchor="middle")
    e.append(f'<text x="23" y="{(T+H-B)/2}" transform="rotate(-90 23 {(T+H-B)/2})" font-size="16" text-anchor="middle" fill="#18354b">Signed normalized force × 1000</text>')
    txt(28,H-5,"Prescribed local electrical proxy, not a measured RF operating frequency, force, or energy efficiency.",12)
    e.append("</svg>");path.write_text("\n".join(e)+"\n",encoding="utf-8")
def compare(a,b,path="$"):
    if isinstance(a,bool) or isinstance(b,bool):assert type(a)==type(b) and a==b,path
    elif isinstance(a,(float,int)) and isinstance(b,(float,int)):assert math.isclose(a,b,rel_tol=2e-8,abs_tol=1e-11),(path,a,b)
    elif isinstance(a,list):assert len(a)==len(b);[compare(x,y,path+f"[{i}]") for i,(x,y) in enumerate(zip(a,b))]
    elif isinstance(a,dict):assert a.keys()==b.keys();[compare(a[k],b[k],path+"."+k) for k in a]
    else:assert a==b,(path,a,b)
def main():
    p=argparse.ArgumentParser();p.add_argument("--output-dir",required=True,type=Path);p.add_argument("--verify",action="store_true");a=p.parse_args()
    r=build(a.output_dir)
    if a.verify:
        compare(json.loads((ROOT/"results/rf-asymmetric.json").read_text()),r)
        with (ROOT/"results/rf-asymmetric.csv").open() as f:ref=list(csv.DictReader(f))
        with (a.output_dir/"results/rf-asymmetric.csv").open() as f:new=list(csv.DictReader(f))
        def cv(s):
            try:return float(s)
            except ValueError:return s
        compare([{k:cv(v) for k,v in x.items()} for x in ref],[{k:cv(v) for k,v in x.items()} for x in new])
    print(json.dumps(dict(allPassed=r["allPassed"],assertions=r["assertions"],screenCount=r["assumptions"]["screenCount"],quasistatic_asymmetric=r["symmetry"][2]["refined"]["F"]["0"],three_state=r["threeStateCounterexample"]["forward"]["F"]["0"],winners=[dict(rank=x["rank"],F=x["refinedForce"],ratio=x["refinedRatio"],screened=x["screened"]) for x in r["bestCoarseThenRefined"]],verifiedReference=a.verify),indent=2))
if __name__=="__main__":main()
