import sys
OUT=sys.argv[1]
AR='U+0600-06FF,U+0750-077F,U+08A0-08FF,U+FB50-FDFF,U+FE70-FEFF,U+200C-200F'
LA='U+0000-00FF,U+2000-206F,U+2190-21FF'
faces=''.join(f"@font-face{{font-family:'Ch';font-weight:{w};src:url(assets/changa-{s}-{w}-normal.woff2) format('woff2');unicode-range:{r}}}"
  for w in (500,700,800) for s,r in (('arabic',AR),('latin',LA)))
CSS=faces+'''
*{margin:0;padding:0;box-sizing:border-box}
body{background:#000;font-family:'Ch',sans-serif}
.slide{width:1080px;height:1920px;position:relative;overflow:hidden;direction:rtl;color:#fff;background:linear-gradient(175deg,#1F45F0 0%,#1536D6 45%,#0C1F8F 100%)}
.au{position:absolute;border-radius:50%;filter:blur(110px);z-index:0}
.tag{position:absolute;top:248px;right:80px;z-index:5;padding:8px 30px 10px;border-radius:50px;background:#D9FF3D;color:#0B1440;font:800 30px 'Ch'}
.pg{position:absolute;top:256px;left:80px;z-index:5;direction:ltr;font:800 30px 'Ch';color:rgba(255,255,255,.75)}
h1,h2{position:absolute;z-index:3;right:80px;left:60px;top:345px}
h1{font:800 108px/1.38 'Ch'}
h2{font:800 100px/1.38 'Ch'}
h1 em,h2 em{font-style:normal;color:#D9FF3D}
.z{position:absolute;z-index:3;left:80px;right:80px}
/* ورقة فاتورة بحافة مقصوصة */
.paper{position:relative;background:#FFFDF4;color:#0B1440;border-radius:36px 36px 0 0;padding:34px 44px 30px}
.paper::after{content:'';position:absolute;left:0;right:0;top:100%;height:26px;background:linear-gradient(-45deg,transparent 18px,#FFFDF4 0) 0 0/36px 26px,linear-gradient(45deg,transparent 18px,#FFFDF4 0) 0 0/36px 26px}
.sh{filter:drop-shadow(0 30px 40px rgba(3,8,60,.45))}
.ic{display:block;filter:drop-shadow(0 14px 18px rgba(3,8,60,.35))}
.ln{display:flex;justify-content:space-between;align-items:center;gap:20px;padding:12px 0;border-bottom:4px dashed rgba(11,20,64,.18);font:700 44px/1.5 'Ch'}
.ln:last-child{border-bottom:0}
.ln b{font:800 52px/1.4 'Ch';direction:ltr}
.ln.tot{margin-top:14px;padding:12px 30px;border-radius:24px;background:#0B1440;color:#fff;border:0}
.ln.tot b{color:#D9FF3D;font-size:60px}
.hd{text-align:center;font:800 30px 'Ch';color:#1536D6;letter-spacing:0}
.hero{position:absolute;z-index:2;left:80px;right:80px;top:690px;height:560px;border-radius:56px;overflow:hidden;box-shadow:0 36px 70px rgba(3,8,60,.55)}
.hero .p{position:absolute;inset:0;background:url(assets/lines.jpg) 50% 60%/cover}
.date{position:absolute;z-index:4;left:0;right:0;top:752px;text-align:center}
.date span{display:inline-block;padding:2px 50px 12px;border-radius:30px;background:#D9FF3D;color:#0B1440;font:800 72px/1.4 'Ch'}
.fl{position:absolute;z-index:5}
.note{position:absolute;z-index:4;top:1290px;left:0;right:0;text-align:center}
.note span{display:inline-block;padding:6px 40px 12px;border-radius:50px;background:#FFFDF4;color:#0B1440;font:800 36px 'Ch'}
.swipe{position:absolute;z-index:5;top:1406px;left:80px;padding:8px 30px 10px;border-radius:40px;background:#0B1440;color:#fff;font:700 28px 'Ch'}
.hbar{position:absolute;z-index:5;top:1406px;right:80px;display:flex;gap:26px;align-items:center;padding:12px 28px;border-radius:40px;background:#0B1440;color:#fff;font:700 25px 'Ch'}
.cap{position:absolute;z-index:3;left:80px;right:80px;text-align:center}
.big{font:800 46px/1.6 'Ch'}
.big b{color:#D9FF3D}
.sm{font:500 30px/1.7 'Ch';color:rgba(255,255,255,.85)}
.jump{display:flex;align-items:center;justify-content:center;gap:40px;direction:rtl;font:800 150px/1.25 'Ch'}
.jump i{font-style:normal;color:#9AA0C0;font-size:110px}
.jump u{text-decoration:none;font-size:80px;color:#1536D6}
.jump b{color:#0B1440}
.lab{text-align:center;font:800 36px/1.5 'Ch'}
.photo{position:absolute;z-index:2;left:80px;right:80px;top:668px;height:226px;border-radius:40px;background:url(assets/panel.jpg) 50% 50%/cover;box-shadow:0 24px 50px rgba(3,8,60,.5)}
.fees{display:grid;grid-template-columns:1fr 1fr;gap:20px}
.fee{border-radius:28px;background:#FFFDF4;color:#0B1440;text-align:center;padding:14px 10px 18px}
.fee b{display:block;font:800 74px/1.25 'Ch';color:#1536D6}
.fee span{display:block;font:700 30px/1.5 'Ch'}
.fee.on{background:#D9FF3D}.fee.on b{color:#0B1440}
.tips{top:680px;display:flex;flex-direction:column;gap:20px}
.tip{display:flex;align-items:center;gap:30px;padding:22px 34px;border-radius:32px;background:#FFFDF4;color:#0B1440;font:800 40px/1.55 'Ch';box-shadow:0 22px 40px rgba(3,8,60,.4)}
.tip .ic{width:96px;height:96px;flex:none}
.rg{position:absolute;z-index:3;top:682px;left:50%;width:372px;height:372px;margin-left:-186px;border-radius:50%;background:#D9FF3D;box-shadow:0 30px 60px rgba(3,8,60,.5)}
.rg div{position:absolute;inset:16px;border-radius:50%;overflow:hidden;background:#0B1440}
.rg img{width:100%;height:100%;object-fit:cover;object-position:50% 20%}
.nm{position:absolute;z-index:3;top:1072px;left:0;right:0;text-align:center;font:800 68px/1.45 'Ch'}
.ds{position:absolute;z-index:3;top:1178px;left:0;right:0;text-align:center;font:500 32px/1.7 'Ch';color:rgba(255,255,255,.85)}
.ask{position:absolute;z-index:3;top:1240px;left:0;right:0;text-align:center;font:800 40px/1.7 'Ch';color:#D9FF3D}
.soc{position:absolute;z-index:3;top:1332px;left:0;right:0;display:flex;justify-content:center}
.soc>div{display:flex;gap:26px;align-items:center;padding:14px 32px;border-radius:40px;background:#FFFDF4;color:#0B1440;font:700 27px 'Ch'}
'''
AU=[[('#4F7BFF',-220,80,620,.55),('#D9FF3D',760,1450,420,.14)],[('#4F7BFF',600,120,620,.5),('#00B7FF',-280,1100,560,.3)],
    [('#00B7FF',-240,180,520,.3),('#4F7BFF',600,1200,640,.45)],[('#4F7BFF',-240,500,600,.5),('#D9FF3D',760,120,380,.12)],
    [('#00B7FF',620,300,520,.3),('#4F7BFF',-260,1250,640,.45)],[('#4F7BFF',580,80,600,.5),('#D9FF3D',-160,1500,400,.12)],
    [('#4F7BFF',220,480,660,.6),('#00B7FF',-260,1400,520,.3)]]
def slide(i,body,handles=True):
    au=''.join(f'<i class="au" style="background:{c};left:{x}px;top:{y}px;width:{s}px;height:{s}px;opacity:{o}"></i>' for c,x,y,s,o in AU[i])
    h='' if handles else ' data-handles="off"'
    return f'<section class="slide"{h}>{au}<div class="tag">السعودية · فاتورة الكهرباء</div><div class="pg">{i+1}/7</div>{body}</section>'
def ic(n): return f'<img class="ic" src="assets/{n}.webp" alt="">'
def fl(n,t,l,s,r): return f'<img class="ic fl" src="assets/{n}.webp" alt="" style="top:{t}px;left:{l}px;width:{s}px;transform:rotate({r}deg)">'
def paper(top,inner): return f'<div class="z sh" style="top:{top}px"><div class="paper">{inner}</div></div>'
def ln(a,b,c=''): return f'<div class="ln {c}"><span>{a}</span><b>{b}</b></div>'
S=[]
S.append(slide(0,'<h1>فاتورة كهربائك<br><em>بتتغير!</em></h1><div class="hero"><div class="p"></div></div><div class="date"><span>من 1 يناير 2027</span></div>'
+fl('receipt',1030,70,250,-12)+fl('bolt',1060,800,200,12)+
'<div class="note"><span>احسبها قبل ما توصلك</span></div><div class="swipe">اسحب ←</div><div class="hbar">{{HANDLES}}</div>'))
S.append(slide(1,'<h2>سعر الكيلوواط<br><em>يرتفع</em></h2>'
+paper(690,'<div class="lab">أول 6000 كيلوواط بالشهر</div><div class="jump"><i>18</i><u>←</u><b>21</b></div><div class="lab" style="color:#1536D6">هللة</div>')
+'<div class="cap" style="top:1170px"><div class="big">وفوق 6000: <b>من 30 إلى 33</b></div><div class="sm">للسكني · الأسعار بدون ضريبة القيمة المضافة</div></div>'))
S.append(slide(2,'<h2>ورسم ثابت<br><em>كل شهر</em></h2><div class="photo"></div>'
'<div class="z fees" style="top:916px"><div class="fee on"><b>70 ريال</b><span>قاطع أقل من 100 أمبير</span></div><div class="fee"><b>80 ريال</b><span>من 100 لأقل من 200</span></div><div class="fee"><b>90 ريال</b><span>من 200 لأقل من 300</span></div><div class="fee"><b>100 ريال</b><span>300 أمبير وأكثر</span></div></div>'
'<div class="cap" style="top:1304px"><div class="sm">يحل محل رسم خدمة العداد الحالي</div></div>'))
S.append(slide(3,'<h2>احسبها<br><em>بنفسك</em></h2>'
+paper(678,'<div class="hd">مثال توضيحي · استهلاك 1000 كيلوواط</div>'+ln('الاستهلاك × 0.21','210')+ln('الرسم الثابت','70 +')+ln('ضريبة 15%','42 +')+ln('الفاتورة','322','tot'))
+'<div class="cap" style="top:1290px"><div class="sm">لقاطع أقل من 100 أمبير · وحتى 6000 كيلوواط</div></div>'))
S.append(slide(4,'<h2>قريباً من<br><em>استهلاكك؟</em></h2>'
+paper(672,'<div class="hd">الفاتورة التقريبية بالريال · شاملة الضريبة</div>'+ln('500 كيلوواط','201')+ln('1000 كيلوواط','322')+ln('2000 كيلوواط','564')+ln('3000 كيلوواط','805'))
+'<div class="cap" style="top:1272px"><div class="sm">قاطع أقل من 100 أمبير · تقدير للتوضيح<br>🔖 احفظها وقارنها بفاتورتك</div></div>'))
S.append(slide(5,'<h2>وفّر 100 كيلو<br><em>= 24 ريال</em></h2>'
f'<div class="z tips"><div class="tip">{ic("ac")}<span>اضبط المكيف على درجة معتدلة</span></div><div class="tip">{ic("shower")}<span>أطفئ السخان وقت ما تحتاجه</span></div><div class="tip">{ic("bulb")}<span>بدّل للمبات الموفّرة</span></div><div class="tip">{ic("search")}<span>قارن استهلاكك كل شهر</span></div></div>'
'<div class="cap" style="top:1326px"><div class="sm">شامل الضريبة · ضمن أول 6000 كيلوواط</div></div>'))
S.append(slide(6,'''<h2 style="text-align:center;left:80px">كم استهلاكك<br><em>بالشهر؟</em></h2>
<div class="rg"><div><img src="{{AVATAR}}" alt=""></div></div>
<div class="nm">علي التميمي</div><div class="ds">تابعني لأشياء تمس جيبك وجوالك</div>
<div class="ask">اكتب الرقم ونحسبها لك 👇</div><div class="soc"><div>{{HANDLES}}</div></div>''',handles=False))
open(OUT,'w').write(f'<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(S)}</body></html>')
