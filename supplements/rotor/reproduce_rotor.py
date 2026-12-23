"""Separate orientational-partition mathematics; no empirical data or physical carrier claim."""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parents[1]))
from reproduce import require, loop_force, profile_fields, profile_tags, write_csv, chart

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


def main():
    for p in ('figures','results'):
        (ROOT/p).mkdir(exist_ok=True)
    summary = {'status':'Numerical verification of illustrative mathematical partition only', 'checks':{}}
    checks = summary['checks']
    sheets=[[2,0,3,1],[1,3,0,2],[3-math.sqrt(3),math.sqrt(3),math.sqrt(3),3-math.sqrt(3)]]
    fields=[profile_fields(s) for s in sheets]
    sites=[-2,-1,0,1,2]
    lam=(105/8)**(1/3)  # Match leading coefficient, without fitting force.
    f0=[loop_force(sites,profile_tags(f),n=16000) for f in fields]
    f0r=[loop_force(sites,profile_tags(f),n=8000,gap=lambda u,v: rotor_w(u,v,lam)) for f in fields]
    require(abs(f0r[0]+f0r[1])<1e-12 and abs(f0r[2])<1e-12,'partition mirror and null')
    checks['matched_profiles']={'raw_fields':fields,'cubic_force':f0,'matched_rotor_force':f0r,'lambda':lam}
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
    write_csv('rotor_expansion.csv',['lambda','series24_w','cubic_w','fifth_w','relative_error_cubic','relative_error_fifth'],rot,root=ROOT)
    chart('rotor.svg','Microscopic expansion: approximation error','Reference: converged 24th-order orientational partition series; illustrative eigenvalues.',
          'Coupling lambda','log10(relative error)',[('Cubic',[(r[0],math.log10(r[4])) for r in rot]),('Fifth order',[(r[0],math.log10(r[5])) for r in rot])],root=ROOT)
    (ROOT/'results'/'verification.json').write_text(json.dumps(summary,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(summary,indent=2))
    print('PASS: illustrative partition, mirror/null, expansion and series-convergence checks.')

if __name__=='__main__':
    main()
