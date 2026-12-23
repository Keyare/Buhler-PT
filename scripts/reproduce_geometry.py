#!/usr/bin/env python3
"""Dimensionless PT3.51 static geometry finite-grid study; standard library only."""
import argparse, csv, json, math
from pathlib import Path
from xml.sax.saxutils import escape
ROOT=Path(__file__).resolve().parents[1]
COUNTS=(2,3,7,8,9,11,12,13,23,24,25,47,48,49)
SP=(.10,.20,.30,.45,.65,1.0)
GAPS=(.05,.15,.30,.60,1.20)
RATIOS=(1.5,3.,8.)
SQ6=math.sqrt(6)
def mesh(n,s,g,dx=.09,tail=12.,ell=1.,a0=.25):
    sites=[(i//2*(s+g)+i%2*s)/ell for i in range(n)]
    edges=[-tail]+sites+[sites[-1]+tail]
    out=[]
    for lo,hi in zip(edges,edges[1:]):
        k=max(1,math.ceil((hi-lo)/dx)); h=(hi-lo)/k
        for j in range(k):
            z=lo+(j+.5)*h
            L=H=Lz=Hz=0.
            for i,site in enumerate(sites):
                a=a0*math.exp(-abs(z-site)); da=a if z<site else -a
                if i%2: H+=a; Hz+=da
                else: L+=a; Lz+=da
            out.append((L,H,Lz,Hz,h))
    return out
def tags(n,r,policy):
    # Fixed per-pair proxy uses 0.4 tag-sum per complete pair;
    # fixed total proxy uses same total (0.4) for any number of sites.
    t=.4/(1+r*r)
    if policy=="total": t=.4/((n+1)//2+(n//2)*r*r)
    return t,t*r*r
def force(m,a,b,angle=0.,delta=1.,beta=1.,G=1.,correction=0.,saturation=0.):
    c=math.cos(2*math.radians(angle))
    f=bound=0.; peak=0.
    for L,H,Lz,Hz,h in m:
        q=L*L+H*H+2*c*L*H
        qz=2*(L*Lz+H*Hz+c*(Lz*H+L*Hz))
        y=L*a+H*b; yz=Lz*a+Hz*b
        u=(q+y*y)/2; uz=(qz+2*y*yz)/2
        v=y*(y*y-3*q)/(3*SQ6)
        vz=((y*y-q)*yz-y*qz)/SQ6
        k=(1+correction*u)/(1+saturation*u)
        kz=(correction-saturation)*uz/(1+saturation*u)**2
        w=G*v*k; wz=G*(vz*k+v*kz)
        gate=2*math.atanh(math.tanh(beta*u)*math.tanh(delta))
        p=.5+.5*math.tanh((w+gate)/2)
        f-=(p-.5)*wz*h;bound+=abs(wz)*h/2;peak=max(peak,u)
    return f,bound,peak
def row(n,s,g,r,p,m,**kw):
    a,b=tags(n,r,p); f,bound,peak=force(m,a,b,**kw)
    return dict(n=n,within=s,between=g,ratio=r,policy=p,t_low=a,t_high=b,
                F=f,halfTV=bound,peak_u=peak)
def generate(out):
    results=out/"results";figures=out/"figures";results.mkdir(parents=True,exist_ok=True);figures.mkdir(parents=True,exist_ok=True)
    scan=[]; best=[]
    for n in COUNTS:
        before=len(scan)
        for s in SP:
            for g in ((0.,) if n==2 else GAPS):
                m=mesh(n,s,g)
                for r in RATIOS:
                    for p in ("pair","total"):
                        scan.append(row(n,s,g,r,p,m))
        for p in ("pair","total"):
            choices=[v for v in scan[before:] if v["policy"]==p]
            candidates=sorted(choices,key=lambda v:v["F"],reverse=True)[:5]
            refined=[row(n,v["within"],v["between"],v["ratio"],p,mesh(n,v["within"],v["between"],.025,16)) for v in candidates]
            b=max(refined,key=lambda x:x["F"]);best.append(b)
    base={p:next(v["F"] for v in best if v["n"]==2 and v["policy"]==p) for p in ("pair","total")}
    for v in best: v["multiple_of_2_site_baseline"]=v["F"]/base[v["policy"]]
    sensitivity=[];checks=[]
    for v in best:
        if v["n"] not in (2,8,12,24,48):continue
        n,s,g,r,p=(v[k] for k in ("n","within","between","ratio","policy"))
        m=mesh(n,s,g,.0125,20)
        f=row(n,s,g,r,p,m)["F"]; diff=abs(f-v["F"])/max(abs(f),1e-12)
        a,b=tags(n,r,p); f0=force(m,a,b,delta=0.)[0]
        reverse=force([(H,L,-Hz,-Lz,h) for (L,H,Lz,Hz,h) in reversed(m)],b,a)[0]
        checks.append(dict(n=n,policy=p,fine=f,relative_refinement=diff,gate_off=f0,
                           mirror_residual=abs(reverse+f),bound_pass=abs(f)<=row(n,s,g,r,p,m)["halfTV"]+1e-10,
                           passed=diff<.02 and abs(f0)<1e-5 and abs(reverse+f)<1e-10 and abs(f)<=row(n,s,g,r,p,m)["halfTV"]+1e-10))
        for name,opts,params in [
            ("reference",{},{}),("angle 30",{"angle":30},{}),("angle 90",{"angle":90},{}),
            ("source amplitude 0.20",{},{"a0":.20}),("source amplitude 0.30",{},{"a0":.30}),
            ("range 0.5",{},{"ell":.5}),("range 2",{},{"ell":2.}),
            ("higher gap +0.1u",{"correction":.1},{}),("higher gap -0.1u",{"correction":-.1},{}),
            ("gap saturation 0.25u",{"saturation":.25},{}),("gap saturation u",{"saturation":1.},{}),
            ("gate 0.5",{"delta":.5},{}),("ratio 1.5",{},{}),("ratio 3",{},{}),("ratio 8",{},{})]:
            rr=float(name[6:]) if name.startswith("ratio ") else r
            mm=mesh(n,s,g,.035,16,**params) if params else m
            x=row(n,s,g,rr,p,mm,**opts)
            sensitivity.append(dict(n=n,policy=p,variant=name,F=x["F"],relative=x["F"]/f))
    if not all(x["passed"] for x in checks):raise SystemExit("geometry checks failed: "+str(checks))
    report=dict(schemaVersion=1,scope="Conditional dimensionless finite-grid study, no absolute thrust; no measured calibration.",parameters=dict(counts=COUNTS,within=SP,between=GAPS,ratios=RATIOS,source_amplitude=.25,ell=1,delta=1,beta=1,G=1,dx_screen=.09,dx_refine=.025,dx_check=.0125,refined_top=5,policies=["pair","total"]),n_screen=len(scan),best=best,checks=checks,allPassed=True)
    def write_csv(name,rows):
        with (results/name).open("w",newline="",encoding="utf-8") as file:
            w=csv.DictWriter(file,fieldnames=list(rows[0]),lineterminator="\n");w.writeheader();w.writerows(rows)
    write_csv("geometry-screen.csv",scan);write_csv("geometry-best.csv",best);write_csv("geometry-sensitivity.csv",sensitivity)
    (results/"geometry-study.json").write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
    poster(figures/"pt351-plate-configuration-guide.svg",best)
    return report
def poster(path,best):
    W,H=1160,920
    items=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Arial,sans-serif" role="img"><title>Conditional geometry study</title><rect width="1160" height="920" fill="#f8fafc"/>']
    def txt(x,y,s,size=16,color="#16324a",weight=400):
        items.append(f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-weight="{weight}">{escape(str(s))}</text>')
    def rect(x,y,w,h,color,stroke="none"):
        items.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{color}" stroke="{stroke}"/>')
    txt(36,44,"PT3.51 | spatial layout, charge contrast and overlap",30,weight=700)
    txt(36,74,"Best sampled layouts (fixed per-pair response proxy) · lengths in unknown interaction range ℓ",17)
    txt(36,100,"L = weak response tag     H = strong response tag     Each colored bar = one mathematical response site, not necessarily a physical plate.",14)
    rect(36,115,14,18,"#277da1");txt(56,129,"L",13);rect(83,115,14,18,"#d97732");txt(103,129,"H",13)
    txt(250,129,"Within-pair distance / between-pair distance",13);txt(733,129,"Ratio | normalized force vs 2-site set",13)
    for j,n in enumerate((2,8,12,24,48)):
        v=next(x for x in best if x["n"]==n and x["policy"]=="pair")
        total=next(x for x in best if x["n"]==n and x["policy"]=="total")
        y=150+j*94;rect(30,y,1100,82,"white","#d5dfe8");txt(48,y+27,f"{n} sites",20,weight=700)
        sites=[i//2*(v['within']+v['between'])+i%2*v['within'] for i in range(n)]
        scale=min(200,430/max(sites[-1],.01))
        for i,z in enumerate(sites):rect(215+z*scale,y+13,3 if n>24 else 5,22,"#d97732" if i%2 else "#277da1")
        txt(215,y+58,f"within {v['within']:.2f} ℓ / between {v['between']:.2f} ℓ",15)
        txt(735,y+30,f"{v['ratio']:g}:1 field magnitude proxy | {v['multiple_of_2_site_baseline']:.3g}×",18,weight=700)
        txt(735,y+58,f"Fixed total tag proxy: {total['multiple_of_2_site_baseline']:.3g}× (separate layout)",14)
    txt(36,650,"What do these results mean?",22,weight=700)
    txt(36,682,"Collective overlap: kernels from different sites add before nonlinear response; overlap can reinforce or cancel.",16)
    txt(36,709,"How do we increase the modeled force?  Vary site separation, relative tag magnitude and ordered orientation together.",16)
    txt(36,736,"Odd or even?  No universal advantage. Odd counts leave one group unmatched; see sampled neighbor-count results.",16)
    txt(36,763,"100% of what?  1× = best sampled two-site set under the same resource convention, not measured thrust.",16)
    txt(36,800,"No manufacturing dimensions or newtons can be inferred without the unknown interaction range and force scale.",16,weight=700)
    txt(36,830,"Geometry in ℓ units is illustrative; plate dimensions, relative absolute charge, efficiency and operating limits are uncalibrated.",15)
    txt(36,867,"Full grid, fixed-total comparisons, sensitivity, and convergence checks: docs/geometry-exploration.md",15)
    items.append("</svg>");path.write_text("\n".join(items)+"\n",encoding="utf-8")
def verify(out):
    names=("geometry-screen.csv","geometry-best.csv","geometry-sensitivity.csv","geometry-study.json")
    for name in names:
        a=ROOT/"results"/name;b=out/"results"/name
        if not a.exists():raise SystemExit("Missing reference "+str(a))
        if name.endswith(".csv"):
            with a.open() as f: ar=list(csv.DictReader(f))
            with b.open() as f: br=list(csv.DictReader(f))
            assert len(ar)==len(br)
            for x,y in zip(ar,br):
                for key in x:
                    try:
                        aa,bb=float(x[key]),float(y[key])
                        assert math.isclose(aa,bb,rel_tol=2e-8,abs_tol=1e-11),(name,key,aa,bb)
                    except ValueError:assert x[key]==y[key]
        else:
            x=json.loads(a.read_text());y=json.loads(b.read_text())
            def cmp(x,y):
                if isinstance(x,dict):
                    assert x.keys()==y.keys()
                    for k in x:cmp(x[k],y[k])
                elif isinstance(x,list):
                    assert len(x)==len(y)
                    for aa,bb in zip(x,y):cmp(aa,bb)
                elif isinstance(x,(int,float)) and not isinstance(x,bool):
                    assert math.isclose(x,y,rel_tol=2e-8,abs_tol=1e-11)
                else:assert x==y
            cmp(x,y)
def main():
    p=argparse.ArgumentParser();p.add_argument("--output-dir",type=Path,required=True);p.add_argument("--verify",action="store_true");a=p.parse_args()
    r=generate(a.output_dir)
    if a.verify:verify(a.output_dir)
    print(json.dumps(dict(screened=r["n_screen"],checks=r["checks"],allPassed=True,verifiedReference=a.verify),indent=2))
if __name__=="__main__":main()
