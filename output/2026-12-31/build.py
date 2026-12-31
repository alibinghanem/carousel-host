import sys
OUT=sys.argv[1]
AR='U+0600-06FF,U+0750-077F,U+08A0-08FF,U+FB50-FDFF,U+FE70-FEFF,U+200C-200F'
LA='U+0000-00FF,U+2000-206F,U+2190-21FF'
faces=''.join(f"@font-face{{font-family:'Zn';font-weight:{w};src:url(assets/zain-{s}-{w}-normal.woff2) format('woff2');unicode-range:{r}}}"
  for w in (700,900) for s,r in (('arabic',AR),('latin',LA)))
CSS=faces+'''
*{margin:0;padding:0;box-sizing:border-box}
body{background:#000;font-family:'Zn',sans-serif}
.slide{width:1080px;height:1920px;position:relative;overflow:hidden;direction:rtl;background:#F6F8EF;color:#10130A}
.slide.li{background:#C8F53C}
.tag{position:absolute;top:246px;right:80px;z-index:5;display:flex;gap:14px;align-items:center;padding:6px 28px 8px;border-radius:50px;background:#10130A;color:#fff;font:900 36px/1.4 'Zn'}
.tag img{width:42px;height:42px}
.pg{position:absolute;top:256px;left:80px;z-index:5;direction:ltr;font:900 36px 'Zn';color:#5C6448}
.li .pg{color:#10130A}
h1,h2{position:absolute;z-index:3;right:80px;left:60px;top:322px;font:900 122px/1.24 'Zn'}
h2 em{font-style:normal;background:linear-gradient(transparent 56%,#C8F53C 56%,#C8F53C 90%,transparent 90%)}
.z{position:absolute;z-index:3;left:80px;right:80px}
.stack{display:flex;flex-direction:column;gap:18px}
.ic{display:block;flex:none;width:100px;height:100px}
.card{display:flex;align-items:center;gap:28px;padding:14px 30px 18px;border-radius:34px;background:#fff;box-shadow:0 14px 30px rgba(30,40,0,.11)}
.card b{display:block;font:900 54px/1.35 'Zn'}
.card span{display:block;font:700 39px/1.4 'Zn';color:#545C40}
.card .n{flex:none;width:96px;height:96px;border-radius:50%;background:#10130A;color:#C8F53C;font:900 62px/96px 'Zn';text-align:center}
.phone{position:absolute;z-index:3;left:50%;width:600px;margin-left:-300px;top:662px;height:700px;border-radius:80px;background:#10130A;padding:20px;box-shadow:0 40px 70px rgba(30,45,0,.35)}
.scr{position:relative;height:100%;border-radius:62px;background:#fff;text-align:center;overflow:hidden}
.notch{width:190px;height:44px;border-radius:30px;background:#10130A;margin:18px auto 0}
.scr .wa{display:block;width:140px;height:140px;margin:30px auto 18px}
.scr b{display:block;font:900 58px/1.35 'Zn';padding:0 30px}
.scr .btn{margin:22px auto 0;width:400px;border-radius:50px;background:#1DAA61;color:#fff;padding:12px 0 16px;font:900 44px/1.3 'Zn'}
.scr small{display:block;margin-top:14px;font:700 29px 'Zn';color:#7A7F6C}
.photo{position:absolute;z-index:2;left:80px;right:80px;border-radius:40px;background-size:cover}
.pill{position:absolute;z-index:4;left:80px;right:80px;text-align:center}
.pill span{display:inline-block;padding:4px 40px 10px;border-radius:40px;background:#10130A;color:#fff;font:900 46px/1.5 'Zn'}
.pill span i{font-style:normal;color:#C8F53C}
.path{display:flex;flex-direction:column;align-items:center;gap:6px}
.path div{width:100%;border-radius:30px;background:#fff;box-shadow:0 14px 30px rgba(30,40,0,.11);padding:8px 0 14px;text-align:center;font:900 58px/1.35 'Zn'}
.path div.last{background:#10130A;color:#C8F53C}
.path i{font:900 40px/1 'Zn';font-style:normal;color:#5C6448}
.ver{display:flex;gap:18px}
.ver div{flex:1;border-radius:30px;background:#10130A;color:#fff;text-align:center;padding:10px 0 18px}
.ver b{display:block;font:900 66px/1.3 'Zn';color:#C8F53C}
.ver span{display:block;font:700 31px/1.3 'Zn';direction:rtl}
.lead{font:900 46px/1.4 'Zn';text-align:center}
.chk{display:flex;align-items:center;gap:24px;padding:6px 28px 12px;border-radius:30px;background:#fff;box-shadow:0 10px 22px rgba(30,40,0,.1);font:900 48px/1.4 'Zn'}
.chk img{width:62px;height:62px}
.fl{position:absolute;z-index:4;filter:drop-shadow(0 22px 24px rgba(30,45,0,.35))}
.swipe{position:absolute;z-index:5;top:1408px;left:80px;padding:2px 30px 6px;border-radius:40px;background:#fff;color:#10130A;font:900 36px/1.5 'Zn'}
.hbar{position:absolute;z-index:5;top:1408px;right:80px;display:flex;gap:26px;align-items:center;padding:10px 28px;border-radius:40px;background:#10130A;color:#fff;font:700 31px 'Zn';direction:ltr}
.rg{position:absolute;z-index:3;top:664px;left:50%;width:390px;height:390px;margin-left:-195px;border-radius:50%;background:#10130A}
.rg div{position:absolute;inset:14px;border-radius:50%;overflow:hidden;background:#F6F8EF}
.rg img{width:100%;height:100%;object-fit:cover;object-position:50% 20%}
.nm{position:absolute;z-index:3;top:1066px;left:0;right:0;text-align:center;font:900 86px/1.3 'Zn'}
.ds{position:absolute;z-index:3;top:1174px;left:0;right:0;text-align:center;font:700 42px/1.5 'Zn'}
.ask{position:absolute;z-index:3;top:1236px;left:0;right:0;text-align:center;font:900 52px/1.5 'Zn'}
.soc{position:absolute;z-index:3;top:1330px;left:0;right:0;display:flex;justify-content:center}
.soc>div{display:flex;gap:26px;align-items:center;padding:12px 32px;border-radius:40px;background:#10130A;color:#fff;font:700 33px 'Zn';direction:ltr}
'''
def slide(i,body,li=False,handles=True):
    h='' if handles else ' data-handles="off"'
    return f'<section class="slide{" li" if li else ""}"{h}><div class="tag"><img src="assets/whatsapp.svg" alt="">واتساب · تحديث مطلوب</div><div class="pg">{i+1}/7</div>{body}</section>'
def ic(n): return f'<img class="ic" src="assets/{n}.webp" alt="">'
def fl(n,t,l,s,r): return f'<img class="fl" src="assets/{n}.webp" alt="" style="top:{t}px;left:{l}px;width:{s}px;transform:rotate({r}deg)">'
def card(n,t,s): return f'<div class="card">{ic(n)}<div><b>{t}</b><span>{s}</span></div></div>'
def step(n,t,s): return f'<div class="card"><div class="n">{n}</div><div><b>{t}</b><span>{s}</span></div></div>'
def chk(t): return f'<div class="chk"><img src="assets/ok.webp" alt=""><span>{t}</span></div>'
S=[]
S.append(slide(0,'<h1 style="text-align:center;left:80px;font-size:130px">واتسابك ممكن<br>يوقف في يناير</h1>'
'<div class="phone" style="top:698px;height:680px"><div class="scr"><div class="notch"></div><img class="wa" src="assets/whatsapp.svg" alt=""><b>حدّث آيفونك<br>عشان تكمّل</b><div class="btn">تحديث</div><small>واجهة توضيحية</small></div></div>'
+fl('warn',690,90,210,-12)+fl('lock',1030,800,180,12)+'<div class="swipe">اسحب ←</div><div class="hbar">{{HANDLES}}</div>',li=True))
S.append(slide(1,'<h2 style="line-height:1.38">الخلل في آيفونك<br><em>مو في واتساب</em></h2>'
'<div class="photo" style="top:696px;height:370px;background-image:url(assets/phones.jpg);background-position:50% 62%"></div>'
'<div class="z stack" style="top:1096px">'+card('warn','تجسس من مواقع مخترقة','يستغل ثغرات في iOS القديم')+'</div>'))
S.append(slide(2,'<h2>حدّثه<br><em>من هنا</em></h2><div class="z path" style="top:668px">'
'<div>الإعدادات</div><i>↓</i><div>عام</div><i>↓</i><div>تحديث البرامج</div><i>↓</i><div class="last">ثبّت أحدث إصدار يطلع لك</div></div>'
'<div class="pill" style="top:1284px"><span>تحديث واتساب <i>وحده ما يكفي</i></span></div>'))
S.append(slide(3,'<h2>وش الحد<br><em>الأدنى؟</em></h2><div class="z lead" style="top:664px">حسب تغطيات تقنية، نزّل على الأقل:</div>'
'<div class="z ver" style="top:756px"><div><b>27.2.1</b><span>آيفون 11 وأحدث</span></div><div><b>26.7.3</b><span>لو باقي على 26</span></div><div><b>18.7.12</b><span>آيفون XS و XR</span></div></div>'
'<div class="z stack" style="top:996px">'+card('update','أو أي إصدار أحدث','تشوف رقمك من: الإعدادات ← عام ← حول')+'</div>'
'<div class="pill" style="top:1188px"><span>واتساب ما نشر <i>قائمة رسمية بالأرقام</i></span></div>'))
S.append(slide(4,'<h2>قبل<br><em>التحديث</em></h2><div class="z stack" style="top:664px">'
+step(1,'خذ نسخة احتياطية','لمحادثاتك من إعدادات واتساب')+step(2,'ما فيه مساحة؟','امسح تطبيقات أو صور ما تحتاجها')+step(3,'وصّل الشاحن والواي فاي','وخلّه يكمّل للآخر')
+'</div>'+fl('disk',1196,90,150,-10)+fl('pc',1196,840,150,8)+'<div class="pill" style="top:1216px;left:240px;right:240px"><span>أو حدّثه <i>من الكمبيوتر</i></span></div>'))
S.append(slide(5,'<h2>احفظها<br><em>وأرسلها لأهلك</em></h2><div class="z stack" style="top:660px;gap:14px">'
+chk('شيّك رقم iOS اليوم')+chk('حدّث لأحدث إصدار')+chk('خذ نسخة لمحادثاتك')+chk('تحديث واتساب ما يكفي')+chk('شيّك جوال الوالدين')+chk('لا تحدّث من أي رابط يوصلك')
+'</div><div class="pill" style="top:1280px"><span>الشرط يخص <i>الآيفون</i></span></div>'))
S.append(slide(6,'''<h2 style="text-align:center;left:80px">حدّثت<br>ولا باقي؟</h2>
<div class="rg"><div><img src="{{AVATAR}}" alt=""></div></div>
<div class="nm">علي التميمي</div><div class="ds">تابعني قبل ما يفوتك الجديد</div>
<div class="ask">قل لي في التعليقات 👇</div><div class="soc"><div>{{HANDLES}}</div></div>''',li=True,handles=False))
open(OUT,'w').write(f'<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(S)}</body></html>')
