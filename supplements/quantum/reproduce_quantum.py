"""Separate rank-two operator mathematics; no empirical data or physical carrier claim."""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parents[1]))
from reproduce import require, write_csv, chart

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


def main():
    for p in ('figures','results'):
        (ROOT/p).mkdir(exist_ok=True)
    summary = {'status':'Numerical verification of illustrative rank-two operator identities only', 'checks':{}}
    checks = summary['checks']
    h=[-.8,-.4,1.2]; u=sum(e*e for e in h)/2; v=sum(e**3 for e in h)/3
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
    write_csv('spin.csv',['spin_j','trace_K2_mean','trace_K3_mean','cubic_coefficient_div_lambda_cubed'],spin,root=ROOT)
    chart('spin.svg','Quantum selection rule','Pure rank-two interaction, equal opposite coupling; sign depends on branch convention.',
          'Spin j','Cubic coefficient / lambda^3',[('Analytical coefficient',[(r[0],r[3]) for r in spin])],root=ROOT)
    (ROOT/'results'/'verification.json').write_text(json.dumps(summary,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(summary,indent=2))
    print('PASS: illustrative rank-two moments and conditional partition identities.')

if __name__=='__main__':
    main()
