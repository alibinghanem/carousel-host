import sys
OUT=sys.argv[1]
AR='U+0600-06FF,U+0750-077F,U+08A0-08FF,U+FB50-FDFF,U+FE70-FEFF,U+200C-200F'
LA='U+0000-00FF,U+2000-206F,U+2190-21FF'
faces=''.join(f"@font-face{{font-family:'Ns';font-weight:{w};src:url(assets/noto-sans-arabic-{s}-{w}-normal.woff2) format('woff2');unicode-range:{r}}}"
  for w in (700,900) for s,r in (('arabic',AR),('latin',LA)))
CSS=faces+'''
*{margin:0;padding:0;box-sizing:border-box}
body{background:#000;font-family:'Ns',sans-serif}
.slide{width:1080px;height:1920px;position:relative;overflow:hidden;direction:rtl;background:#EFFAFB;color:#052A36}
.slide.aq{background:#17C6D3}
.tag{position:absolute;top:246px;right:80px;z-index:5;display:flex;gap:14px;align-items:center;padding:4px 28px 8px;border-radius:50px;background:#052A36;color:#fff;font:900 34px/1.6 'Ns'}
.tag img{width:44px;height:44px}
.pg{position:absolute;top:254px;left:80px;z-index:5;direction:ltr;font:900 36px 'Ns';color:#4A6B74}
.aq .pg{color:#052A36}
h1,h2{position:absolute;z-index:3;right:80px;left:80px;top:334px;font:900 100px/1.42 'Ns'}
h2 em{font-style:normal;background:linear-gradient(transparent 58%,#8BE6EC 58%,#8BE6EC 90%,transparent 90%)}
.z{position:absolute;z-index:3;left:80px;right:80px}
.stack{display:flex;flex-direction:column;gap:16px}
.ic{display:block;flex:none;width:94px;height:94px}
.card{display:flex;align-items:center;gap:26px;padding:10px 30px 16px;border-radius:32px;background:#fff;box-shadow:0 14px 30px rgba(4,60,75,.11)}
.card b{display:block;font:900 45px/1.55 'Ns'}
.card span{display:block;font:700 33px/1.55 'Ns';color:#456570}
.card .n{flex:none;width:90px;height:90px;border-radius:50%;background:#052A36;color:#5FE3EC;font:900 50px/86px 'Ns';text-align:center}
.photo{position:absolute;z-index:2;left:80px;right:80px;border-radius:40px;background-size:cover}
.pill{position:absolute;z-index:4;left:60px;right:60px;text-align:center}
.pill span{display:inline-block;padding:4px 40px 10px;border-radius:40px;background:#052A36;color:#fff;font:900 40px/1.65 'Ns'}
.pill i{font-style:normal;color:#5FE3EC}
.drop{position:absolute;z-index:2;left:50%;top:770px;width:500px;height:500px;margin-left:-250px;border-radius:0 50% 50% 50%;transform:rotate(45deg);overflow:hidden;border:14px solid #fff;box-shadow:0 30px 70px rgba(2,50,65,.35);background:#052A36}
.drop div{position:absolute;inset:-125px;transform:rotate(-45deg);background:url(assets/tap.jpg) 58% 52%/cover}
.row{display:flex;justify-content:space-between;align-items:center;padding:0 36px 6px;height:86px;border-radius:28px;background:#fff;box-shadow:0 10px 22px rgba(4,60,75,.1);font:900 44px 'Ns'}
.row b{font:900 52px 'Ns';color:#fff;background:#052A36;border-radius:22px;width:230px;text-align:center;line-height:1.35;padding-bottom:4px}
.row.hot b{background:#E4572E}
.note{position:absolute;z-index:3;left:60px;right:60px;text-align:center;font:700 31px/1.6 'Ns';color:#456570}
.fee{display:flex;gap:22px}
.fee div{flex:1;border-radius:40px;background:#052A36;color:#fff;text-align:center;padding:18px 0 26px}
.fee small{display:block;font:700 34px/1.6 'Ns'}
.fee b{display:block;font:900 150px/1.2 'Ns';color:#5FE3EC}
.fee span{display:block;font:900 40px/1.5 'Ns'}
.fee em{display:block;font:700 30px/1.6 'Ns';font-style:normal;color:#B9D7DD}
.bill{position:absolute;z-index:3;left:80px;right:80px;border-radius:40px;background:#fff;box-shadow:0 16px 36px rgba(4,60,75,.13);padding:16px 40px 24px}
.bill .h{font:700 34px/1.7 'Ns';color:#456570;border-bottom:4px dashed #BFDDE2;padding-bottom:6px;margin-bottom:6px}
.bill .l{display:flex;justify-content:space-between;font:900 40px/1.9 'Ns'}
.total{display:flex;justify-content:space-between;align-items:center;margin-top:12px;border-radius:30px;background:#052A36;color:#fff;padding:6px 34px 12px;font:900 42px 'Ns'}
.total b{font:900 80px/1.35 'Ns';color:#5FE3EC}
.chk{display:flex;align-items:center;gap:22px;padding:4px 26px 10px;border-radius:28px;background:#fff;box-shadow:0 10px 22px rgba(4,60,75,.1);font:900 39px/1.75 'Ns'}
.chk img{width:56px;height:56px}
.fl{position:absolute;z-index:4;filter:drop-shadow(0 20px 22px rgba(2,50,65,.32))}
.swipe{position:absolute;z-index:5;top:1396px;left:80px;padding:0 30px 6px;border-radius:40px;background:#fff;font:900 32px/1.7 'Ns'}
.hbar{position:absolute;z-index:5;top:1396px;right:80px;display:flex;gap:22px;align-items:center;line-height:1.5;padding:4px 26px 6px;border-radius:40px;background:#052A36;color:#fff;font:700 29px 'Ns';direction:ltr}
.rg{position:absolute;z-index:3;top:700px;left:50%;width:380px;height:380px;margin-left:-190px;border-radius:50%;background:#052A36}
.rg div{position:absolute;inset:14px;border-radius:50%;overflow:hidden;background:#EFFAFB}
.rg img{width:100%;height:100%;object-fit:cover;object-position:50% 20%}
.nm{position:absolute;z-index:3;top:1094px;left:0;right:0;text-align:center;font:900 72px/1.5 'Ns'}
.ds{position:absolute;z-index:3;top:1200px;left:0;right:0;text-align:center;font:700 38px/1.6 'Ns'}
.ask{position:absolute;z-index:3;top:1256px;left:0;right:0;text-align:center;font:900 44px/1.6 'Ns'}
.soc{position:absolute;z-index:3;top:1348px;left:0;right:0;display:flex;justify-content:center}
.soc>div{display:flex;gap:26px;align-items:center;padding:12px 32px;border-radius:40px;background:#052A36;color:#fff;font:700 31px 'Ns';direction:ltr}
'''
def slide(i,body,aq=False,handles=True):
    h='' if handles else ' data-handles="off"'
    return f'<section class="slide{" aq" if aq else ""}"{h}><div class="tag"><img src="assets/drop.webp" alt="">فاتورة البيت · المياه</div><div class="pg">{i+1}/7</div>{body}</section>'
def ic(n): return f'<img class="ic" src="assets/{n}.webp" alt="">'
def fl(n,t,l,s,r): return f'<img class="fl" src="assets/{n}.webp" alt="" style="top:{t}px;left:{l}px;width:{s}px;transform:rotate({r}deg)">'
def step(n,t,s): return f'<div class="card"><div class="n">{n}</div><div><b>{t}</b><span>{s}</span></div></div>'
def chk(t): return f'<div class="chk"><img src="assets/ok.webp" alt=""><span>{t}</span></div>'
def row(a,b,hot=False): return f'<div class="row{" hot" if hot else ""}"><span>{a}</span><b>{b}</b></div>'
S=[]
S.append(slide(0,'<h1 style="text-align:center;font-size:136px;line-height:1.3;top:318px">من اليوم<br>مويتك أغلى</h1>'
'<div class="drop"><div></div></div>'
+fl('drop',800,110,180,-14)+fl('bill',1060,800,180,10)+
'<div class="pill" style="top:1308px"><span>افحص التسريب <i>قبل أول فاتورة</i></span></div>'
'<div class="swipe">اسحب ←</div><div class="hbar">{{HANDLES}}</div>',aq=True))
S.append(slide(1,'<h2>أربع شرائح<br><em>للسكني</em></h2>'
'<div class="photo" style="top:650px;height:270px;background-image:url(assets/flow.jpg);background-position:50% 55%"></div>'
'<div class="z stack" style="top:942px;gap:12px">'+row('أول 15 م³','1 ريال')+row('من 15 إلى 30','2 ريال')+row('من 30 إلى 45','4 ريال',True)+row('أكثر من 45','6 ريال',True)+'</div>'
'<div class="note" style="top:1336px">سعر المتر المكعب للماء · الصرف نصفه · قبل الضريبة</div>'))
S.append(slide(2,'<h2>ورسم ثابت<br><em>كل شهر</em></h2><div class="z fee" style="top:668px">'
'<div><small>عداد حتى 20 ملم</small><b>30</b><span>ريال</span><em>20 ماء + 10 صرف</em></div>'
'<div><small>عداد 21 إلى 40 ملم</small><b>60</b><span>ريال</span><em>40 ماء + 20 صرف</em></div></div>'
'<div class="z stack" style="top:1106px"><div class="card">'+ic('zoom')+'<div><b>أكثر من وحدة على العداد؟</b><span>كل وحدة إضافية: +30 ريال</span></div></div></div>'
'<div class="pill" style="top:1296px"><span>الأسعار <i>قبل ضريبة 15%</i></span></div>'))
S.append(slide(3,'<h2>احسبها<br><em>بنفسك</em></h2><div class="bill" style="top:656px">'
'<div class="h">مثال توضيحي: 30 م³ · عداد حتى 20 ملم</div>'
'<div class="l"><span>أول 15 متر</span><span>15 ريال</span></div><div class="l"><span>الـ15 اللي بعدها</span><span>30 ريال</span></div>'
'<div class="l"><span>الصرف الصحي (النصف)</span><span>22.5 ريال</span></div><div class="l"><span>الرسم الثابت</span><span>30 ريال</span></div>'
'<div class="total"><span>مع الضريبة</span><b>≈ 112</b><span>ريال</span></div></div>'+fl('bill',430,120,190,-10)+'<div class="pill" style="top:1272px"><span>فوق 30 متر؟ <i>المتر بـ4 ريال</i></span></div>'))
S.append(slide(4,'<h2>افحص<br><em>التسريب</em></h2><div class="z stack" style="top:660px">'
+step(1,'خلّ الخزان يمتلي','وبعدها وقّف استخدام الماء كله')+step(2,'صوّر رقم العداد','كل الأرقام اللي تظهر فيه')+step(3,'بعد ساعة صوّره ثاني','وقارن بين الصورتين')
+'</div>'+fl('time',430,120,190,-10)+'<div class="pill" style="top:1206px"><span>تحرّك الرقم؟ <i>ممكن فيه تسريب</i></span></div>'))
S.append(slide(5,'<h2>احفظها قبل<br><em>أول فاتورة</em></h2><div class="z stack" style="top:656px;gap:12px">'
+chk('اعرف قطر عدادك')+chk('تابع استهلاكك بالمتر المكعب')+chk('بعد 30 م³ يغلى المتر')+chk('افحص العداد وأنت ما تستخدم ماء')+chk('لوّن ماء خزان السيفون وراقب')+chk('صلّح أي تنقيط بدري')
+'</div><div class="pill" style="top:1280px"><span>استهلاك ديسمبر <i>بالتعرفة القديمة</i></span></div>'))
S.append(slide(6,'''<h2 style="text-align:center">كم تتوقع<br>فاتورتك؟</h2>
<div class="rg"><div><img src="{{AVATAR}}" alt=""></div></div>
<div class="nm">علي التميمي</div><div class="ds">تابعني قبل ما يفوتك الجديد</div>
<div class="ask">قل لي في التعليقات 👇</div><div class="soc"><div>{{HANDLES}}</div></div>''',aq=True,handles=False))
open(OUT,'w').write(f'<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(S)}</body></html>')
