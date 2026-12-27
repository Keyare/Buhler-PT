'use strict';
const {defaults,prepare,TEST_SPACINGS,scanLayer,scanWinner,studyHeader,studyFields}=require('./model.cjs');
const fs=require('node:fs'),assert=require('node:assert/strict'),zlib=require('node:zlib');
const rows=['layout,kV,bend_deg,range_mm,budget,layers,trials,valid,nonzero,best_C,a_C_mm,b_C_mm,bath_at_C_uN,pressure_at_C_uN,peak_tag_C,best_pressure_uN,a_P_mm,b_P_mm,C_at_P,largest_abs_refinement'];
const dir=__dirname+'/raw';
fs.mkdirSync(dir,{recursive:true});
let total=0,valid=0;
function series(layout,V,bend,collRange=1,collBudget='fixed'){
 const q={...defaults,bend,V,collRange,collBudget};
 const prefix=[layout,V,bend,collRange,collBudget],ctx=prepare(q),all=[];
 for(let n=1;n<=48;n++){
  const sets=scanLayer(q,layout,n,TEST_SPACINGS,ctx,'fine');
  assert.equal(sets.length,n===1||['uniform','series'].includes(layout)?11:121);
  all.push(...sets);
  const ok=sets.filter(x=>x.state==='ok'),nonzero=ok.filter(x=>x.score!==0);
  if(V===5)assert(ok.length);
  for(const x of sets){
   assert(!['radius','numeric'].includes(x.state));
   if(x.state!=='ok')continue;
   assert([x.score,x.pressure,x.uniform,x.error].every(Number.isFinite));
   assert.equal(x.sites,['paired','flip'].includes(layout)?4*n-2:2*n);
   if(!bend&&(layout!=='alternate'||n%2===1||x.a===x.b))assert.equal(x.score,0);
  }
  const c=scanWinner(nonzero,'score'),f=scanWinner(ok,'pressure');
  total+=sets.length;valid+=ok.length;
  rows.push([...prefix,n,sets.length,ok.length,nonzero.length,c?.score??(ok.length?0:null),c?.a,c?.b,c?.uniform,c?.pressure,c?.peakTag,
   f?.pressure,f?.a,f?.b,f?.score,ok.length?Math.max(...ok.map(x=>x.error)):null].join(','));
 }
 const txt=[studyHeader,...all.map(x=>studyFields.map(k=>x[k]).join(','))].join('\n')+'\n';
 fs.writeFileSync(dir+'/'+prefix.join('_')+'.csv.gz',zlib.gzipSync(txt,{level:9}));
 const best=scanWinner(all,'score');
 console.log(prefix.join(' '),best?.score? [best.n,best.a,best.b,best.score].join(' '):'null');
}
for(const bend of [0,60]){
 for(const V of [5,25])for(const s of ['paired','alternate','flip','uniform','series'])series(s,V,bend);
 for(const s of ['paired','alternate']){
  for(const range of [.5,2])series(s,5,bend,range);
  for(const budget of ['unit','charge'])series(s,5,bend,1,budget);
 }
}
fs.writeFileSync(__dirname+'/summary.csv',rows.join('\n')+'\n');
console.log({total,valid,rejected:total-valid});
