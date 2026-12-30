const {plan,csv,plus,models}=require('./plan'),a=require('node:assert/strict');
const p={place:'Hà Nội',work:'SaaS',date:'2026-12-30',type:'two',count:2,parts:'60,40',total:'100',regulated:'checked',sales:'',web:'none',channel:'online'};
let n=0;
function check(x,re,ok=true){let s=JSON.stringify(plan({...p,...x}));a.equal(re.test(s),ok,String(re));n++}
for(const [type,m] of Object.entries(models))check({type},new RegExp(m[1]));
check({},/60,00%/);check({parts:'59,40'},/trừ vốn khai/);check({parts:'',total:''},/vốn dương/);
check({count:51},/Số người/);check({type:'cp'},/Số người/);
check({type:'mt',count:1},/06 · Thành viên/,false);
check({type:'mauh'},/hộ gia đình/);check({type:'mauh',family:true,proxy:'person'},/chọn chủ hộ.*Ủy quyền cá nhân/);
check({type:'mauh',sales:'1000000000'},/31\/7/);check({type:'mauh',sales:'1000000001'},/quý vượt/);
for(const type of ['mauh','hdp','one'])check({type},/90 ngày/,false);
check({type:'cp',foreign:true},/08 ·/);check({foreign:true},/tiếp cận thị trường/);
check({date:'2027-01-01'},/100.000 đ/,false);check({proxy:'org'},/hợp đồng ủy quyền/);
check({notice:'2026-12-30'},/28\/02\/2027/);check({issued:'2027-01-05'},/05\/04\/2027/);
check({web:'market'},/trung gian/);check({convert:true},/quy trình riêng/);check({place:''},/địa bàn/);
a.throws(()=>plus('2026-02-30',90));a.ok(csv([['=2']]).includes("'=2"));console.log(n+2,'checks passed');
