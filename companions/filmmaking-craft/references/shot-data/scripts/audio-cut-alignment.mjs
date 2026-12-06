import {execFileSync} from 'node:child_process';
import fs from 'node:fs';
const [,,video,shotsPath,label]=process.argv;
const tmp='/tmp/_env2.raw';
execFileSync('ffmpeg',['-y','-hide_banner','-loglevel','error','-i',video,'-ac','1','-ar','8000','-f','s16le',tmp]);
const buf=fs.readFileSync(tmp);const n=buf.length/2;const sr=8000;const hop=Math.round(sr*0.02);const env=[];
for(let i=0;i+hop<=n;i+=hop){let s=0;for(let k=0;k<hop;k++){const v=buf.readInt16LE((i+k)*2)/32768;s+=v*v;}env.push(Math.sqrt(s/hop));}
const logE=env.map(v=>Math.log(v+1e-6));
const on=[];for(let i=1;i<logE.length;i++)on.push(Math.max(0,logE[i]-logE[i-1]));
const mean=on.reduce((a,b)=>a+b,0)/on.length,sd=Math.sqrt(on.reduce((a,b)=>a+(b-mean)**2,0)/on.length);
function peaksAt(k){const thr=mean+k*sd;const p=[];for(let i=1;i<on.length-1;i++){if(on[i]>thr&&on[i]>=on[i-1]&&on[i]>=on[i+1]){const t=(i+1)*0.02;if(!p.length||t-p[p.length-1]>0.1)p.push(+t.toFixed(2));}}return p;}
const j=JSON.parse(fs.readFileSync(shotsPath,'utf8'));
const cuts=j.shots.slice(1).map(s=>+s.start.toFixed(2));
console.log(`\n### ${label}`);
for(const k of [1.2,1.6,2.2]){const p=peaksAt(k);const d=cuts.map(c=>Math.min(...p.map(x=>Math.abs(x-c))));
 console.log(` thr ${k}sd: ${p.length} onsets, cuts within 100ms: ${d.filter(x=>x<=0.1).length}/${cuts.length}`);}
// discontinuity test: |logE jump| at cut frames vs. at all frames
function jumpAt(t){const i=Math.round(t/0.02);if(i<2||i>=logE.length-1)return null;return Math.abs(logE[i]-logE[i-1]);}
const allJ=[];for(let i=1;i<logE.length;i++)allJ.push(Math.abs(logE[i]-logE[i-1]));
const sorted=allJ.slice().sort((a,b)=>a-b);
const pct=v=>{let c=0;for(const x of sorted)if(x<v)c++;return Math.round(100*c/sorted.length);};
const cj=cuts.map(c=>{const v=jumpAt(c);return v==null?'-':`${v.toFixed(2)}(p${pct(v)})`;});
console.log(' |audio level jump| exactly at each cut, and its percentile vs the whole track:');
console.log('  '+cuts.map((c,i)=>`${c}s=${cj[i]}`).join('  '));
const medAll=sorted[Math.floor(sorted.length/2)];
console.log(` median jump across track ${medAll.toFixed(2)}; mean percentile at cuts ${Math.round(cuts.map(c=>pct(jumpAt(c)||0)).reduce((a,b)=>a+b,0)/cuts.length)}`);
