#!/usr/bin/env python3
"""Independent time-stepping audit of selected high-frequency RF cases.
Uses the same declared local force ansatz, but implicit-midpoint rather than
exponential population evolution. This is not an independent physical model.
"""
import json, math
from pathlib import Path
from reproduce_asymmetric_rf import ROOT, meshes, samples, local, calculate, TAU

def implicit(n,s,g,r,eta,phase,shape,omega,dx=.015,M=768):
    wave=samples(r,eta,phase,shape,M); dt=TAU/(omega*M)
    F=0.; Ffast=0.; kmin=math.inf; kmax=0.
    for m in meshes(n,s,g,dx,20):
        states=[local(m,a,b) for a,b in wave]
        kmin=min(kmin,min(x[1] for x in states));kmax=max(kmax,max(x[1] for x in states))
        coeff=[]; A=1.; B=0.
        for p,k,wz,w in states:
            q=k*dt/2; a=(1-q)/(1+q); b=2*q*p/(1+q)
            coeff.append((a,b));A*=a;B=a*B+b
        pop=B/(1-A);acc=0.
        for (a,b),(p,k,wz,w) in zip(coeff,states):
            end=a*pop+b;acc-=((pop+end)/2-.5)*wz;pop=end
        F+=m[-1]*acc/M
        pinf=sum(p*k for p,k,_,_ in states)/sum(k for _,k,_,_ in states)
        Ffast-=m[-1]*(pinf-.5)*sum(x[2] for x in states)/M
    return F,Ffast,dict(kappa_min_over_k0=kmin,kappa_max_over_k0=kmax,peak_tag_L=max(a for a,b in wave),peak_tag_H=max(b for a,b in wave),omega_over_max_kappa=omega/kmax)
def main():
    report=json.loads((ROOT/"results/rf-asymmetric.json").read_text())
    records=[]
    for row in report["bestCoarseThenRefined"]:
        x=row["screened"]; omega=x["omega_over_k0"]
        params=[x["n"],x["within"],x["between"],x["r"],x["eta"],x["phase_deg"],x["shape"]]
        value,fast,diag=implicit(*params,omega)
        f=row["refinedForce"]; rel=abs(value-f)/max(1e-12,abs(f))
        calc=calculate(*params,[10000,100000],dx=.03,M=384,tail=20)
        # The high-frequency limit uses the time-averaged rates, and need
        # not vanish for an imbalanced stack.
        records.append(dict(rank=row["rank"],params=x,exponential_refined=f,implicit_midpoint=value,
                            relative_difference=rel,fast_limit=fast,high_frequency_samples=calc["F"],diagnostics=diag,
                            pass_check=rel<.005))
    if not all(x["pass_check"] for x in records):raise AssertionError(records)
    print(json.dumps(dict(status="PASS",scope="Independent time integration of same assumed population dynamics; high-frequency limits are diagnostic, not validated physical rates.",records=records),indent=2))
if __name__=="__main__":main()
