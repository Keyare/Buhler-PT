/** PT3.51 finite-frequency supplement: synthetic, dimensionless conditional calculations.
 * Run from the repository root: node scripts/reproduce_rf.mjs
 * The full source-domain time-periodic population calculation is independent of any experimental dataset.
 */
import { writeFileSync, mkdirSync } from "node:fs";

const SQ6=Math.sqrt(6), TAU=2*Math.PI, TANH1=Math.tanh(1);
const layouts={2:[.415,0],8:[.230,.05],12:[.240,.05],24:[.265,.05]};
function mesh(n,dx=.04,margin=16){
  const [s,g]=layouts[n],sites=Array.from({length:n},(_,i)=>Math.floor(i/2)*(s+g)+(i%2)*s);
  const edges=[sites[0]-margin,...sites,sites.at(-1)+margin],out=[];
  for(let j=0;j<edges.length-1;j++){const d=edges[j+1]-edges[j],m=Math.max(2,Math.ceil(d/dx-1e-10)),h=d/m;
    for(let k=0;k<m;k++){let z=edges[j]+(k+.5)*h,L=0,H=0,Lz=0,Hz=0;for(let i=0;i<n;i++){let a=.25*Math.exp(-Math.abs(z-sites[i])),da=-Math.sign(z-sites[i])*a;if(i%2){H+=a;Hz+=da}else{L+=a;Lz+=da}}
      out.push({L,H,Lz,Hz,h});}}
  return out;
}
function shape(m,a,b,delta=1){
  const x=m.L+m.H,xz=m.Lz+m.Hz,y=m.L*a+m.H*b,yz=m.Lz*a+m.Hz*b;
  const u=(x*x+y*y)/2,w=y*(y*y-3*x*x)/(3*SQ6),wz=((y*y-x*x)*yz-2*y*x*xz)/SQ6;
  const gate=2*Math.atanh(Math.tanh(u)*Math.tanh(delta));
  const p=1/(1+Math.exp(-w-gate));
  const k=2*(Math.exp(w/2)*Math.cosh(u+delta)+Math.exp(-w/2)*Math.cosh(u-delta));
  return [p,k,wz];
}
function staticForce(n,a,b,dx=.04,delta=1){return mesh(n,dx).reduce((f,m)=>{const [p,,wz]=shape(m,a,b,delta);return f-(p-.5)*wz*m.h},0)}
function meanTags(r){return [.4/(1+r*r),.4*r*r/(1+r*r)]}
function waveform(r,etaL,etaH,phase,M){
  const [mL,mH]=meanTags(r);let dl=Math.sqrt((1-etaL)*mL),al=Math.sqrt(2*etaL*mL),dh=Math.sqrt((1-etaH)*mH),ah=Math.sqrt(2*etaH*mH);
  return Array.from({length:M},(_,j)=>{const t=TAU*(j+.5)/M;return [(dl+al*Math.cos(t))**2,(dh+ah*Math.cos(t+phase))**2]});
}
function dynamicForce(n,r,etaL,etaH,phase,omega,dx=.04,M=128,delta=1){
  const wave=waveform(r,etaL,etaH,phase,M),dt=omega===0?Infinity:TAU/(omega*M);
  let f=0;
  const ps=new Float64Array(M),ks=new Float64Array(M),wzs=new Float64Array(M),decay=new Float64Array(M);
  for(const m of mesh(n,dx)){
    let mean=0,A=1,B=0,total=0;
    for(let j=0;j<M;j++){const [p,k,wz]=shape(m,wave[j][0],wave[j][1],delta);ps[j]=p;ks[j]=k;wzs[j]=wz;if(omega===0)mean-=(p-.5)*wz;else{let kd=k*dt,q=Math.exp(-kd),one=-Math.expm1(-kd);decay[j]=q;A*=q;B=B*q+p*one;total+=kd}}
    if(omega!==0){let start=B/(-Math.expm1(-total));for(let j=0;j<M;j++){const kd=ks[j]*dt,one=-Math.expm1(-kd),average=ps[j]+(start-ps[j])*one/kd;mean-=(average-.5)*wzs[j];start=ps[j]+(start-ps[j])*decay[j]}}
    f+=m.h*mean/M;
  }
  return f;
}
function report(){
 const out={assumptions:{A0:.25,beta:1,G:1,delta:1,k0:1,ell:1,meanTagSum:.4,layouts},static:[],phaseFrequency:[],matchedEnergy:[]};
 for(const n of [2,8,12,24])for(const r of [1,1.5,3,8])out.static.push({n,r,F:staticForce(n,...meanTags(r))});
 for(const n of [2,8,12,24]){
  const r=1,eta=.25;for(const phase of [0,Math.PI/2,Math.PI,-Math.PI/2])for(const omega of [0,.1,1,10,100,1000,10000])out.phaseFrequency.push({n,r,eta,phase,omega,F:dynamicForce(n,r,eta,eta,phase,omega)});
  for(const r of [1.5,8])for(const [etaL,etaH,phase] of [[.25,.25,0],[.25,.25,Math.PI/2],[.25,.25,Math.PI],[.5,0,0],[0,.5,0]])for(const omega of [0,1,10,100]){const d=dynamicForce(n,r,etaL,etaH,phase,omega),base=staticForce(n,...meanTags(r));out.matchedEnergy.push({n,r,etaL,etaH,phase,omega,F:d,relative:d/base})}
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
 return {"rf-phase-frequency.svg":freq,"rf-phase-control.svg":ps,"rf-charge-modulation.svg":sig};
}
const result=report();
result.phaseSweep=phaseSweep();
Object.assign(result,diagnostics());
if(!result.verification.allPassed) throw Error("RF numerical check failed");
mkdirSync(new URL("../results/",import.meta.url),{recursive:true});
mkdirSync(new URL("../figures/",import.meta.url),{recursive:true});
writeFileSync(new URL("../results/rf-control.json",import.meta.url),JSON.stringify(result,null,2)+"\n");
for(const [name,contents] of Object.entries(figures(result)))writeFileSync(new URL("../figures/"+name,import.meta.url),contents+"\n");
console.log("PASS: RF circulation, symmetry, phase control and convergence checks.");
