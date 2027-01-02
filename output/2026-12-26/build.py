import sys
OUT=sys.argv[1]
faces=''.join(f"@font-face{{font-family:'Tj';font-weight:{w};src:url(assets/tajawal-{s}-{w}-normal.woff2) format('woff2');unicode-range:{r}}}"
  for w in (500,700,900) for s,r in (('arabic','U+0600-06FF,U+0750-077F,U+08A0-08FF,U+FB50-FDFF,U+FE70-FEFF,U+200C-200F'),('latin','U+0000-00FF,U+2000-206F,U+2190-21FF')))
CSS=faces+'''
*{margin:0;padding:0;box-sizing:border-box}
body{background:#000;font-family:'Tj',sans-serif}
.slide{width:1080px;height:1920px;position:relative;overflow:hidden;direction:rtl;color:#170A04;background:linear-gradient(170deg,#FF6B2C 0%,#FF5A1F 45%,#E8420C 100%)}
.au{position:absolute;border-radius:50%;filter:blur(110px);z-index:0}
.tag{position:absolute;top:248px;right:80px;z-index:5;display:flex;align-items:center;gap:14px;padding:12px 28px;border-radius:50px;background:#170A04;color:#fff;font:700 30px 'Tj'}
.tag img{width:34px;height:34px;filter:invert(1)}
.pg{position:absolute;top:252px;left:80px;z-index:5;width:250px;text-align:left;direction:ltr}
.pg b{display:block;font:700 26px 'Tj';margin-bottom:8px}
.pg i{display:block;height:16px;border-radius:10px;background:rgba(23,10,4,.22);overflow:hidden}
.pg i u{display:block;height:100%;background:#fff;border-radius:10px}
h1,h2{position:absolute;z-index:3;right:80px;left:60px;top:350px}
h2{font:900 108px/1.32 'Tj'}
h1{font:900 118px/1.3 'Tj'}
h2 em,h1 em{font-style:normal;color:#fff}
.z{position:absolute;z-index:3;left:80px;right:80px}
.card{background:#FFF8F3;border-radius:46px;box-shadow:0 34px 60px rgba(90,20,0,.35)}
.ic{display:block;filter:drop-shadow(0 16px 20px rgba(60,10,0,.3))}
.rows{top:690px;display:flex;flex-direction:column;gap:24px}
.row{display:flex;align-items:center;gap:30px;padding:30px 36px}
.row .ic{width:116px;height:116px;flex:none}
.row b{display:block;font:900 42px/1.45 'Tj'}
.row small{display:block;font:500 32px/1.5 'Tj';color:#6B4A3C}
.cap{position:absolute;z-index:3;left:80px;right:80px;text-align:center}
.big{font:900 46px/1.5 'Tj'}
.big b{color:#fff}
.sm{font:700 32px/1.6 'Tj';color:#2B1208}
.hero{position:absolute;z-index:2;left:80px;right:80px;top:700px;height:560px;border-radius:60px;overflow:hidden;background:#000;box-shadow:0 40px 80px rgba(90,20,0,.5)}
.hero .p{position:absolute;inset:0;background:url(assets/iphone.jpg) 50% 42%/cover;opacity:.85}
.hero .s{position:absolute;inset:0;background:linear-gradient(90deg,rgba(0,0,0,.15),rgba(0,0,0,.7))}
.ver{position:absolute;z-index:3;left:80px;right:80px;top:850px;direction:ltr;text-align:center;color:#fff;font:900 250px/1 'Tj';text-shadow:0 10px 50px rgba(0,0,0,.8)}
.ver2{position:absolute;z-index:3;left:0;right:0;top:1120px;text-align:center}
.ver2 span{display:inline-block;padding:12px 40px;border-radius:50px;background:#FF5A1F;font:900 40px 'Tj';color:#170A04}
.fl{position:absolute;z-index:4}
.note{position:absolute;z-index:4;top:1296px;left:0;right:0;text-align:center}
.note span{display:inline-block;padding:10px 36px;border-radius:50px;background:#FFF8F3;font:900 34px 'Tj'}
.swipe{position:absolute;z-index:5;top:1406px;left:80px;padding:12px 30px;border-radius:40px;background:#170A04;color:#fff;font:700 28px 'Tj'}
.hbar{position:absolute;z-index:5;top:1406px;right:80px;display:flex;gap:26px;align-items:center;padding:12px 28px;border-radius:40px;background:#170A04;color:#fff;font:700 26px 'Tj'}
.two{display:flex;gap:28px;top:690px;height:470px}
.two>div{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px;text-align:center}
.two .v{direction:ltr;font:900 118px/1.1 'Tj'}
.two .m{font:900 110px/1 'Tj';width:150px;height:150px;border-radius:50%;display:grid;place-items:center;color:#fff}
.two .t{font:900 38px/1.4 'Tj'}
.two .old{background:rgba(255,248,243,.55)}
.two .old .m{background:#8A6A5E}
.two .new{border:8px solid #170A04}
.two .new .m{background:#0E9F5A}
.path{top:690px;padding:40px 36px 44px;text-align:center}
.path .h{display:inline-block;font:900 32px 'Tj';padding:8px 34px;border-radius:40px;background:#170A04;color:#fff}
.step{margin-top:20px;padding:20px;border-radius:30px;background:#FFE7D9;font:900 46px/1.4 'Tj'}
.step.win{background:#0E9F5A;color:#fff}
.down{font:900 40px/.8 'Tj';margin-top:16px;color:#E8420C}
.num{flex:none;width:92px;height:92px;border-radius:30px;display:grid;place-items:center;font:900 50px 'Tj';background:#170A04;color:#fff}
.tight .row{padding:20px 36px}
.tick{flex:none;width:80px;height:80px;border-radius:26px;background:#0E9F5A;color:#fff;display:grid;place-items:center;font:900 48px 'Tj'}
.rg{position:absolute;z-index:3;top:680px;left:50%;width:380px;height:380px;margin-left:-190px;border-radius:50%;background:#fff;box-shadow:0 30px 70px rgba(90,20,0,.45)}
.rg div{position:absolute;inset:14px;border-radius:50%;overflow:hidden;background:#170A04}
.rg img{width:100%;height:100%;object-fit:cover;object-position:50% 20%}
.nm{position:absolute;z-index:3;top:1080px;left:0;right:0;text-align:center;font:900 68px/1.3 'Tj'}
.ds{position:absolute;z-index:3;top:1178px;left:0;right:0;text-align:center;font:700 32px/1.6 'Tj'}
.ask{position:absolute;z-index:3;top:1244px;left:0;right:0;text-align:center;font:900 40px/1.6 'Tj';color:#fff}
.soc{position:absolute;z-index:3;top:1332px;left:0;right:0;display:flex;justify-content:center}
.soc>div{display:flex;gap:26px;align-items:center;padding:14px 32px;border-radius:40px;background:#170A04;color:#fff;font:700 28px 'Tj'}
'''
AU=[[('#FFB36B',-200,100,620,.55),('#C22A00',600,1300,620,.55)],[('#FFB36B',600,60,520,.5),('#C22A00',-240,900,560,.45)],
    [('#C22A00',620,160,520,.4),('#FFB36B',-200,1100,560,.45)],[('#FFB36B',-240,300,560,.45),('#C22A00',600,1250,560,.45)],
    [('#FFB36B',560,200,560,.45),('#C22A00',-200,1300,560,.45)],[('#C22A00',-220,120,560,.4),('#FFB36B',580,1200,560,.45)],
    [('#FFB36B',220,480,660,.55),('#C22A00',-260,1350,560,.45)]]
def slide(i,body,handles=True):
    au=''.join(f'<i class="au" style="background:{c};left:{x}px;top:{y}px;width:{s}px;height:{s}px;opacity:{o}"></i>' for c,x,y,s,o in AU[i])
    pct=round((i+1)/7*100)
    pg=f'<div class="pg"><b>{i+1}/7</b><i><u style="width:{pct}%"></u></i></div>'
    h='' if handles else ' data-handles="off"'
    tag='<div class="tag"><img src="assets/apple.svg" alt="">تقنية · تحديث آيفون</div>'
    return f'<section class="slide"{h}>{au}{tag}{pg}{body}</section>'
def ic(n): return f'<img class="ic" src="assets/{n}.webp" alt="">'
def fl(n,t,l,s,r): return f'<img class="ic fl" src="assets/{n}.webp" alt="" style="top:{t}px;left:{l}px;width:{s}px;transform:rotate({r}deg)">'
def row(icon,b,s=''):
    return f'<div class="card row">{ic(icon)}<div><b>{b}</b>'+(f'<small>{s}</small>' if s else '')+'</div></div>'
def num(n,b,s=''):
    return f'<div class="card row"><span class="num">{n}</span><div><b>{b}</b>'+(f'<small>{s}</small>' if s else '')+'</div></div>'
def tick(b): return f'<div class="card row" style="padding:26px 36px"><span class="tick">✓</span><div><b>{b}</b></div></div>'
L='<span dir="ltr">'
S=[]
S.append(slide(0,'<h1>آيفونك محدّث؟<br><em>تأكد من الرقم</em></h1><div class="hero"><div class="p"></div><div class="s"></div></div><div class="ver">27.3.1</div><div class="ver2"><span>أقل من كذا؟ حدّث الحين</span></div>'
+fl('siren',640,66,180,-12)+
'<div class="note"><span>ثغرة ربما استُغلّت · آبل أصلحتها</span></div><div class="swipe">اسحب ←</div><div class="hbar">{{HANDLES}}</div>'))
S.append(slide(1,f'''<h2>وش<br><em>اللي صار؟</em></h2>
<div class="z rows">{row("siren","تحديث أمني من آبل","صدر 21 ديسمبر 2026")}{row("disk","خلل في النسخ الاحتياطي","ملف خبيث ممكن يشغّل أوامر")}{row("target","ربما استُغلّ فعلاً","ضد أشخاص محددين، بهجوم متطور جداً")}</div>
<div class="cap" style="top:1294px"><div class="sm">مو هلع.. بس لا تأجّل التحديث</div></div>'''))
S.append(slide(2,f'''<h2>عندك 27.3؟<br><em>ما يكفي</em></h2>
<div class="z two"><div class="card old"><span class="m">✕</span><span class="v">27.3</span><span class="t">ما فيه الإصلاح</span></div>
<div class="card new"><span class="m">✓</span><span class="v">27.3.1</span><span class="t">فيه الإصلاح</span></div></div>
<div class="cap" style="top:1196px"><div class="big">للآيفون <b>11 وأحدث</b></div><div class="sm">على <span dir="ltr">iOS 26</span>؟ ما نزل له إصلاح، انتقل لـ <span dir="ltr">iOS 27</span></div></div>'''))
S.append(slide(3,f'''<h2>تأكد الحين<br><em>في ثواني</em></h2>
<div class="z card path"><span class="h">افتح كذا</span><div class="step">الإعدادات</div><div class="down">↓</div><div class="step">عام ← حول</div><div class="down">↓</div><div class="step win">إصدار <span dir="ltr">iOS</span>: <span dir="ltr">27.3.1</span></div></div>
<div class="cap" style="top:1304px"><div class="sm">نفس الرقم أو أعلى؟ أنت بأمان من هذه الثغرة</div></div>'''.replace('أنت بأمان من هذه الثغرة','الإصلاح عندك')))
S.append(slide(4,f'''<h2>أقل؟<br><em>حدّثه كذا</em></h2>
<div class="z rows tight" style="top:670px;gap:18px">{num(1,"وصّل الشاحن والواي فاي")}{num(2,"الإعدادات ← عام","ثم «تحديث البرامج»")}{num(3,"ثبّت التحديث","وانتظر لين يشتغل الجوال")}</div>
<div class="cap" style="top:1232px"><div class="big">وفعّل <b>التحديثات التلقائية</b></div><div class="sm">من نفس الشاشة · أسماء الأزرار قد تختلف قليلاً</div></div>'''))
S.append(slide(5,f'''<h2>احفظها<br><em>وطبّقها</em></h2>
<div class="z rows" style="gap:20px">{tick("تأكد من الرقم 27.3.1")}{tick("حدّث من «تحديث البرامج»")}{tick("فعّل التحديثات التلقائية")}{tick("حدّث جوالات أهلك")}</div>
<div class="cap" style="top:1300px"><div class="sm">🔖 احفظها وأرسلها لقروب العائلة</div></div>'''))
S.append(slide(6,'''<h2 style="text-align:center;left:80px">حدّثت<br><em>ولا باقي؟</em></h2>
<div class="rg"><div><img src="{{AVATAR}}" alt=""></div></div>
<div class="nm">علي التميمي</div><div class="ds">تابعني لتنبيهات التقنية أول بأول</div>
<div class="ask">اكتب «تم» بعد ما تحدّث 👇</div><div class="soc"><div>{{HANDLES}}</div></div>''',handles=False))
open(OUT,'w').write(f'<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(S)}</body></html>')
