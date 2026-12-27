// Run with node. Check the exact transport functions embedded in the published app.
'use strict'
const fs=require('node:fs'), path=require('node:path'), assert=require('node:assert/strict')
const local=path.join(__dirname,'event23.js')
const source=fs.readFileSync(fs.existsSync(local)?local:path.join(__dirname,'..','index.html'),'utf8')
const start=source.indexOf('const evt23Data=')
const end=source.indexOf('\n}',source.indexOf('function evt23(id,',start))
assert(start>=0&&end>start)
const {evt23,evt23Data}=Function(source.slice(start,end+2)+'\nreturn {evt23,evt23Data}')()
const near=(got,expected)=>assert(Math.abs(got-expected)<=1e-9*Math.abs(expected),got+' versus '+expected)
for(const [id,gross,delayed,inZone,thermal,kinetic] of [
  [1054689,25158218728837.63,51.67308600013908,18959666711707.355,395.83427047331196,.41102887491404766],
  [1055689,8609747706692.071,34.521031426487234,5142841085399.367,6984.5258901334,6.974807546802047],
  [1088491,1550742193409.5593,34.67763900666377,929167056524.8676,6413.901239314452,6.233291865067908]
]){
  const n=evt23Data[id].n0, run=p=>evt23(id,{V:25000,gap:.00635,area:.00516128,n,...p})
  const a=run(), b=run({delay:.003175/220000}), c=run({T:77})
  assert(a.ok&&b.ok&&c.ok)
  near(a.uN,237)
  near(a.W,gross)
  near(b.uN,delayed)
  near(b.inW,inZone)
  near(b.W,a.W)
  near(c.uN,thermal)
  near(c.kinW,kinetic)
  near(run({n:n/2}).F,a.F/2)
  near(run({area:.01032256}).F,a.F*2)
  near(run({V:-25000}).F,a.F)
  near(run({branch:0}).F,a.F)
  near(run({branch:0}).W,0)
  near(run({V:0}).F,0)
  near(run({speed:1}).F,0)
  for(const p of [{n:-1},{T:-1},{speed:0},{gap:1e-8},{area:0},{delay:NaN},{V:Infinity}])assert(!run(p).ok)
}
console.log('Three candidates passed instantaneous, delayed, thermal, power, scaling and domain checks.')
