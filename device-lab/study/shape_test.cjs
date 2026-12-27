'use strict';
// Run with Node from any directory. Tests use the same functions as the browser.
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const local=fs.existsSync(path.join(__dirname,'shape.js'));
const read=x=>fs.readFileSync(path.join(__dirname,x),'utf8');
const src=read(local?'../current23.js':'../index.html');
const core=src.slice(src.indexOf('const REV='),src.indexOf('function pinPanel()'));
const js=local?read('shape.js'):src.slice(src.indexOf('function paddleSolve('),src.indexOf('\n}',src.indexOf('function paddleSolve('))+2);
const {defaults,solve,paddleSolve,commonOrder,EPS}=Function(core+'\n'+(core.includes('function paddleSolve(')?'':js)+'\nreturn {defaults,solve,paddleSolve,commonOrder,EPS}')();
const near=(x,y,rtol=1e-10,atol=1e-14)=>assert(Math.abs(x-y)<=Math.abs(y)*rtol+atol,x+' vs '+y);
const p={...defaults,shape:'blade',N:1,gaps:[6.35],links:[],w:76.2,L:101.6,t:.635,V:25,er:3.5,bend:60,
 blades:9,pitch:6.35,fin:1.27,rise:6.35,returnW:50.8,returnL:101.6,tip:12,angle:30,
 feed:'shared',pattern:'aligned',mask:'+++',collRange:1,collBudget:'fixed'};
const a=paddleSolve(p);
assert(a.valid&&a.fit);
near(a.width,76.2);near(a.height,13.97);near(a.depth,a.height);
near(a.tipW,8*1.27);near(a.baseA,.00516128);near(a.peak,25/6.35);
near(a.C,EPS*p.er*.00516128*(.2/.00635+.8/.0127),1e-12,1e-22);
near(a.shared,a.additive);near(a.F,24.231945523550216);
near(a.score,0);
assert(!paddleSolve({...p,pitch:25}).valid);
assert(!paddleSolve({...p,gaps:[.01]}).fit);
assert(!paddleSolve({...p,returnL:300}).fitsBox);
const flat=paddleSolve({...p,shape:'flat'});
near(paddleSolve({...p,shape:'curve',bend:0}).F,flat.F);
near(paddleSolve({...p,rise:0,returnW:p.w}).F,flat.F);
for(const shape of ['flat','curve']){
 for(const N of [1,2,3,5]){
  for(const feed of ['fresh','shared'])for(const pairOrder of ['repeat','flip']){
   const q={...p,N,shape,feed,pairOrder,wiring:'paired',gaps:Array.from({length:N},(_,i)=>4+i*.6),links:Array.from({length:N-1},(_,i)=>5-i*.3),bend:shape==='flat'?0:53};
   const r=paddleSolve(q),other=solve(q),z=commonOrder(q,other,'fine');
   assert(r.fit&&other.fit&&z);
   near(r.F,other.F);near(r.peak,other.peak);near(r.width,other.width);near(r.height,other.height);
   near(r.C,other.C,1e-12,1e-23);near(r.score,z.score,1e-8,1e-19);
   near(r.F,r.intervals.reduce((v,t)=>v+t.force,0));near(r.F,r.bank.reduce((v,t)=>v+t.force,0));
   near(r.F,paddleSolve(q,true).F);near(r.F,paddleSolve(q,'quick').F);
  }
 }
}
const C={...p,shape:'cone'},cc=paddleSolve(C);
near(cc.width,2*(p.tip+cc.depth/Math.cos(Math.PI/6)+p.L*Math.tan(Math.PI/6)));
near(cc.height,cc.width);near(cc.length,p.L);
const rmin=p.tip+p.t/Math.cos(Math.PI/6),dz=p.gaps[0]*.5,dr=Math.tan(Math.PI/6);
near(cc.baseA,Math.PI*((rmin+dr*p.L)**2-(rmin+dr*dz)**2)*1e-6);
near(cc.shared,cc.additive);
const cylinder=paddleSolve({...C,angle:0});
near(cylinder.F,0);
near(cylinder.C,2*Math.PI*EPS*C.er*C.L*.001/Math.log1p(6.35/(p.tip+p.t)),1e-10,1e-22);
assert(!paddleSolve({...C,L:1}).valid);
for(const shape of ['blade','cone','curve','flat']){
 const q={...p,shape,N:3,gaps:[4,5,8],links:[4,7]},r=paddleSolve(q);
 assert(r.fit&&r.additive>r.shared&&r.shared>0);assert(r.shared<=r.capF);
 assert(r.score!==0);near(r.F,-paddleSolve({...q,pattern:'opposed'}).F);
 near(r.F,paddleSolve({...q,startFace:'neg'}).F);
 near(r.score,paddleSolve({...q,startFace:'neg'}).score);
 near(paddleSolve({...q,V:0}).F,0);near(paddleSolve({...q,V:0}).score,0);
 near(paddleSolve({...q,er:1}).score,0);near(paddleSolve({...q,density:0}).F,0);
 assert(paddleSolve({...q,pairOrder:'flip'}).intervals[1].U===0);
 assert(r.intervals[1].U===25);
}
const s={...p,shape:'flat',N:3,gaps:[4,5,8],links:[4,7]};
near(paddleSolve(s).score,-paddleSolve({...s,gaps:[8,5,4],links:[7,4]}).score);
near(paddleSolve({...s,gaps:[4,5,4],links:[4,4]}).score,0);
const many={...s,N:48,V:5,gaps:Array(48).fill(1),links:Array(47).fill(2)};
assert(paddleSolve(many).fit);
console.log('Passed T-blade clipping, flat and arc cross-checks, conical projection, layer order, independent supply, shared depletion, field limits and 48-layer tests.');
