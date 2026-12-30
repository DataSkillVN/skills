const fs=require('node:fs'),{valid}=require('./blog');
const [,,file,mode]=process.argv;
const entry=JSON.parse(fs.readFileSync(file,'utf8'));
const path=__dirname+'/feed.json',feed=JSON.parse(fs.readFileSync(path,'utf8'));
const today=new Date(Date.now()+25200000).toISOString().slice(0,10);
if(!valid(entry)||entry.date!==today||!Array.isArray(feed)||feed.some(p=>!valid(p)||p.slug===entry.slug||p.date===today))throw Error('Invalid entry, date or duplicate');
const s=JSON.stringify([entry,...feed].slice(0,30),null,2);
if(s.length>315000)throw Error('Shorten feed');
if(mode==='--publish'){fs.writeFileSync(path+'.tmp',s);fs.renameSync(path+'.tmp',path)}
console.log(mode==='--publish'?'Updated feed':'Valid draft')
