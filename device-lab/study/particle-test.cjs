'use strict';
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const local=fs.existsSync(path.join(__dirname,'shape.js'));
const read=x=>fs.readFileSync(path.join(__dirname,x),'utf8');
const src=read(local?'base.js':'../index.html');
const core=src.slice(src.indexOf('const REV='),src.indexOf('function pinPanel()'));
const js=local?read('shape.js'):src.slice(src.indexOf('function paddleSolve('),src.indexOf('\n}',src.indexOf('function paddleSolve('))+2);
const {defaults,evt23,evt23Data,fam,paddleSolve}=Function(core+'\n'+(core.includes('function paddleSolve(')?'':js)+'\nreturn {defaults,evt23,evt23Data,fam,paddleSolve}')();
const near=(x,y,r=2e-10,a=1e-18)=>assert(Math.abs(x-y)<=Math.abs(y)*r+a,x+' versus '+y);
const p={...defaults,N:1,shape:'flat',w:50.8,L:101.6,gaps:[6.35],links:[],V:25,t:.635,bend:60,fin:1.27,rise:6.35,pitch:6.35,blades:9,returnW:50.8,returnL:101.6,angle:25,tip:12,speed:220000,delay:0,response:'auto',bias:[1]};
const ids=['1054689','1055689','1088491'].map((candidate,j)=>({id:fam.findIndex(o=>o.candidate===candidate),weight:j+1}));
const pure=ids.map(x=>[x]),mass=ids.reduce((s,x)=>s+x.weight,0);
const run=(patch={},mix=ids)=>paddleSolve({...p,...patch,mix});
for(const mix of pure){
 const id=fam[mix[0].id].candidate;
 for(const delay of [0,1,10]){
  const r=run({delay},mix),q=evt23(id,{V:25000,area:.00516128,gap:.00635,n:p.density,speed:p.speed,delay:delay*1e-9});
  assert(r.fit&&q.ok&&r.mode==='event');
  near(r.F,q.uN);
 }
 near(run({density:evt23Data[id].n0},mix).F,237);
 const t=run({shape:'blade',w:76.2},mix),a=run({},mix),b=run({gaps:[12.7]},mix);
 near(t.F,.2*a.F+.8*b.F);
 const z=run({N:2,gaps:[6.35,6.35],links:[6.35],bias:[1,1]},mix);
 const evt=evt23(id,{V:25000,area:1,gap:.00635,n:1,speed:p.speed});
 const pass=(1-evt.events/p.speed)*Math.exp(-evt23Data[id].gm*.000635/p.speed);
 near(z.shared,a.F*(1+pass+pass*pass));near(z.additive,3*a.F);
}
for(const shape of ['blade','flat','curve','cone'])for(const response of ['pressure','auto'])for(const feed of ['fresh','shared']){
 const q={shape,w:76.2,N:3,gaps:[4,5,8],links:[3,5],bias:[1,.5,.25],feed,response};
 const r=run(q),a=pure.map(mix=>run(q,mix));
 assert(r.fit&&a.every(v=>v.fit));
 near(r.F,r.bySpecies.reduce((s,x)=>s+x.force,0));
 near(r.F,a.reduce((s,x,i)=>s+x.F*ids[i].weight/mass,0));
 near(r.F,r.intervals.reduce((s,x)=>s+x.force,0));
 near(r.F,r.bank.reduce((s,x)=>s+x.force,0));
 near(r.F,-run({...q,pattern:'opposed'}).F);
 near(r.F,run({...q,startFace:'neg'}).F);
 near(r.F,paddleSolve({...p,...q,mix:ids},true).F);
 near(run({...q,V:0}).F,0);
 assert.deepEqual(r.intervals.map(x=>x.U),[25,18.75,12.5,9.375,6.25]);
 const f=run({...q,pairOrder:'flip'});
 assert.deepEqual(f.intervals.map(x=>x.U),[25,6.25,12.5,3.125,6.25]);
 near(f.Ue,.5*f.C*(p.V*1e3)**2);
 near(f.Ue,f.intervals.reduce((s,x)=>s+x.cap*x.U**2*5e5,0));
 for(const x of f.intervals){
  near(x.Q,x.cap*1000*(x.v1-x.v2));
  near(x.bound*x.face,-x.boundFar*x.far);
 }
}
assert(!run({response:'event'},[...ids,{id:10,weight:1}]).fit);
assert(run({},[{id:10,weight:1}]).mode==='pressure');
assert(!run({bias:[1.01]}).valid);
assert(!run({gaps:[.001]}).fit);
assert(run({N:48,gaps:Array(48).fill(1),links:Array(47).fill(1),bias:Array(48).fill(1),V:4}).fit);
const results=pure.map(m=>run({shape:'blade',w:76.2},m).F);
assert.equal(new Set(results).size,3);
console.log('Passed first-event, mixed population, signed charge and energy tests. T-blade pure forces (µN) for 1054689, 1055689 and 1088491 at n=1e20 /m³:',results);
