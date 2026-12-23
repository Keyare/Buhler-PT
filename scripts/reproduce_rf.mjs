/** PT3.51 finite-frequency supplement: synthetic, dimensionless conditional calculations.
 * Run from the repository root: node scripts/reproduce_rf.mjs
 * The full source-domain time-periodic population calculation is independent of any experimental dataset.
 */
import { writeFileSync, mkdirSync } from "node:fs";
import { resolve, dirname } from "node:path";
import { fileURLToPath } from "node:url";

const SQ6=Math.sqrt(6), TAU=2*Math.PI, TANH1=Math.tanh(1);
const layouts={2:[.415,0],8:[.230,.05],12:[.240,.05],24:[.265,.05]};
function mesh(n,dx=.04,margin=16,opts={}){
  const [s,g]=opts.layout??layouts[n],sites=Array.from({length:n},(_,i)=>Math.floor(i/2)*(s+g)+(i%2)*s);
  const edges=[sites[0]-margin,...sites,sites.at(-1)+margin],out=[];
  for(let j=0;j<edges.length-1;j++){const d=edges[j+1]-edges[j],m=Math.max(2,Math.ceil(d/dx-1e-10)),h=d/m;
    for(let k=0;k<m;k++){let z=edges[j]+(k+.5)*h,L=0,H=0,Lz=0,Hz=0;for(let i=0;i<n;i++){let a=(opts.A0??.25)*Math.exp(-Math.abs(z-sites[i])),da=-Math.sign(z-sites[i])*a;if(i%2){H+=a;Hz+=da}else{L+=a;Lz+=da}}
      out.push({L,H,Lz,Hz,h});}}
  return out;
}
function shape(m,a,b,delta=1,opts={}){
  const x=m.L+m.H,xz=m.Lz+m.Hz,y=m.L*a+m.H*b,yz=m.Lz*a+m.Hz*b;
  const u=(x*x+y*y)/2,uz=x*xz+y*yz,v=y*(y*y-3*x*x)/(3*SQ6),vz=((y*y-x*x)*yz-2*y*x*xz)/SQ6;
  const G=opts.G??1,beta=opts.beta??1,c=opts.gapCorrection??0,s=opts.saturation??0;
  // Optional distinct constitutive branches for sensitivity, not fitted or derived physical laws.
  const q=(1+c*u)/(1+s*u),qz=(c-s)*uz/(1+s*u)**2;
  const w=G*v*q,wz=G*(vz*q+v*qz);
  const gate=2*Math.atanh(Math.tanh(beta*u)*Math.tanh(delta));
  const p=1/(1+Math.exp(-w-gate));
  const k=2*(Math.exp(w/2)*Math.cosh(beta*u+delta)+Math.exp(-w/2)*Math.cosh(beta*u-delta));
  return [p,k,wz];
}
function staticForce(n,a,b,dx=.04,delta=1,opts={}){return mesh(n,dx,opts.margin??16,opts).reduce((f,m)=>{const [p,,wz]=shape(m,a,b,delta,opts);return f-(p-.5)*wz*m.h},0)}
function meanTags(r){return [.4/(1+r*r),.4*r*r/(1+r*r)]}
function waveform(r,etaL,etaH,phase,M){
  const [mL,mH]=meanTags(r);let dl=Math.sqrt((1-etaL)*mL),al=Math.sqrt(2*etaL*mL),dh=Math.sqrt((1-etaH)*mH),ah=Math.sqrt(2*etaH*mH);
  return Array.from({length:M},(_,j)=>{const t=TAU*(j+.5)/M;return [(dl+al*Math.cos(t))**2,(dh+ah*Math.cos(t+phase))**2]});
}
function dynamicForce(n,r,etaL,etaH,phase,omega,dx=.04,M=128,delta=1,opts={}){
  const wave=waveform(r,etaL,etaH,phase,M),dt=omega===0?Infinity:TAU/(omega*M);
  let f=0,bound=0,minP=1,maxP=0;
  const ps=new Float64Array(M),ks=new Float64Array(M),wzs=new Float64Array(M),decay=new Float64Array(M);
  for(const m of mesh(n,dx,opts.margin??16,opts)){
    let mean=0,A=1,B=0,total=0;
    for(let j=0;j<M;j++){const [p,k,wz]=shape(m,wave[j][0],wave[j][1],delta,opts);ps[j]=p;ks[j]=k;wzs[j]=wz;bound+=Math.abs(wz)*m.h/(2*M);if(omega===0){mean-=(p-.5)*wz;minP=Math.min(minP,p);maxP=Math.max(maxP,p)}else{let kd=k*dt,q=Math.exp(-kd),one=-Math.expm1(-kd);decay[j]=q;A*=q;B=B*q+p*one;total+=kd}}
    if(omega!==0){let start=B/(-Math.expm1(-total));for(let j=0;j<M;j++){const kd=ks[j]*dt,one=-Math.expm1(-kd),average=ps[j]+(start-ps[j])*one/kd;mean-=(average-.5)*wzs[j];minP=Math.min(minP,start,average);maxP=Math.max(maxP,start,average);start=ps[j]+(start-ps[j])*decay[j]}}
    f+=m.h*mean/M;
  }
  return opts.details?{F:f,meanHalfTV:bound,minP,maxP}:f;
}
function report(){
 const out={schemaVersion:2,assumptions:{A0:.25,beta:1,G:1,delta:1,k0:1,ell:1,meanTagSum:.4,layouts},static:[],phaseFrequency:[],matchedMeanTagProxy:[]};
 for(const n of [2,8,12,24])for(const r of [1,1.5,3,8])out.static.push({n,r,F:staticForce(n,...meanTags(r))});
 for(const n of [2,8,12,24]){
  const r=1,eta=.25;for(const phase of [0,Math.PI/2,Math.PI,-Math.PI/2])for(const omega of [0,.1,1,10,100,1000,10000])out.phaseFrequency.push({n,r,eta,phase,omega,F:dynamicForce(n,r,eta,eta,phase,omega)});
  for(const r of [1.5,8])for(const [etaL,etaH,phase] of [[.25,.25,0],[.25,.25,Math.PI/2],[.25,.25,Math.PI],[.5,0,0],[0,.5,0]])for(const omega of [0,1,10,100]){const d=dynamicForce(n,r,etaL,etaH,phase,omega),base=staticForce(n,...meanTags(r));out.matchedMeanTagProxy.push({n,r,etaL,etaH,phase,omega,F:d,relative:d/base})}
 }
 return out;
}

function phaseSweep(){
 const rows=[];
 for(const r of [1,1.5,8])for(let deg=-180;deg<=180;deg+=15){const p=deg*Math.PI/180;rows.push({n:24,r,etaL:.25,etaH:.25,omega:100,deg,F:dynamicForce(24,r,.25,.25,p,100)})}
 return rows;
}

function diagnostics() {
  const cases=[[24,1,.25,.25,Math.PI/2,100],[24,1,.25,.25,-Math.PI/2,100],[24,1.5,.25,.25,Math.PI/2,100],[24,8,.25,.25,Math.PI/2,100],[24,1.5,0,.5,0,10],[12,1,.25,.25,Math.PI/2,0],[24,1,.25,.25,Math.PI/2,1000],[24,1,.25,.25,0,100],[24,1,.25,.25,Math.PI,100],[24,1.5,0,0,0,10]];
  const convergence=cases.map(c=>{let a=dynamicForce(...c,.04,128),b=dynamicForce(...c,.02,256),d=dynamicForce(...c,.01,512);return {n:c[0],r:c[1],etaL:c[2],etaH:c[3],phase:c[4],omega:c[5],coarse:a,refined:b,fine:d,fineDelta:Math.abs(d-b),relativeFineDelta:Math.abs(d-b)/Math.max(1e-12,Math.abs(d)),static:staticForce(c[0],...meanTags(c[1]),.01)}});
  const extra={negative:dynamicForce(24,1.5,.25,.25,-Math.PI/2,100,.01,512),base:staticForce(24,...meanTags(1.5),.01),highRBase:staticForce(24,...meanTags(8),.01),highRBest:dynamicForce(24,8,.5,0,0,10,.01,512),deltaOff:dynamicForce(24,1,.25,.25,Math.PI/2,100,.02,256,0)};
  const c=convergence;
  const assertions={quasistaticNull:Math.abs(c[5].fine)<1e-10,equalPhaseNull:Math.abs(c[7].fine)<1e-10,oppositePhaseNull:Math.abs(c[8].fine)<1e-10,mirrorPhaseReversal:Math.abs(c[0].fine+c[1].fine)<1e-10,noModulationMatchesStatic:Math.abs(c[9].fine-c[9].static)<1e-10,finiteResponseConvergence:c.filter(x=>Math.abs(x.fine)>1e-8).every(x=>x.relativeFineDelta<.002),phaseControlReversesModerateStack:extra.negative<0&&c[2].fine>0};
  return {convergence,extra,verification:{assertions,allPassed:Object.values(assertions).every(Boolean),numericalExecution:"Pure JavaScript model executed; invocation-specific runtime should be recorded separately."}};
}


/** Independent implicit midpoint discretization of the population ODE.
 * No exponential propagator or interval-average formula is used. Its periodic
 * fixed point is obtained from the composition of midpoint affine updates.
 */
function midpointForce(n,r,etaL,etaH,phase,omega,dx=.02,M=512,opts={}){
  if(!(omega>0))throw Error("midpoint solver requires positive frequency");
  const dt=TAU/(omega*M),wave=waveform(r,etaL,etaH,phase,M);
  let force=0;const aa=new Float64Array(M),bb=new Float64Array(M),wzs=new Float64Array(M);
  for(const m of mesh(n,dx,opts.margin??16,opts)){
    let A=1,B=0;
    for(let j=0;j<M;j++){
      const [p,k,wz]=shape(m,wave[j][0],wave[j][1],1,opts);
      const q=k*dt/2,a=(1-q)/(1+q),b=2*q*p/(1+q);
      aa[j]=a;bb[j]=b;wzs[j]=wz;A*=a;B=a*B+b;
    }
    let start=B/(1-A),mean=0;
    for(let j=0;j<M;j++){
      const end=aa[j]*start+bb[j];mean-=((start+end)/2-.5)*wzs[j];start=end;
    }
    force+=m.h*mean/M;
  }
  return force;
}
function extendedStudy(){
  const compare=[];
  for(const [r,phase,omega] of [[1,Math.PI/2,100],[1.5,Math.PI/2,100],[1.5,-Math.PI/2,100],[8,Math.PI/2,100]]){
    const c=[24,r,.25,.25,phase,omega];
    const coarse=dynamicForce(...c,.04,128,1,{margin:12,details:true});
    const ref=dynamicForce(...c,.02,256,1,{margin:16,details:true});
    const fine=dynamicForce(...c,.01,512,1,{margin:20,details:true});
    const independent=midpointForce(...c,.01,512,{margin:20});
    const tail=dynamicForce(...c,.02,256,1,{margin:20});
    compare.push({r,phase,omega,coarse,ref,fine,independent,tail,
      relativeSolverDifference:Math.abs(independent-fine.F)/Math.max(Math.abs(fine.F),1e-12),
      relativeTailDifference:Math.abs(tail-ref.F)/Math.max(Math.abs(ref.F),1e-12)});
  }
  const joint=[];
  // Deliberately finite screened grid, in units of the unmeasured interaction range.
  for(const s of [.20,.265])for(const g of [.05,.20])for(const r of [1.5,3,8]){
    const opts={layout:[s,g]};
    const base=staticForce(24,...meanTags(r),.08,1,opts);
    for(const eta of [.10,.25])for(const phase of [-Math.PI/2,0,Math.PI/2])for(const omega of [10,100]){
      const F=dynamicForce(24,r,eta,eta,phase,omega,.08,64,1,opts);
      joint.push({within:s,between:g,r,eta,phase,omega,F,base,relative:F/base});
    }
  }
  const refine=(c)=>{const opts={layout:[c.within,c.between]};
    const F=dynamicForce(24,c.r,c.eta,c.eta,c.phase,c.omega,.01,512,1,opts);
    const base=staticForce(24,...meanTags(c.r),.01,1,opts);
    return {...c,F,base,relative:F/base};
  };
  const bestSigned=refine([...joint].sort((a,b)=>b.F-a.F)[0]);
  const bestRatio=refine([...joint].filter(x=>x.base>1e-8).sort((a,b)=>b.relative-a.relative)[0]);
  const sensitivity=[];
  for(const variant of [
    {name:"reference",opts:{}},
    {name:"smaller A0",opts:{A0:.20}},
    {name:"larger A0",opts:{A0:.30}},
    {name:"w = v(1 + 0.1u)",opts:{gapCorrection:.1}},
    {name:"w = v(1 - 0.1u)",opts:{gapCorrection:-.1}},
    {name:"w = v/(1 + 0.25u)",opts:{saturation:.25}},
    {name:"w = v/(1 + u)",opts:{saturation:1}},
    {name:"longer between-pair spacing",opts:{layout:[.265,.20]}}
  ])for(const r of [1.5,8]){
    const base=staticForce(24,...meanTags(r),.02,1,variant.opts);
    const F=dynamicForce(24,r,.25,.25,Math.PI/2,100,.02,256,1,variant.opts);
    sensitivity.push({variant:variant.name,options:variant.opts,r,base,F,relative:F/base});
  }
  // Quasistationary snapshots: hypothetically declining common retained field
  // magnitude, with equal local RF fractions chosen to replace the lost mean-SQUARE
  // contribution, not actual stored energy, charge retention, or a feedback law.
  const retention=[];
  const r=1.5,original=staticForce(24,...meanTags(r),.02);
  for(const lambda of [1,.95,.8,.7,.5]){
    const eta=1-lambda**2,base=staticForce(24,...meanTags(r).map(m=>m*lambda**2),.02);
    for(const phase of [0,Math.PI/2,-Math.PI/2]){
      const F=dynamicForce(24,r,eta,eta,phase,100,.02,256);
      retention.push({lambda,eta,phase,original,rfOff:base,rfOn:F,relativeToOriginal:F/original});
    }
  }
  const assertions={
    halfTotalVariationBound:compare.every(x=>[x.coarse,x.ref,x.fine].every(y=>Math.abs(y.F)<=y.meanHalfTV+1e-10&&y.minP>=-1e-12&&y.maxP<=1+1e-12)),
    independentMidpointAgreement:compare.every(x=>x.relativeSolverDifference<.004),
    spatialTailAgreement:compare.every(x=>x.relativeTailDifference<.001),
    selectedScreeningCasesFinite:[bestSigned,bestRatio].every(x=>Number.isFinite(x.F)&&Number.isFinite(x.relative)),
    noLossCompensationMatchesOriginal:retention.filter(x=>x.lambda===1).every(x=>Math.abs(x.rfOn-original)<1e-10)
  };
  return {independentSolver:compare,jointScreen:{description:"Discrete sampled grid; not a continuous or global optimum.",dx:.08,phaseSamples:64,rows:joint,bestSigned,bestRatio},sensitivity,retention,assertions,allPassed:Object.values(assertions).every(Boolean)};
}
function csv(rows,keys){
  return [keys.join(","),...rows.map(row=>keys.map(k=>{let v=row[k];if(typeof v==="string")return '"'+v.replace(/"/g,'""')+'"';return String(v??"")}).join(","))].join("\n")+"\n";
}

function esc(s){return String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;")}
function chart({title,subtitle,xLabel,yLabel,series,xMin,xMax,yMin,yMax,xTicks,yTicks,xTransform=z=>z}){
 const W=900,H=500,L=92,R=32,T=105,B=90,c=["#126B78","#C05B39","#244E78","#79929D"];
 const X=a=>L+(xTransform(a)-xTransform(xMin))/(xTransform(xMax)-xTransform(xMin))*(W-L-R);
 const Y=a=>H-B-(a-yMin)/(yMax-yMin)*(H-T-B);
 let e=['<svg xmlns="http://www.w3.org/2000/svg" width="900" height="500" viewBox="0 0 900 500" font-family="Arial, Helvetica, sans-serif" role="img">','<title>'+esc(title)+'</title>','<rect width="900" height="500" fill="white"/>'];
 const tx=(x,y,t,sz=14,anchor="start",weight="400",fill="#18354B")=>e.push('<text x="'+x+'" y="'+y+'" font-size="'+sz+'" text-anchor="'+anchor+'" fill="'+fill+'" font-weight="'+weight+'">'+esc(t)+'</text>');
 const ln=(x1,y1,x2,y2,stroke="#DDE6EB",sw=1,extra="")=>e.push('<line x1="'+x1+'" y1="'+y1+'" x2="'+x2+'" y2="'+y2+'" stroke="'+stroke+'" stroke-width="'+sw+'" '+extra+'/>');
 tx(28,34,title,24,"start","700");tx(28,58,subtitle,13,"start","400","#526475");
 for(const v of xTicks){const x=X(v);ln(x,T,x,H-B);tx(x,H-B+21,v,12,"middle","400","#526475")}
 for(const v of yTicks){const y=Y(v);ln(L,y,W-R,y,v===0?"#91A6B1":"#DDE6EB");tx(L-9,y+4,v,12,"end","400","#526475")}
 e.push('<rect x="'+L+'" y="'+T+'" width="'+(W-L-R)+'" height="'+(H-T-B)+'" stroke="#18354B" stroke-width="1" fill="none"/>');
 tx((L+W-R)/2,H-40,xLabel,15,"middle");e.push('<text x="24" y="'+((T+H-B)/2)+'" font-size="14" text-anchor="middle" fill="#18354B" transform="rotate(-90 24 '+((T+H-B)/2)+')">'+esc(yLabel)+'</text>');
 series.forEach((s,i)=>{let color=c[i];e.push('<polyline points="'+s.data.map(([x,y])=>X(x).toFixed(2)+','+Y(y).toFixed(2)).join(' ')+'" stroke="'+color+'" stroke-width="2.7" fill="none" '+(i===1?'stroke-dasharray="7 4"':'')+'/>');for(const [x,y] of s.data){e.push('<circle cx="'+X(x).toFixed(2)+'" cy="'+Y(y).toFixed(2)+'" r="3.1" fill="'+color+'"/>')}const x=100+i*(780/series.length);ln(x,83,x+24,83,color,2.8,i===1?'stroke-dasharray="7 4"':'');tx(x+30,88,s.name,13)});
 tx(28,H-13,"Synthetic normalized response only; no measured RF enhancement or absolute thrust.",11,"start","400","#526475");e.push("</svg>");return e.join("\n");
}
function figures(result){
 const phase=result.phaseSweep, pf=result.phaseFrequency;
 const freq=chart({title:"Frequency-dependent directional control",subtitle:"24 sites | equal mean charge magnitudes | RF fraction 0.25 on each group",xLabel:"Angular modulation frequency / rate scale (ω/k₀, logarithmic)",yLabel:"Mean normalized force × 1000",xMin:.1,xMax:10000,yMin:-7,yMax:7,xTicks:[.1,1,10,100,1000,10000],yTicks:[-6,-4,-2,0,2,4,6],xTransform:Math.log10,series:[{name:"+90° phase",data:pf.filter(v=>v.n===24&&v.phase===Math.PI/2&&v.omega>0).map(v=>[v.omega,v.F*1000])},{name:"−90° phase",data:pf.filter(v=>v.n===24&&v.phase===-Math.PI/2&&v.omega>0).map(v=>[v.omega,v.F*1000])},{name:"0° and 180° (null)",data:pf.filter(v=>v.n===24&&v.phase===0&&v.omega>0).map(v=>[v.omega,v.F*1000])}]});
 const ps=chart({title:"Phase changes direction and mean response",subtitle:"24 sites | ω/k₀ = 100 | RF fraction 0.25 on both groups | fixed mean tag sum",xLabel:"Relative modulation phase (degrees)",yLabel:"Mean normalized force × 1000",xMin:-180,xMax:180,yMin:-7,yMax:13,xTicks:[-180,-90,0,90,180],yTicks:[-6,-3,0,3,6,9,12],series:[{name:"Mean ratio 1:1",data:phase.filter(v=>v.r===1).map(v=>[v.deg,v.F*1000])},{name:"Mean ratio 1.5:1",data:phase.filter(v=>v.r===1.5).map(v=>[v.deg,v.F*1000])},{name:"Mean ratio 8:1",data:phase.filter(v=>v.r===8).map(v=>[v.deg,v.F*1000])}]});
 const sig=chart({title:"RF control of two alternating response groups",subtitle:"Illustrative equal mean tags and 90° phase difference; fixed site coupling",xLabel:"Fraction of modulation cycle",yLabel:"Dimensionless response tag t",xMin:0,xMax:1,yMin:0,yMax:.65,xTicks:[0,.25,.5,.75,1],yTicks:[0,.1,.2,.3,.4,.5,.6],series:[{name:"Group L",data:Array.from({length:65},(_,i)=>{let θ=TAU*i/64;return [i/64,(Math.sqrt(.75*.2)+Math.sqrt(2*.25*.2)*Math.cos(θ))**2]})},{name:"Group H",data:Array.from({length:65},(_,i)=>{let θ=TAU*i/64;return [i/64,(Math.sqrt(.75*.2)+Math.sqrt(2*.25*.2)*Math.cos(θ+Math.PI/2))**2]})}]});
 const ret=result.extendedStudy.retention;
 const retplot=chart({title:"Can modulation compensate for a declining local field?",subtitle:"24 sites | r = 1.5 | ω/k₀ = 100 | mean-square proxy restored, not actual trapped charge",xLabel:"Remaining retained-field magnitude / initial magnitude",yLabel:"Mean force / original static force",xMin:.5,xMax:1,yMin:-1,yMax:3,xTicks:[.5,.7,.8,.95,1],yTicks:[-1,0,1,2,3],series:[
 {name:"RF off",data:ret.filter(x=>x.phase===0).map(x=>[x.lambda,x.rfOff/x.original]).reverse()},
 {name:"RF +90°",data:ret.filter(x=>x.phase===Math.PI/2).map(x=>[x.lambda,x.relativeToOriginal]).reverse()},
 {name:"RF 0°",data:ret.filter(x=>x.phase===0).map(x=>[x.lambda,x.relativeToOriginal]).reverse()},
 {name:"RF −90°",data:ret.filter(x=>x.phase===-Math.PI/2).map(x=>[x.lambda,x.relativeToOriginal]).reverse()}]});
 return {"rf-phase-frequency.svg":freq,"rf-phase-control.svg":ps,"rf-charge-modulation.svg":sig,"rf-retention-control.svg":retplot};
}
const result=report();
result.phaseSweep=phaseSweep();
Object.assign(result,diagnostics());
result.extendedStudy=extendedStudy();
if(!result.verification.allPassed||!result.extendedStudy.allPassed) throw Error("RF numerical check failed: "+JSON.stringify(result.extendedStudy.assertions));
const args=process.argv.slice(2),ix=args.indexOf("--output-dir");
if(ix>=0&&!args[ix+1])throw Error("--output-dir requires a directory");
const root=ix>=0?resolve(args[ix+1]):resolve(dirname(fileURLToPath(import.meta.url)),"..");
mkdirSync(resolve(root,"results"),{recursive:true});
mkdirSync(resolve(root,"figures"),{recursive:true});
writeFileSync(resolve(root,"results/rf-control.json"),JSON.stringify(result,null,2)+"\n");
writeFileSync(resolve(root,"results/rf-joint-screen.csv"),csv(result.extendedStudy.jointScreen.rows,["within","between","r","eta","phase","omega","F","base","relative"]));
writeFileSync(resolve(root,"results/rf-sensitivity.csv"),csv(result.extendedStudy.sensitivity,["variant","r","base","F","relative"]));
writeFileSync(resolve(root,"results/rf-retention.csv"),csv(result.extendedStudy.retention,["lambda","eta","phase","original","rfOff","rfOn","relativeToOriginal"]));
for(const [name,contents] of Object.entries(figures(result)))writeFileSync(resolve(root,"figures",name),contents+"\n");
console.log("PASS: RF circulation, symmetry, phase control, convergence, independent midpoint, variation bound and sensitivity study.");
