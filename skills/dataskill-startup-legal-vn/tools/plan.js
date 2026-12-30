'use strict';
const models={
 mauh:['Hộ kinh doanh','01 · Phụ lục II TT 68/2025','Chủ hộ'],
 one:['Doanh nghiệp tư nhân','01 · TT 121/2026','Chủ DNTN'],
 mt:['TNHH một thành viên','02 · TT 121/2026','Chủ sở hữu hoặc đại diện pháp luật của chủ tổ chức'],
 two:['TNHH từ hai thành viên','03 · TT 121/2026','Các thành viên hoặc đại diện hợp lệ của tổ chức'],
 cp:['Công ty cổ phần','04 · TT 121/2026','Cổ đông sáng lập hoặc đại diện hợp lệ của tổ chức'],
 hdp:['Công ty hợp danh','05 · TT 121/2026','Thành viên hợp danh']
};
function plus(day,n){
 const d=new Date(day+'T00:00:00Z');
 if(!Number.isFinite(+d)||d.toISOString().slice(0,10)!==day)throw Error('Ngày chưa hợp lệ');
 d.setUTCDate(d.getUTCDate()+n);return d.toISOString().slice(0,10).split('-').reverse().join('/');
}
function plan(p){
 const k=p.type,h=k==='mauh',company=!h&&k!=='one',m=models[k];
 if(!Object.hasOwn(models,k))throw Error('Chọn loại hình');
 const rows=[],risk=[];
 const add=(phase,item,owner,proof,ref)=>rows.push([phase,item,owner,proof,ref]);
 const n=Number(p.count);
 if(!Number.isSafeInteger(n)||n<1)risk.push('Cần số người hoặc tổ chức tham gia.');
 else if((['one','mt'].includes(k)&&n!==1)||(k==='two'&&(n<2||n>50))||(k==='cp'&&n<3)||(k==='hdp'&&n<2))risk.push('Số người không phù hợp với loại hình. Xem mục A.');
 if(h&&n>1&&!p.family)risk.push('Xác minh tất cả cùng là thành viên hộ gia đình trước khi dùng nhánh này.');
 if((h||k==='one')&&p.org)risk.push('Tổ chức không thể là chủ theo nhánh đã chọn.');
 if(k==='hdp')risk.push('Xác nhận ít nhất hai cá nhân là thành viên hợp danh, không đếm thành viên góp vốn thay thế.');
 if(p.foreign)risk.push(h?'Kiểm điều kiện công dân Việt Nam. Không dùng danh nghĩa người khác.':'Tách hồ sơ đầu tư và tiếp cận thị trường trước khi chốt thứ tự nộp.');
 if(p.convert)risk.push('Chuyển đổi cần quy trình riêng theo Điều 27. Không dùng danh sách thành lập mới để nộp.');
 if(!p.place.trim()||!p.work.trim())risk.push('Bổ sung địa bàn và hoạt động cụ thể để tra thủ tục.');
 if(p.regulated!=='checked')risk.push('Chưa xác minh xong điều kiện ngành. Không kết luận được phép bán.');
 if(!p.date||p.date<'2026-08-21'||p.date>'2026-12-30')risk.push('Ngày nộp ngoài mốc tài liệu. Tra lại mẫu, phí, thuế và hiệu lực trước khi dùng.');
 if(p.notice&&p.issued)risk.push('Đang có cả thông báo và giấy cấp. Xác nhận hai mốc thuộc đúng hồ sơ.');
 add('Trước nộp','Kiểm tư cách và hạn chế kiêm nhiệm','Sáng lập','Kết quả kiểm từng người',h?'NĐ 168 Đ.82–84':'Luật DN Đ.17');
 add('Trước nộp','Tra tên, địa chỉ, công năng và mã ngành','Sáng lập','Hai tên dự phòng, chứng cứ địa điểm, mã và mô tả',h?'Đ.86–89 · QĐ 36':'Đ.7 NĐ 168 · QĐ 36');
 if(company){
  const a=p.parts.split(/[,;\s]+/).filter(Boolean);
  if(!/^\d+$/.test(p.total)||BigInt(p.total)<1n||a.length!==n||a.some(x=>!/^\d+$/.test(x)||BigInt(x)<1n))risk.push('Nhập vốn dương và một khoản VND nguyên cho mỗi bên, không dùng dấu tách hàng nghìn.');
  else{
   const sum=a.reduce((s,x)=>s+BigInt(x),0n);
   if(sum!==BigInt(p.total))risk.push('Tổng góp trừ vốn khai = '+(sum-BigInt(p.total)).toLocaleString('vi-VN')+' đồng. Sửa trước khi ký.');
   else a.forEach((x,i)=>add('Đối chiếu vốn','Bên '+(i+1)+' · '+BigInt(x).toLocaleString('vi-VN')+' đ','Sáng lập',(BigInt(x)*10000n/sum/100n).toString()+','+String(BigInt(x)*10000n/sum%100n).padStart(2,'0')+'% vốn'+(BigInt(x)*4n>=sum?' · đạt ngưỡng số học 25%':' · rà nhóm và quyền khác'),'Tỷ lệ cắt 2 số, không kết luận CSHHL'));
  }
 }
 add('Hồ sơ','Giấy đề nghị '+m[1],company?'Đại diện pháp luật':m[2],'Mẫu đúng phiên bản, đủ trường và ký theo kênh',h?'Đ.99':'Đ.24 NĐ 168');
 if(h&&n>1)add('Hồ sơ','Gia đình ủy quyền chọn chủ hộ','Thành viên gia đình','Bản sao văn bản đã công chứng hoặc chứng thực','Đ.82, 99');
 if(company){
  add('Hồ sơ','Điều lệ',m[2],'Bản thống nhất với bảng vốn và chữ ký','Luật DN Đ.24');
  const lists={two:'06 · Thành viên TNHH',cp:'07 · Cổ đông sáng lập',hdp:'09 · Thành viên hợp danh'};
  if(lists[k])add('Hồ sơ',lists[k],'Theo ô ký của mẫu','Danh sách và phần vốn','TT 68 · PL I');
  if(k==='cp'&&p.foreign)add('Nếu có cổ đông nước ngoài','08 · Cổ đông nước ngoài','Theo mẫu','Xác định đúng đối tượng','TT 68 · PL I');
  add('Hồ sơ','10 · Chủ sở hữu hưởng lợi theo diện','Đại diện pháp luật','Truy từng tầng, nhóm gia đình/hợp đồng, chi phối, quản lý cao nhất','Đ.17–19 đã sửa · TT 121');
  if(k==='cp')add('Trước ký','So cổ phần và quyền biểu quyết','Sáng lập','Số lượng × mệnh giá, tỷ lệ sáng lập, loại cổ phần','Luật DN Đ.111–120');
  if(p.org)add('Hồ sơ','Giấy tờ tổ chức và cử đại diện','Tổ chức','Bản sao pháp lý, văn bản cử, phạm vi','Đ.24 NĐ 168');
 }
 if(p.foreign&&!h)add('Xác minh','Đầu tư, tài liệu nước ngoài','Chuyên gia','Kết luận trình tự, dịch, hợp pháp hóa, ngoại lệ','Luật Đầu tư · Đ.24');
 add('Hồ sơ','Đối chiếu định danh và ngoại lệ bản sao','Người nộp','Xác minh trên cổng, không gửi số thật vào chat',h?'Đ.92':'Đ.11, 24');
 if(p.proxy==='person')add('Hồ sơ','Ủy quyền cá nhân nộp thay','Người có thẩm quyền','Văn bản không bắt buộc công chứng/chứng thực, kiểm xác thực',h?'Đ.93':'Đ.12');
 if(p.proxy==='org')add('Hồ sơ','Tổ chức nộp thay','Người ủy quyền',h?'Bản sao hợp đồng dịch vụ và giấy giới thiệu':'Bản sao hợp đồng ủy quyền và giấy giới thiệu hoặc phân công',h?'Đ.93':'Đ.12');
 add('Nộp',h?'Cơ quan ĐKKD cấp xã':'Cơ quan ĐKKD cấp tỉnh, kiểm khu công nghệ cao','Người nộp',p.channel==='online'?'Tài khoản định danh, tệp ký, xác thực, giấy hẹn':'Bản ký, phiếu nhận hoặc phiếu gửi, giấy hẹn',h?'Đ.94–95, 113':'Đ.31, 39');
 add('Lúc nộp',h?'Tra lệ phí địa phương':'Đề nghị công bố và kiểm phí riêng','Người nộp',h?'Nghị quyết và biên lai':p.date>='2026-08-21'&&p.date<='2026-12-30'?(p.channel==='online'?'0':'25.000')+' + 100.000 đ tham khảo, kiểm diện miễn':'Tra lại mức tại ngày nộp','Mục D');
 add('Sau tiếp nhận','Theo giấy hẹn, thường 03 ngày làm việc','Người nộp','Giấy chứng nhận hoặc thông báo sửa',h?'Đ.99':'Luật DN Đ.26');
 if(p.notice)add('Sửa hồ sơ','Mốc +60 ngày · '+plus(p.notice,60),'Người nộp','Kiểm ngày nghỉ và thông báo, ký lại, lưu mã mới',h?'Đ.95, 113':'Đ.32 NĐ 168');
 if(company&&k!=='hdp')add('Sau cấp','Góp vốn · '+(p.issued?'mốc +90 ngày '+plus(p.issued,90):'tính từ ngày cấp'),'Bên góp','Kiểm ngoại lệ, hạn ngắn hơn, chứng từ và xử lý thiếu vốn','Luật DN Đ.'+({mt:75,two:47,cp:113})[k]);
 if(k==='hdp')add('Sau cấp','Góp theo cam kết','Thành viên','Chứng từ góp và sổ','Luật DN Đ.178');
 add('Sau cấp','Đối chiếu giấy, biển tên, thuế và lưu sổ','Chủ cơ sở',h?'Thông báo cơ quan thuế':'Kết quả công bố, hồ sơ nội bộ, phân quyền ký','Mục E');
 add('Trước bán','Điều kiện ngành, địa điểm, hợp đồng, dữ liệu','Vận hành','Chứng cứ đáp ứng từng điều kiện','Luật Đầu tư · PL IV');
 if(p.web!=='none')add('Trước vận hành',({own:'Xét thông báo nền tảng có đặt hàng',market:'Kiểm pháp nhân và đăng ký nền tảng trung gian',seller:'Đối soát thuế, điều khoản sàn và tư cách người bán'})[p.web],'Vận hành','Kết quả thủ tục hoặc căn cứ không thuộc diện','Luật TMĐT · Đ.14 và quy định người bán');
 if(p.ip)add('Trước ký','Xác minh quyền với mã và tài sản','Bên góp','Hợp đồng, định giá, chứng từ chuyển giao','Luật DN Đ.34–36');
 add('Trước bán','Lịch thuế, sổ sách và hóa đơn','Kế toán',h?'Theo doanh thu thực tế, tra ngưỡng và kỳ':'Kỳ GTGT, TNDN, TNCN và đăng ký hóa đơn','Mục E');
 if(h&&p.sales!==''){
  if(!/^\d+$/.test(p.sales))risk.push('Doanh thu phải là số nguyên không âm.');
  else add('Rà thuế 2026',BigInt(p.sales)>1000000000n?'Kiểm quý vượt và mốc hóa đơn 30 ngày':'Kiểm thông báo 31/7 nếu mở nửa đầu năm và 31/1 năm sau','Kế toán','Đối chiếu năm, ngày bắt đầu và doanh thu mọi kênh','NĐ 68 + 141/2026');
 }
 add('Khi thuộc diện','BHXH chủ hộ hoặc quản lý'+(p.staff?' và người lao động, hợp đồng, an toàn':''),'Nhân sự','Danh sách đối tượng và ngày phát sinh','Mục E');
 return {risk,rows};
}
function csv(rows){return '\ufeff'+rows.map(row=>row.map(x=>'"'+String(x).replace(/^(?=\s*[=+@-])/,"'").replaceAll('"','""')+'"').join(',')).join('\r\n')}
if(typeof module!=='undefined')module.exports={models,plan,plus,csv};
