const fs=require('fs');
const {faceModel,EPS,K,sinc,rad,testStack,commonOrder,scanOne,defaults,prepare,solve,collective,collectiveKernel,collectiveReference}=require("./model.cjs");
 const assert=require('node:assert/strict');
 const core=fs.readFileSync(__dirname+'/model.cjs','utf8').split('module.exports=')[0];
 const html=fs.readFileSync(__dirname+'/../index.html','utf8');
 assert.equal(core,html.slice(html.indexOf('const REV='),html.indexOf('function pinPanel()')));
 const oldRows=fs.readFileSync(__dirname+'/../../results/geometry-best.csv','utf8').trim().split('\n').slice(1);
 const maxErr=[0,0,0];
 for(const row of oldRows){
  const [n,s,g,ratio,policy,l,h,score,bound,peak]=row.trim().split(',');
  const ref=collectiveReference(+n,+s,+g,+ratio,policy);
  const diffs=[ref.score-score,ref.bound-bound,ref.peak-peak];
  diffs.forEach((d,i)=>{maxErr[i]=Math.max(Math.abs(d),maxErr[i]);assert(Math.abs(d)<1e-11)});
 }
 console.log('Archived runs',oldRows.length,'maxAbsErr',maxErr);
 for(const n of [2,23,24,25,48]){
  const s=n===2?.45:.3, r=collectiveReference(n,s);
  const z=Array.from({length:n-1},(_,i)=>i%2?.05:s),tags=Array.from({length:n},(_,i)=>.4/65*(i%2?64:1));
  const a=collectiveKernel(z,tags),b=collectiveKernel(z,tags,1,'fine'),back=collectiveKernel(z.reverse(),tags.reverse(),1,'fine');
  const midpoint=collectiveReference(n,s,.05,8,'pair',.001).score;
  assert(Math.abs(b.score-midpoint)<1e-8);
  assert(Math.abs(b.score+back.score)<1e-14);
  assert(Math.abs(a.score-b.score)<1e-9);
  console.log('reference',n,r.score,a.score,b.score,b.score-a.score,midpoint);
 }
 const run=(p,q='fine')=>collective(p,solve(p),q);
 for(const collBudget of ['fixed','unit','charge']){
  for(const d of [{bend:0},{V:0},{er:1},{bend:0,gaps:[1,2,1]}]){
   const m=run({...defaults,...d,collBudget});assert.equal(m.score,0);assert(m.mirror||m.equal);
  }
  const p={...defaults,collBudget,bend:0,gaps:[3,4,5]};
  const a=run(p),b=run({...p,gaps:[5,4,3]});
  assert(Math.abs(a.score+b.score)<1e-16);assert(Math.abs(a.score)>0);
  assert.equal(run({...p,startFace:'neg'}).score,a.score);
  const basic=run({...defaults,collBudget});
  const zero=run({...defaults,collBudget,V:0});assert.equal(zero.peakTag,0);
  console.log('default',collBudget,basic.score,basic.error,basic.peakTag,basic.local,basic.metal);
  const q=run({...defaults,collBudget,bend:0});assert(Math.abs(q.tags[0]-.2)<1e-12);
  const vdown=run({...defaults,collBudget,V:12.5}); assert(collBudget==='charge'?vdown.score!==basic.score:vdown.score===basic.score);
  const st=performance.now();let largest=0,worst=0,ng=0,tot=0;
  for(let n=1;n<=48;n++)for(const g of [.001,.01,.1,.5,2,4,10,20]){
   const q={...defaults,N:n,wiring:'paired',g,collBudget};
   const r=solve(q);const c=collective(q,r);tot+=c.score;assert(c.valid);
   assert(Math.abs(c.score)<c.bound+1e-10);assert(c.sites===4*n-2);assert(c.local.length===2*n-1);
   const c2=collective(q,solve(q,prepare(q),false));assert.equal(c2.score,c.score);ng++;
  }
  console.log('normal performance ms per 384 paired stacks',collBudget,(performance.now()-st)/2,tot);
  for(let n=1;n<=48;n++)for(const g of [.001,.01,.1,.5,2,4,10,20]){
   const q={...defaults,N:n,wiring:'paired',g,collBudget};
   const f=run(q);largest=Math.max(largest,Math.abs(f.score));worst=Math.max(worst,f.error);
  }
  console.log('Refinement max absolute change',collBudget,worst,'peak',largest);
 }

// Independent line integral with directly evaluated charge and face positions.
{
 const assert=require('node:assert/strict');
 const A=[.09501250983763744,.2816035507792589,.4580167776572274,.6178762444026437,.755404408355003,.865631202387832,.9445750230732326,.9894009349916499], W=[.1894506104550685,.1826034150449236,.16915651939500254,.14959598881657673,.12462897125553387,.09515851168249278,.06225352393864789,.02715245941175409];
 function direct(p,r){
  const faces=faceModel(p,r).faces;
  const ts=faces.map(s=>s.bound*s.bound);
  const pts=faces.map(s=>s.z/p.collRange),sum=ts.reduce((a,b)=>a+b,0);
  const k=p.collBudget==='charge'?(.2/(EPS*2.5*6.25e6)**2):.2*pts.length/sum,nu=p.collBudget==='unit'?1:2/pts.length;
  const y=ts.map(v=>v*k);
  const bound=[pts[0]-16,...pts,pts.at(-1)+16];
  let f=0;
  for(let j=1;j<bound.length;j++){
   const lo=bound[j-1],hi=bound[j],count=Math.ceil((hi-lo)/1),h=(hi-lo)/count;
   for(let i=0;i<count;i++)for(let k=0;k<8;k++)for(const sign of [-1,1]){
    const z=lo+h*(i+.5+.5*sign*A[k]);
    let X=0,Y=0,Xz=0,Yz=0;
    for(let l=0;l<pts.length;l++){
     const a=.25*nu*Math.exp(-Math.abs(z-pts[l])),b=a*y[l],ds=z<pts[l]?1:-1;
     X+=a;Y+=b;Xz+=ds*a;Yz+=ds*b;
    }
    const u=(X*X+Y*Y)/2,w=Y*(Y*Y-3*X*X)/(3*Math.sqrt(6)),d=((Y*Y-X*X)*Yz-2*X*Y*Xz)/Math.sqrt(6),gate=2*Math.atanh(Math.tanh(u)*Math.tanh(1)),P=1/(1+Math.exp(-w-gate));
    f-=(P-.5)*d*h*.5*W[k];
   }
  }
  return f;
 }
 let maxErr=0,cases=0;
 for(const collBudget of ['fixed','unit','charge'])for(const layout of ['parallel','series','alternate','paired','flip'])for(const N of [1,3,8,24]){
  const p=testStack({...defaults,collBudget,collRange:1,V:5,bend:36},layout,N,2,1.25);
  const r=solve(p);if(!r.fit)continue;
  const f=direct(p,r),z=commonOrder(p,r,'fine'),s=scanOne(p,layout,N,2,1.25,prepare(p),'fine');
  assert(Math.abs(f-z.score)<5e-13);
  assert(Math.abs(z.uniform-1e6*p.density*K*p.T*p.w*p.L*1e-6*sinc(p.bend*rad/2)*f)<1e-9);
  assert(Math.abs(z.score-s.score)<1e-14);
  maxErr=Math.max(maxErr,Math.abs(f-z.score));cases++;
 }
 console.log({maxErr,cases});
 const q={...defaults,bend:0,collRange:1,collBudget:'fixed'};
 for(const layout of ['parallel','series','alternate','paired','flip']){
  const out=[23,24,25].map(n=>scanOne(q,layout,n,4,4.5,prepare(q),'fine'));
  console.log(layout,out.map(v=>[v.n,v.score,v.uniform]));
 }
 for(const d of [{feed:'fresh'},{geo:'both'},{geo:'sky'}]){const x={...q,...d};assert.equal(commonOrder(x,solve(x)).uniform,null)}
 for(const d of [{V:0},{er:1},{density:0}]){const x={...q,bend:60,...d};assert.equal(Math.abs(commonOrder(x,solve(x)).uniform),0)}
 console.log('cross pass');
}
