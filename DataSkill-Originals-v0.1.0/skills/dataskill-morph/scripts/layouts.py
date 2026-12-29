"""Each frame stores the center, font size (pt) and rotation (degrees) of five editable glyphs."""
import json
from pathlib import Path
def row(xs, ys=350, sizes=126, angles=0):
    def val(a,i): return a[i] if isinstance(a,list) else a
    return [[val(a,i) for a in [xs,ys,sizes,angles]] for i in range(5)]
X=[186,414,642,870,1098]
FRAMES=[
 ('DataSkill Morph','Chuyển động của năm chữ cái','#FAF3E5',row([195,424,640,851,1060],356,155)),
 ('01   Phóng to','Chữ O chiếm tâm điểm','#FCDEBF',row([142,465,809,974,1138],350,[102,300,106,106,106])),
 ('02   Đổi chỗ','Hai chữ đầu và cuối đổi vị trí','#EBEFFA',row([1120,400,640,880,160],350,144)),
 ('03   Bậc thang','Mỗi chữ bước lên một bậc','#E0F3E8',row(X,[515,432,349,266,183],123)),
 ('04   Làn sóng','Các chữ lần lượt lên cao và xuống thấp','#FDDED0',row(X,[380,215,380,510,333],125,[-20,0,25,0,-20])),
 ('05   Xoay','Mỗi chữ xoay theo một góc riêng','#EBE6F9',row(X,350,122,[90,-90,90,-90,90])),
 ('06   Cánh quạt','Năm chữ xòe thành hình vòng cung','#FFEDCB',row([218,389,640,891,1062],[469,262,186,262,469],117,[-60,-31,0,31,60])),
 ('07   Thu nhỏ','Cả cụm chữ thu về giữa màn hình','#DFF0F5',row([475,565,645,720,795],350,56)),
 ('08   Tách đôi','Hai nhóm chữ trượt về hai phía','#FFE1CC',row([159,340,789,956,1123],[212,212,475,475,475],115)),
 ('09   Phối cảnh','Các chữ lớn dần từ trái sang phải','#E4EFE2',row([125,257,450,710,1050],[448,425,392,363,321],[49,78,114,156,215])),
 ('10   Hội tụ','Năm chữ trở về vị trí ban đầu','#FAF3E5',row([195,424,640,851,1060],356,155))
]
if __name__=='__main__': print(json.dumps(FRAMES,ensure_ascii=False))
