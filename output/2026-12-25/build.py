import sys, random, os
OUT=sys.argv[1]
faces=''.join(f"@font-face{{font-family:'Kfi';font-weight:{w};src:url(assets/noto-kufi-arabic-{s}-{w}-normal.woff2) format('woff2');unicode-range:{r}}}"
  for w in (400,600,800) for s,r in (('arabic','U+0600-06FF,U+0750-077F,U+08A0-08FF,U+FB50-FDFF,U+FE70-FEFF,U+200C-200F'),('latin','U+0000-00FF,U+2000-206F,U+2190-21FF')))
CSS=faces+'''
*{margin:0;padding:0;box-sizing:border-box}
body{background:#000;font-family:'Kfi',sans-serif}
.slide{width:1080px;height:1920px;position:relative;overflow:hidden;direction:rtl;color:#fff;background:#1C0710}
.au{position:absolute;border-radius:50%;filter:blur(100px);z-index:0}
.stream{position:absolute;left:0;top:0;width:1080px;height:1920px;z-index:1}
.tag{position:absolute;top:248px;right:80px;z-index:5;display:flex;align-items:center;gap:14px;padding:10px 26px 12px;border-radius:50px;background:rgba(255,255,255,.1);border:2px solid rgba(255,198,92,.55);font:600 27px 'Kfi'}
.tag img{width:38px;height:38px}
.pg{position:absolute;top:262px;left:80px;z-index:5;font:600 28px 'Space Grotesk';direction:ltr;color:rgba(255,255,255,.55)}
h2{position:absolute;top:352px;right:80px;left:80px;z-index:3;font:800 90px/1.5 'Kfi'}
h2 em,h1 em{font-style:normal;color:#FFC65C}
.glass{background:linear-gradient(160deg,rgba(255,255,255,.13),rgba(255,255,255,.045));border:2px solid rgba(255,255,255,.17);border-radius:44px;backdrop-filter:blur(24px);box-shadow:0 30px 60px rgba(0,0,0,.35),inset 0 1px 0 rgba(255,255,255,.18)}
.z{position:absolute;z-index:3;left:80px;right:80px}
.ic{display:block;filter:drop-shadow(0 18px 24px rgba(0,0,0,.45))}
.cap{position:absolute;z-index:3;left:80px;right:80px;text-align:center}
.big{font:800 39px/1.7 'Kfi'}
.big b{color:#FFC65C}
.sm{font:400 25px/1.8 'Kfi';color:rgba(255,255,255,.68)}
h1{position:absolute;top:338px;right:80px;left:50px;z-index:3;font:800 88px/1.55 'Kfi'}
.hero{position:absolute;z-index:2;left:80px;right:80px;top:712px;height:560px;border-radius:64px;overflow:hidden;border:3px solid rgba(255,198,92,.55);box-shadow:0 0 120px rgba(255,120,80,.35)}
.hero .p{position:absolute;inset:0;background:url(assets/chip.jpg) 50% 50%/cover}
.hero .s{position:absolute;inset:0;background:radial-gradient(circle at 50% 50%,rgba(28,7,16,.1),rgba(28,7,16,.75))}
.lockbig{position:absolute;z-index:4;left:50%;top:800px;width:370px;margin-left:-185px}
.fl{position:absolute;z-index:4}
.chip{position:absolute;z-index:4;top:1310px;left:0;right:0;text-align:center}
.chip span{display:inline-block;padding:8px 34px 14px;border-radius:50px;background:#FFC65C;color:#1C0710;font:800 30px 'Kfi'}
.swipe{position:absolute;z-index:5;top:1406px;left:80px;padding:10px 28px 14px;border-radius:40px;background:rgba(255,255,255,.12);border:2px solid rgba(255,255,255,.2);font:600 25px 'Kfi'}
.hbar{position:absolute;z-index:5;top:1406px;right:80px;display:flex;gap:26px;align-items:center;padding:12px 28px 14px;border-radius:40px;background:rgba(255,255,255,.12);border:2px solid rgba(255,255,255,.2);font:600 25px 'Kfi'}
.rows{top:662px;display:flex;flex-direction:column;gap:22px}
.row{display:flex;align-items:center;gap:30px;padding:28px 34px;border-radius:40px}
.row .ic{width:122px;height:122px;flex:none}
.row b{display:block;font:800 34px/1.7 'Kfi'}
.row small{display:block;font:400 25px/1.8 'Kfi';color:rgba(255,255,255,.7)}
.row.hot{border-color:#FFC65C;box-shadow:0 0 70px rgba(255,198,92,.28)}
.tight .row{padding:14px 30px}.tight .row .ic{width:104px;height:104px}
.dn{text-align:center;font:800 40px 'Space Grotesk';color:#FFC65C;line-height:.6}
.two{display:flex;gap:24px;top:662px;height:520px}
.two>div{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:20px;text-align:center;padding:24px}
.two .ic{width:190px;height:190px}
.two .k{font:600 27px 'Kfi';padding:4px 30px 10px;border-radius:30px;background:rgba(255,255,255,.12)}
.two .t{font:800 37px/1.8 'Kfi'}
.two .old{opacity:.6}
.two .new{border-color:#FFC65C;box-shadow:0 0 90px rgba(255,198,92,.35)}
.two .new .k{background:#FFC65C;color:#1C0710}
.path{top:662px;padding:30px 36px 36px;text-align:center}
.path .h{display:inline-block;font:800 28px 'Kfi';padding:4px 30px 10px;border-radius:30px;background:#FFC65C;color:#1C0710}
.step{margin-top:20px;padding:18px;border-radius:30px;background:rgba(255,255,255,.09);font:800 34px/1.7 'Kfi'}
.num{flex:none;width:78px;height:78px;border-radius:26px;display:grid;place-items:center;font:700 38px 'Space Grotesk';background:#FFC65C;color:#1C0710}
.tick{flex:none;width:74px;height:74px;border-radius:24px;background:#FFC65C;color:#1C0710;display:grid;place-items:center;font:700 40px 'Space Grotesk'}
.save{position:absolute;z-index:3;top:1312px;left:80px;right:80px;text-align:center;font:800 29px 'Kfi';color:#FFC65C}
.rg{position:absolute;z-index:3;top:660px;left:50%;width:390px;height:390px;margin-left:-195px;border-radius:50%;background:conic-gradient(#FFC65C,#FF7A59,#E8487F,#FFC65C);box-shadow:0 0 120px rgba(255,122,89,.45)}
.rg div{position:absolute;inset:14px;border-radius:50%;overflow:hidden;background:#2A0E18}
.rg img{width:100%;height:100%;object-fit:cover;object-position:50% 20%}
.nm{position:absolute;z-index:3;top:1074px;left:0;right:0;text-align:center;font:800 64px/1.7 'Kfi'}
.ds{position:absolute;z-index:3;top:1200px;left:0;right:0;text-align:center;font:400 27px/1.8 'Kfi';color:rgba(255,255,255,.72)}
.ask{position:absolute;z-index:3;top:1262px;left:0;right:0;text-align:center;font:800 32px/1.8 'Kfi';color:#FFC65C}
.soc{position:absolute;z-index:3;top:1346px;left:0;right:0;display:flex;justify-content:center}
.soc>div{display:flex;gap:26px;align-items:center;padding:12px 30px 14px;border-radius:40px;background:#fff;color:#1C0710;font:600 27px 'Kfi'}
'''
# سيل رموز مشفّرة متصل عبر الشرائح
random.seed(25)
CH='0123456789ABCDEF#$%&*+=?@'
ROWS=[''.join(random.choice(CH) if random.random()>.12 else '·' for _ in range(600)) for _ in range(5)]
def stream(i):
    # ملف SVG كخلفية: زخرفة لا تدخل في فحص النص
    t=''.join(f'<text x="{-i*1080}" y="{y+34}" fill="#FFC65C" fill-opacity="{op}" font-family="monospace" font-size="34" font-weight="700" letter-spacing="6">{ROWS[k].replace("&","&amp;")}</text>' for k,(y,op) in enumerate([(640,.07),(890,.12),(1140,.09),(1530,.08),(150,.07)]))
    open(os.path.join(os.path.dirname(OUT),'assets',f'stream{i}.svg'),'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920">{t}</svg>')
    return f'<img class="stream" src="assets/stream{i}.svg" alt="">'
AU=[[('#B01E4A',-200,120,640,.5),('#FF7A59',700,860,520,.25),('#6D1B7B',-120,1450,520,.35)],
    [('#6D1B7B',620,80,620,.45),('#B01E4A',-260,900,620,.45),('#FFC65C',700,1520,420,.14)],
    [('#FF7A59',-240,160,520,.22),('#B01E4A',640,760,660,.45),('#6D1B7B',-160,1500,480,.35)],
    [('#B01E4A',580,140,620,.45),('#6D1B7B',-260,950,640,.4),('#FF7A59',700,1500,420,.16)],
    [('#6D1B7B',-200,100,620,.45),('#FF7A59',700,520,440,.18),('#B01E4A',-100,1500,480,.35)],
    [('#B01E4A',620,100,520,.4),('#6D1B7B',-260,760,660,.45),('#FFC65C',620,1450,420,.12)],
    [('#B01E4A',220,520,660,.5),('#6D1B7B',-260,1200,520,.35),('#FF7A59',700,100,420,.18)]]
def slide(i,body,handles=True):
    au=''.join(f'<i class="au" style="background:{c};left:{x}px;top:{y}px;width:{s}px;height:{s}px;opacity:{o}"></i>' for c,x,y,s,o in AU[i])
    pg=f'<div class="pg">{i+1}/7</div>' if i else ''
    h='' if handles else ' data-handles="off"'
    tag='<div class="tag"><img src="assets/whatsapp-color.svg" alt="">تقنية · تشفير واتساب</div>'
    return f'<section class="slide"{h}>{au}{stream(i)}{tag}{pg}{body}</section>'
def ic(n): return f'<img class="ic" src="assets/{n}.webp" alt="">'
def fl(n,t,l,s,r): return f'<img class="ic fl" src="assets/{n}.webp" alt="" style="top:{t}px;left:{l}px;width:{s}px;transform:rotate({r}deg)">'
S=[]
S.append(slide(0,'<h1>رسالتك اليوم…<br><em>قد تنفك بعد سنين</em></h1><div class="hero"><div class="p"></div><div class="s"></div></div><img class="ic lockbig" src="assets/lockkey.webp" alt="">'
+fl('wait',720,90,170,-12)+fl('spy',1090,840,180,10)+
'<div class="chip"><span>وواتساب رد عليها · ديسمبر 2026</span></div><div class="swipe">اسحب ←</div><div class="hbar">{{HANDLES}}</div>'))
S.append(slide(1,f'''<h2>وش<br><em>الخطر؟</em></h2>
<div class="z rows tight" style="gap:12px;top:650px"><div class="glass row">{ic("spy")}<div><b>يلقط الرسالة وهي مشفّرة</b><small>ما يقدر يقراها اليوم</small></div></div><div class="dn">↓</div>
<div class="glass row">{ic("disk")}<div><b>يخزّنها عنده</b><small>وينتظر</small></div></div><div class="dn">↓</div>
<div class="glass row hot">{ic("pc")}<div><b>يفكها بحاسوب كمّي</b><small>لما يتوفر مستقبلاً</small></div></div></div>
<div class="cap" style="top:1318px"><div class="sm">اسمه «خزّن الآن وفُك لاحقاً» · خطر مستقبلي محتمل</div></div>'''))
S.append(slide(2,f'''<h2>وش سوّى<br><em>واتساب؟</em></h2>
<div class="z two"><div class="glass old">{ic("lock")}<span class="k">قبل</span><span class="t">تشفير ضد<br>حواسيب اليوم</span></div>
<div class="glass new">{ic("shield")}<span class="k">الحين</span><span class="t">طبقة إضافية<br>ضد الكمّي</span></div></div>
<div class="cap" style="top:1220px"><div class="big">تبدأ بالمحادثات <b>الفردية</b></div><div class="sm">على الجوال والويب · أعلنتها ميتا في 21 ديسمبر والطرح تدريجي</div></div>'''))
S.append(slide(3,f'''<h2>وش المطلوب<br><em>منك؟</em></h2>
<div class="z glass path"><span class="h">ما فيه زر تفعيل</span><div class="step">حدّث واتساب من المتجر</div><div class="step">افتح محادثة ← اضغط الاسم</div><div class="step">ادخل «التشفير» وقارن الرمز</div></div>
<div class="cap" style="top:1230px"><div class="big">تشتغل <b>تلقائياً</b></div><div class="sm">ما فيه علامة تبيّن الطبقة الجديدة · الرمز يأكد التشفير بينكم</div></div>'''))
S.append(slide(4,f'''<h2>الثغرة المنسية:<br><em>النسخة الاحتياطية</em></h2>
<div class="z rows steps" style="gap:18px;top:700px"><div class="glass row"><span class="num">1</span><div><b>الإعدادات ← الدردشات</b></div></div>
<div class="glass row"><span class="num">2</span><div><b>النسخ الاحتياطي للدردشات</b></div></div>
<div class="glass row"><span class="num">3</span><div><b>النسخ المشفّر من طرف لطرف</b></div></div></div>
<div class="cap" style="top:1222px"><div class="big">فعّلها، واحفظ <b>كلمة السر</b></div><div class="sm">ميزة موجودة من قبل، وأغلب الناس ما فعّلوها · الأسماء قد تختلف</div></div>'''.replace('أغلب الناس ما فعّلوها','يغفل عنها كثيرون')))
S.append(slide(5,'''<h2>احفظها<br><em>وأمّن محادثاتك</em></h2>
<div class="z rows" style="gap:18px"><div class="glass row"><span class="tick">✓</span><div><b>حدّث واتساب</b></div></div>
<div class="glass row"><span class="tick">✓</span><div><b>شفّر النسخة الاحتياطية</b></div></div>
<div class="glass row"><span class="tick">✓</span><div><b>قارن رمز التشفير للمهمين</b></div></div>
<div class="glass row"><span class="tick">✓</span><div><b>للحساس: رسائل تختفي</b></div></div></div>
<div class="save">🔖 احفظها وأرسلها لقروب العائلة</div>'''))
S.append(slide(6,'''<h2 style="text-align:center">نسختك<br><em>مشفّرة ولا لا؟</em></h2>
<div class="rg"><div><img src="{{AVATAR}}" alt=""></div></div>
<div class="nm">علي التميمي</div><div class="ds">كل يوم جديد التقنية يوصلك</div>
<div class="ask">افتح الإعدادات واكتب لنا 👇</div><div class="soc"><div>{{HANDLES}}</div></div>''',handles=False))
open(OUT,'w').write(f'<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(S)}</body></html>')
