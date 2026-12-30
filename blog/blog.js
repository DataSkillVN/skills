'use strict';
const url='https://raw.githubusercontent.com/DataSkillVN/skills/main/blog/feed.json';
const text=(s,min,max)=>typeof s==='string'&&s.trim().length>=min&&s.length<=max&&!/[<>\x00-\x08]/.test(s);
function valid(p){
 return !!p&&/^[a-z0-9-]{4,70}$/.test(p.slug)&&/^20\d\d-\d\d-\d\d$/.test(p.date)&&Number.isFinite(Date.parse(p.date))&&new Date(p.date).toISOString().startsWith(p.date)&&['slides','ui','startup','tools'].includes(p.topic)&&['vi','en'].every(l=>text(p[l]?.title,8,120)&&text(p[l]?.body,250,8000))&&p.vi.body!==p.en.body&&Array.isArray(p.sources)&&p.sources.length>=1&&p.sources.length<=5&&p.sources.every(x=>{try{const u=new URL(x);return text(x,10,400)&&u.protocol==='https:'&&!u.username&&!u.password}catch{return false}})
}
let extra=[],next=0,loading;
async function update(){
 next=Date.now()+900000;
 const r=await fetch(url,{signal:AbortSignal.timeout(5000),redirect:'error'});
 if(!r.ok)throw Error('feed unavailable');
 let s='',d=new TextDecoder();
 for await(const chunk of r.body){s+=d.decode(chunk,{stream:true});if(s.length>320000)throw Error('size')}
 const posts=JSON.parse(s+d.decode());
 if(!Array.isArray(posts)||posts.length>30||!posts.every(valid))throw Error('schema');
 extra=posts;
}
module.exports={valid,route:async(req,res)=>{
 if(process.env.DATASKILL_OFFLINE!=='1'&&Date.now()>next)loading=update().catch(()=>{next=Date.now()+300000}).finally(()=>{loading=null});
 if(loading)await loading;
 const posts=[...new Map([...extra,...require('./posts.json')].map(p=>[p.slug,p])).values()].sort((a,b)=>b.date.localeCompare(a.date));
 res.json(posts.filter(p=>p.date<=new Date(Date.now()+25200000).toISOString().slice(0,10)));
}};
