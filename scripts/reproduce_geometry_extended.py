#!/usr/bin/env python3
"""PT3.51 extension: finite grids with fixed material-response weight and span.

The original screen and its references remain in reproduce_geometry.py. This
independent mesh implementation tests the same force ansatz on declared
hypothetical resource conventions. No measured force, length or material is
used. All outputs are generated into an explicitly selected directory.
"""
import argparse
import csv
import json
import math
from pathlib import Path
from xml.sax.saxutils import escape
import xml.etree.ElementTree as ET
from reproduce_geometry import COUNTS, SP, GAPS, RATIOS, mesh, force

ROOT = Path(__file__).resolve().parents[1]
WITHIN = tuple(sorted(set(SP + (.415, .230, .240, .265))))
LEGACY = {2: (.415, 0.), 8: (.230, .05), 12: (.240, .05), 24: (.265, .05)}
POLICIES = ("unit_pair", "unit_total", "fixed_structure_raw_total", "fixed_structure_weighted_total")
SPANS = (.45, 3.75, 8.)
GAP_RATIOS = (.125, .25, .5, 1.)
SCREEN_STEP, REFINE_STEP, FINE_STEP = .09, .025, .0125
NAMES = ("geometry-extended-screen.csv", "geometry-extended-best.csv", "geometry-extended-sensitivity.csv", "geometry-extended.json")
EVEN_COUNTS = (2, 8, 12, 24, 48)

def positions(n, s, g):
    return [i//2*(s+g)+i%2*s for i in range(n)]

def fast_mesh(n, s, g, dx=SCREEN_STEP, tail=12.):
    """Prefix/suffix recurrence, mathematically equivalent to direct site sum."""
    z = positions(n,s,g)
    left, right = [], [None]*n
    L=H=0.
    for i,x in enumerate(z):
        fac=math.exp(z[i-1]-x) if i else 0.
        L=L*fac+(.25 if i%2==0 else 0.)
        H=H*fac+(.25 if i%2 else 0.)
        left.append((L,H))
    L=H=0.
    for i in range(n-1,-1,-1):
        fac=math.exp(z[i]-z[i+1]) if i+1<n else 0.
        L=L*fac+(.25 if i%2==0 else 0.)
        H=H*fac+(.25 if i%2 else 0.)
        right[i]=(L,H)
    edges=[z[0]-tail]+z+[z[-1]+tail]
    out=[]
    for j,(lo,hi) in enumerate(zip(edges,edges[1:])):
        k=max(1,math.ceil((hi-lo)/dx)); h=(hi-lo)/k
        for t in range(k):
            x=lo+(t+.5)*h
            if j:
                al,bl=left[j-1]; fac=math.exp(z[j-1]-x); al*=fac; bl*=fac
            else: al=bl=0.
            if j<n:
                ar,br=right[j]; fac=math.exp(x-z[j]); ar*=fac; br*=fac
            else: ar=br=0.
            out.append((al+ar,bl+br,-al+ar,-bl+br,h))
    return out

def resources(n,r,policy):
    nl,nh=(n+1)//2,n//2
    nu=2./n if policy.startswith("fixed_structure") else 1.
    if policy=="unit_pair":
        tl=.4/(1+r*r)
    elif policy=="fixed_structure_weighted_total":
        tl=.4/(nu*(nl+nh*r*r))
    else:
        tl=.4/(nl+nh*r*r)
    th=tl*r*r
    return nu,tl,th

def scaled(m,nu):
    return [(L*nu,H*nu,Lz*nu,Hz*nu,h) for L,H,Lz,Hz,h in m] if nu!=1. else m

def evaluate(family,n,s,g,r,policy,span,m,**kwargs):
    nu,a,b=resources(n,r,policy)
    f,bound,peak=force(scaled(m,nu),a,b,**kwargs)
    return dict(family=family,n=n,within=s,between=g,span=span,ratio=r,policy=policy,
                site_weight=nu,total_structure_weight=n*nu,t_low=a,t_high=b,
                raw_tag_sum=((n+1)//2)*a+(n//2)*b,
                weighted_tag_sum=nu*(((n+1)//2)*a+(n//2)*b),F=f,halfTV=bound,peak_u=peak)

def scan():
    rows=[]
    for n in COUNTS:
        for s in WITHIN:
            for g in (GAPS if n>2 else (0.,)):
                m=fast_mesh(n,s,g)
                span=positions(n,s,g)[-1]
                for r in RATIOS:
                    for p in POLICIES:
                        rows.append(evaluate("spacing_grid",n,s,g,r,p,span,m))
        # Fixed end-to-end site-center spans (in reference interaction lengths).
        # Keep the ratio g/s fixed while refining the number of response sites.
        for span in SPANS:
            for q in (GAP_RATIOS if n>2 else (0.,)):
                s=span/(n//2+((n-1)//2)*q); g=q*s
                m=fast_mesh(n,s,g)
                for r in RATIOS:
                    for p in POLICIES[2:]:
                        rows.append(evaluate("fixed_span",n,s,g,r,p,span,m))
    return rows

def groupkey(v):
    return v["family"],v["n"],v["policy"],v["span"] if v["family"]=="fixed_span" else 0.

def recompute(v,dx=REFINE_STEP,tail=16.,**kwargs):
    n,s,g,r,p,span=(v[k] for k in ("n","within","between","ratio","policy","span"))
    return evaluate(v["family"],n,s,g,r,p,span,fast_mesh(n,s,g,dx,tail),**kwargs)

def best_rows(rows):
    groups={}
    for v in rows: groups.setdefault(groupkey(v),[]).append(v)
    best=[]
    for group in groups.values():
        shortlist=sorted(group,key=lambda x:x["F"],reverse=True)[:5]
        best.append(max((recompute(v) for v in shortlist),key=lambda x:x["F"]))
    baseline=next(v["F"] for v in best if groupkey(v)==("spacing_grid",2,"unit_pair",0.))
    for v in best:
        v["multiple_of_extended_two_site_unit_pair"]=v["F"]/baseline
    return best,baseline

def checks(best):
    rows=[]
    for v in best:
        if v["n"] not in EVEN_COUNTS: continue
        # Check every best candidate in spacing_grid and fixed_span,
        # independent direct-site and prefix/suffix meshes with identical quadrature.
        n,s,g,r,p=(v[k] for k in ("n","within","between","ratio","policy"))
        nu,a,b=resources(n,r,p)
        m=scaled(fast_mesh(n,s,g,FINE_STEP,20.),nu)
        f,bound,peak=force(m,a,b)
        direct=force(scaled(mesh(n,s,g,FINE_STEP,20.),nu),a,b)[0]
        mirrored=force([(L,H,-Lz,-Hz,h) for L,H,Lz,Hz,h in reversed(m)],a,b)[0]
        gate_off=force(m,a,b,delta=0.)[0]
        # Resource identities checked separately from quadrature.
        fixed_structure=(not p.startswith("fixed_structure") or math.isclose(n*nu,2.))
        fixed_tags=(p!="fixed_structure_weighted_total" or math.isclose(v["weighted_tag_sum"],.4))
        refine=abs(f-v["F"])
        # Relative differences near zero are ill-conditioned: use a small
        # absolute floor. Retain the raw values for inspection.
        passed=(refine<=.02*abs(f)+2e-10 and abs(f-direct)<2e-10
                and abs(f+mirrored)<2e-10 and abs(gate_off)<1e-5
                and abs(f)<=bound+1e-10 and fixed_structure and fixed_tags)
        rows.append(dict(key=groupkey(v),fine=f,refinement_abs=refine,
                         direct_mesh_residual=abs(f-direct),mirror_residual=abs(f+mirrored),
                         gate_off=gate_off,peak_u=peak,halfTV_bound=bound,
                         fixed_structure_identity=fixed_structure,weighted_tag_identity=fixed_tags,
                         passed=passed))
    if not all(x["passed"] for x in rows): raise RuntimeError("Geometry extension check failed: "+str([x for x in rows if not x["passed"]]))
    return rows

def sensitivities(best):
    rows=[]
    variants=(("base",{}),("angle_30_deg",{"angle":30.}),("angle_90_deg",{"angle":90.}),
              ("higher_order_plus_0.1u",{"correction":.1}),("higher_order_minus_0.1u",{"correction":-.1}),
              ("saturating_0.25u",{"saturation":.25}),("saturating_u",{"saturation":1.}),
              ("gate_delta_0.5",{"delta":.5}))
    for v in best:
        if v["n"] not in EVEN_COUNTS:continue
        n,s,g,r,p=(v[k] for k in ("n","within","between","ratio","policy"))
        m=fast_mesh(n,s,g,FINE_STEP,20.)
        for name,kws in variants:
            z=evaluate(v["family"],n,s,g,r,p,v["span"],m,**kws)
            z["variant"]=name
            z["max_abs_higher_order_fraction"]=abs(kws.get("correction",0.))*z["peak_u"]
            rows.append(z)
    return rows

def legacy_audit():
    rows=[]
    for n,(s,g) in LEGACY.items():
        for p in POLICIES:
            for r in RATIOS:
                rows.append(evaluate("legacy_fixed_preset",n,s,g,r,p,positions(n,s,g)[-1],
                                     fast_mesh(n,s,g,FINE_STEP,20.)))
    return rows

def csv_write(path,rows):
    with path.open("w",encoding="utf-8",newline="") as file:
        writer=csv.DictWriter(file,fieldnames=list(rows[0]),lineterminator="\n")
        writer.writeheader();writer.writerows(rows)

def poster(path,best,base):
    W,H=1160,1135
    out=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Arial,sans-serif" role="img"><title>PT3.51 conditional geometry and resource comparison</title><rect width="{W}" height="{H}" fill="#f8fafc"/>']
    def txt(x,y,t,s=16,c="#16324a",w=400):
        out.append(f'<text x="{x}" y="{y}" font-size="{s}" fill="{c}" font-weight="{w}">{escape(str(t))}</text>')
    def rect(x,y,w,h,c,stroke="none"):
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{c}" stroke="{stroke}"/>')
    def pick(n,p,span=None):
        return next(v for v in best if v["n"]==n and v["policy"]==p and
                    (v["family"]=="spacing_grid" if span is None else v["family"]=="fixed_span" and v["span"]==span))
    txt(36,44,"PT3.51 | geometry, charge contrast and resource limits",29,w=700)
    txt(36,75,"Conditional calculations only · mathematical response sites, not specified physical plates",17)
    txt(36,102,"Lengths are center-to-center site intervals in unknown interaction lengths ℓ; the bars indicate relative position.",15)
    rect(36,118,14,18,"#277da1");txt(58,132,"L = weak tag",13);rect(164,118,14,18,"#d97732");txt(187,132,"H = strong tag",13)
    txt(36,166,"Best sampled layout with constant per-pair tag proxy and unit response weight",19,w=700)
    for j,n in enumerate(EVEN_COUNTS):
        v=pick(n,"unit_pair"); y=181+j*76
        rect(30,y,1100,68,"white","#d5dfe8");txt(48,y+25,f"{n} sites",18,w=700)
        pos=positions(n,v["within"],v["between"]); scale=min(180.,415/max(pos[-1],.01))
        for i,z in enumerate(pos):rect(205+z*scale,y+11,3 if n>24 else 5,18,"#d97732" if i%2 else "#277da1")
        between = "N/A" if n==2 else f"{v['between']:.3g}ℓ"
        txt(205,y+51,f"within {v['within']:.3g}ℓ / between {between}",16)
        txt(695,y+24,f"{v['ratio']:g}:1 field proxy · {v['F']/base:.3g}× two-site baseline",16,w=700)
        txt(695,y+50,f"F = {v['F']:.4g} (dimensionless)  |  peak u = {v['peak_u']:.3g}",14)
    txt(36,590,"Does the same gain survive when modeled resources are held fixed?",20,w=700)
    txt(36,615,"Each entry is the best sampled dimensionless response in its own resource convention; common denominator:",14)
    txt(36,638,f"extended two-site unit-pair reference F = {base:.5g}. Neither resource proxy equals measured energy or power.",14)
    xs=[48,170,356,550,758,946]; heads=["Sites","Unit pair","Unit total tag","Fixed structure","Fixed structure","Fixed span 3.75ℓ"]
    for x,t in zip(xs,heads):txt(x,669,t,13,w=700)
    txt(xs[3],687,"raw total tag",12);txt(xs[4],687,"weighted total tag",12);txt(xs[5],687,"weighted tag",12)
    for j,n in enumerate(EVEN_COUNTS):
        y=704+j*32;rect(36,y-3,1087,28,"#e9f1f5" if j%2==0 else "white")
        txt(xs[0]+2,y+16,str(n),15,w=700)
        for x,v in zip(xs[1:],[pick(n,"unit_pair"),pick(n,"unit_total"),pick(n,"fixed_structure_raw_total"),
                                 pick(n,"fixed_structure_weighted_total"),pick(n,"fixed_structure_weighted_total",3.75)]):
            txt(x,y+16,f"{v['F']/base:.3g}×",15)
    txt(36,896,"Collective overlap: summed site tensors enter nonlinear invariants; overlap may reinforce or cancel.",15)
    txt(36,923,"Odd or even?  The scanned adjacent counts favor some layouts, but count parity alone is not decisive.",15)
    txt(36,950,"How high can 48 plates get?  Unknown: a plate-to-site map, interaction length and physical force scale are missing.",15,w=700)
    txt(36,978,"What does 1× mean?  The stated two-site synthetic reference, not the measured output of a plate set.",15)
    txt(36,1005,"High-density calculations use an unvalidated cubic gap law; higher-order and saturating variants can alter the result.",15)
    txt(36,1032,"Full grids, numerical checks, fixed physical-span scenarios and sensitivity: docs/geometry-exploration.md",15)
    txt(36,1070,"No absolute thrust, efficiency, manufacturing dimensions, or operating parameters follow from this figure.",16,w=700)
    out.append("</svg>"); path.write_text("\n".join(out)+"\n",encoding="utf-8")

def generate(output):
    res=output/"results"; fig=output/"figures";res.mkdir(parents=True,exist_ok=True);fig.mkdir(parents=True,exist_ok=True)
    rows=scan(); best,base=best_rows(rows); verified=checks(best); sens=sensitivities(best); legacy=legacy_audit()
    summary=dict(schemaVersion=1,scope="Conditional geometry with fixed structural response weight; no physical calibration.",
                 parameters=dict(counts=COUNTS,within=WITHIN,gaps=GAPS,field_ratios=RATIOS,
                                 fixed_spans=SPANS,gap_ratios=GAP_RATIOS,policies=POLICIES,
                                 screen_dx=SCREEN_STEP,refine_dx=REFINE_STEP,fine_dx=FINE_STEP,
                                 shortlist=5,source_amplitude=.25,ell=1.,beta=1.,G=1.,delta=1.),
                 screen_count=len(rows),best=best,legacy_presets=legacy,checks=verified,
                 common_reference=base,allPassed=True)
    csv_write(res/NAMES[0],rows);csv_write(res/NAMES[1],best);csv_write(res/NAMES[2],sens)
    (res/NAMES[3]).write_text(json.dumps(summary,indent=2)+"\n",encoding="utf-8")
    poster(fig/"pt351-plate-configuration-guide.svg",best,base)
    return summary

def verify(output):
    def compare(a,b):
        if isinstance(a,dict):
            if a.keys()!=b.keys():raise AssertionError("keys differ")
            for k in a:compare(a[k],b[k])
        elif isinstance(a,list):
            if len(a)!=len(b):raise AssertionError("length differs")
            for x,y in zip(a,b):compare(x,y)
        elif isinstance(a,(float,int)) and not isinstance(a,bool):
            if not math.isclose(a,b,rel_tol=2e-8,abs_tol=2e-11):raise AssertionError((a,b))
        elif a!=b:raise AssertionError((a,b))
    for name in NAMES:
        a,b=ROOT/"results"/name,output/"results"/name
        if name.endswith(".json"):
            compare(json.loads(a.read_text()),json.loads(b.read_text()))
        else:
            with a.open(newline="",encoding="utf-8") as f: aa=list(csv.DictReader(f))
            with b.open(newline="",encoding="utf-8") as f: bb=list(csv.DictReader(f))
            if len(aa)!=len(bb):raise AssertionError(name)
            for x,y in zip(aa,bb):
                if x.keys()!=y.keys():raise AssertionError(name)
                for k in x:
                    try: ax,by=float(x[k]),float(y[k])
                    except ValueError:
                        if x[k]!=y[k]:raise AssertionError((name,k,x[k],y[k]))
                    else: compare(ax,by)
    assert ET.parse(output/"figures"/"pt351-plate-configuration-guide.svg").getroot().tag=="{http://www.w3.org/2000/svg}svg"

def main():
    p=argparse.ArgumentParser();p.add_argument("--output-dir",type=Path,required=True);p.add_argument("--verify",action="store_true")
    a=p.parse_args()
    if a.output_dir.resolve()==ROOT: raise SystemExit("Use a separate generated-output directory to preserve references.")
    report=generate(a.output_dir)
    if a.verify:verify(a.output_dir)
    print(json.dumps(dict(screen_count=report["screen_count"],checks=len(report["checks"]),allPassed=True,verified_reference=a.verify),indent=2))

if __name__=="__main__":main()
