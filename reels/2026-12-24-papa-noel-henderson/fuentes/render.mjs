import {createRequire} from 'module';import http from 'http';import fs from 'fs';import path from 'path';
const {chromium}=createRequire(import.meta.url)('playwright');
const root=path.dirname(new URL(import.meta.url).pathname),[,,mode,...a]=process.argv;
const srv=http.createServer((q,r)=>{const f=path.join(root,decodeURIComponent(q.url.split('?')[0]));if(!fs.existsSync(f)){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':f.endsWith('.html')?'text/html':f.endsWith('.js')?'text/javascript':'application/octet-stream'});fs.createReadStream(f).pipe(r)}).listen(0);
const port=srv.address().port;const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const p=await b.newPage({viewport:{width:600,height:1000}});p.on('console',m=>{const s=m.text();if(!/GPU stall|swiftshader/i.test(s))console.log('>',s.slice(0,900))});p.on('pageerror',e=>console.log('ERR',e.message,e.stack?.slice(0,400)));
const sc=process.env.SC||1;await p.goto(`http://localhost:${port}/index.html?export&sc=${sc}${process.env.MB?'&mb='+process.env.MB:''}${process.env.NT?'&notext':''}`);await p.evaluate(()=>window.ready);
const save=async(t,f,q)=>{const t0=Date.now();const d=await p.evaluate(([t,q])=>{renderAt(t);return grab(q)},[t,q]);fs.writeFileSync(f,Buffer.from(d.split(',')[1],'base64'));return Date.now()-t0};
if(mode==='shots'){for(const t of a)console.log(t,await save(+t,`out/s_${t}.jpg`,.92),'ms')}
else{const[i0,i1,step,dir]=[+a[0],+a[1],+a[2],a[3]];fs.mkdirSync(dir,{recursive:true});for(let i=i0;i<i1;i+=step){const f=`${dir}/${String(i).padStart(4,'0')}.jpg`;if(fs.existsSync(f))continue;await save(i/30,f+'.tmp',.96);fs.renameSync(f+'.tmp',f)}}
await b.close();srv.close();
