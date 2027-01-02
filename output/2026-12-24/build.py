import sys, math
OUT=sys.argv[1]
faces=''.join(f"@font-face{{font-family:'Rdx';font-weight:{w};src:url(assets/readex-pro-{s}-{w}-normal.woff2) format('woff2');unicode-range:{r}}}"
  for w in (300,500,700) for s,r in (('arabic','U+0600-06FF,U+0750-077F,U+08A0-08FF,U+FB50-FDFF,U+FE70-FEFF,U+200C-200F'),('latin','U+0000-00FF,U+2000-206F,U+2190-21FF')))
CSS=faces+'''
*{margin:0;padding:0;box-sizing:border-box}
body{background:#000;font-family:'Rdx',sans-serif}
.slide{width:1080px;height:1920px;position:relative;overflow:hidden;direction:rtl;color:#fff;background:#04231C}
.au{position:absolute;border-radius:50%;filter:blur(100px);z-index:0}
.road{position:absolute;left:0;top:0;z-index:1}
.tag{position:absolute;top:248px;right:80px;z-index:5;padding:10px 30px 14px;border-radius:50px;background:#C6F36B;color:#04231C;font:700 28px 'Rdx'}
.pg{position:absolute;top:262px;left:80px;z-index:5;font:500 28px 'Rdx';direction:ltr;color:rgba(255,255,255,.55)}
h2{position:absolute;top:350px;right:80px;left:80px;z-index:3;font:700 98px/1.36 'Rdx'}
h2 em,h1 em{font-style:normal;color:#C6F36B}
.glass{background:linear-gradient(160deg,rgba(255,255,255,.14),rgba(255,255,255,.05));border:2px solid rgba(255,255,255,.17);border-radius:44px;backdrop-filter:blur(26px);box-shadow:0 30px 60px rgba(0,0,0,.3),inset 0 1px 0 rgba(255,255,255,.18)}
.z{position:absolute;z-index:3;left:80px;right:80px}
.ic{display:block;filter:drop-shadow(0 18px 24px rgba(0,0,0,.45))}
.cap{position:absolute;z-index:3;left:80px;right:80px;text-align:center}
.big{font:700 42px/1.6 'Rdx'}
.big b{color:#C6F36B}
.sm{font:300 27px/1.7 'Rdx';color:rgba(255,255,255,.68)}
/* cover */
h1{position:absolute;top:338px;right:80px;left:50px;z-index:3;font:700 104px/1.42 'Rdx'}
.hero{position:absolute;z-index:2;left:80px;right:80px;top:700px;height:580px;border-radius:64px;overflow:hidden;border:3px solid rgba(255,255,255,.22);box-shadow:0 0 110px rgba(198,243,107,.3)}
.hero div{position:absolute;inset:0;background:url(assets/car.jpg) 45% 70%/cover}
.fl{position:absolute;z-index:4}
.badge{position:absolute;z-index:4;right:120px;top:1186px;display:flex;align-items:center;gap:18px;padding:16px 30px 18px;border-radius:40px;background:#fff;color:#04231C;font:700 32px 'Rdx';box-shadow:0 20px 40px rgba(0,0,0,.35)}
.badge i{font-style:normal;font:700 64px/1 'Rdx';color:#0B7A55}
.chip{position:absolute;z-index:4;top:1316px;left:0;right:0;text-align:center}
.chip span{display:inline-block;padding:10px 34px 14px;border-radius:50px;background:rgba(255,255,255,.12);border:2px solid rgba(255,255,255,.25);font:500 30px 'Rdx'}
.swipe{position:absolute;z-index:5;top:1406px;left:80px;padding:12px 28px 14px;border-radius:40px;background:#C6F36B;color:#04231C;font:700 26px 'Rdx'}
.hbar{position:absolute;z-index:5;top:1406px;right:80px;display:flex;gap:26px;align-items:center;padding:12px 28px 14px;border-radius:40px;background:rgba(255,255,255,.12);border:2px solid rgba(255,255,255,.2);font:500 26px 'Rdx'}
/* bento 2 */
.bento{top:640px;display:grid;grid-template-columns:1fr 1fr;gap:22px}
.tile{height:218px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px;text-align:center;padding:0 16px}
.tile .ic{width:96px;height:96px}
.tile b{font:700 31px/1.5 'Rdx'}
.tile.w{grid-column:1/3;flex-direction:row;height:150px;gap:28px}
.tile.hot{border-color:#C6F36B;box-shadow:0 0 60px rgba(198,243,107,.25)}
/* rows */
.rows{top:650px;display:flex;flex-direction:column;gap:22px}
.row{display:flex;align-items:center;gap:30px;padding:30px 34px;border-radius:40px}
.row .ic{width:120px;height:120px;flex:none}
.row b{display:block;font:700 37px/1.55 'Rdx'}
.row small{display:block;font:300 28px/1.6 'Rdx';color:rgba(255,255,255,.7)}
.num{flex:none;width:80px;height:80px;border-radius:26px;display:grid;place-items:center;font:700 38px 'Rdx';background:#C6F36B;color:#04231C}
.steps{gap:18px;top:655px}.steps .row{padding:22px 30px;gap:26px}.steps b{font-size:35px}
/* mojaz */
.ph{top:630px;height:300px;border-radius:48px;overflow:hidden;border:3px solid rgba(255,255,255,.22)}
.ph div{position:absolute;inset:0;background:url(assets/mech.jpg) 50% 45%/cover}
.q{top:955px;display:grid;grid-template-columns:1fr 1fr;gap:18px}
.q div{display:flex;align-items:center;gap:18px;padding:18px 22px 20px;border-radius:32px;font:500 30px/1.5 'Rdx'}
.q .ic{width:74px;height:74px;flex:none}
.tick{flex:none;width:74px;height:74px;border-radius:24px;background:#C6F36B;color:#04231C;display:grid;place-items:center;font:700 40px 'Rdx'}
.save{position:absolute;z-index:3;top:1310px;left:80px;right:80px;text-align:center;font:700 32px 'Rdx';color:#C6F36B}
/* 7 */
.rg{position:absolute;z-index:3;top:650px;left:50%;width:400px;height:400px;margin-left:-200px;border-radius:50%;background:conic-gradient(#C6F36B,#2DD4A8,#FDE68A,#C6F36B);box-shadow:0 0 120px rgba(198,243,107,.45)}
.rg div{position:absolute;inset:14px;border-radius:50%;overflow:hidden;background:#062F26}
.rg img{width:100%;height:100%;object-fit:cover;object-position:50% 20%}
.nm{position:absolute;z-index:3;top:1078px;left:0;right:0;text-align:center;font:700 74px/1.5 'Rdx'}
.ds{position:absolute;z-index:3;top:1204px;left:0;right:0;text-align:center;font:300 30px 'Rdx';color:rgba(255,255,255,.72)}
.ask{position:absolute;z-index:3;top:1262px;left:0;right:0;text-align:center;font:700 34px 'Rdx';color:#C6F36B}
.soc{position:absolute;z-index:3;top:1346px;left:0;right:0;display:flex;justify-content:center}
.soc>div{display:flex;gap:26px;align-items:center;padding:12px 30px 14px;border-radius:40px;background:#fff;color:#04231C;font:500 28px 'Rdx'}
'''
W=1080
def road(i):
    pts=[]
    for x in range(-30,1121,15):
        gx=x+i*W
        y=1150+150*math.sin(gx*2*math.pi/1500+.6)
        pts.append(f'{x},{y:.1f}')
    p=' '.join(pts)
    return (f'<svg class="road" width="1080" height="1920"><polyline points="{p}" fill="none" stroke="#000" stroke-width="112" opacity=".28"/>'
            f'<polyline points="{p}" fill="none" stroke="#C6F36B" stroke-width="7" stroke-dasharray="42 34" stroke-dashoffset="{(i*1086)%76}" opacity=".32"/></svg>')
AU=[[('#10B981',-220,100,640,.45),('#C6F36B',720,820,520,.22),('#0EA5A4',-100,1450,520,.3)],
    [('#0EA5A4',620,80,620,.4),('#10B981',-260,900,620,.35),('#FDE68A',700,1520,420,.14)],
    [('#C6F36B',-240,160,520,.2),('#10B981',640,760,660,.4),('#0EA5A4',-160,1500,480,.3)],
    [('#10B981',580,140,620,.4),('#0EA5A4',-260,950,640,.38),('#C6F36B',700,1500,420,.14)],
    [('#0EA5A4',-200,100,620,.4),('#C6F36B',700,520,440,.16),('#10B981',-100,1500,480,.3)],
    [('#10B981',620,100,520,.34),('#0EA5A4',-260,760,660,.4),('#FDE68A',620,1450,420,.12)],
    [('#10B981',220,520,660,.45),('#0EA5A4',-260,1200,520,.3),('#C6F36B',700,100,420,.16)]]
def slide(i,body,handles=True):
    au=''.join(f'<i class="au" style="background:{c};left:{x}px;top:{y}px;width:{s}px;height:{s}px;opacity:{o}"></i>' for c,x,y,s,o in AU[i])
    pg=f'<div class="pg">{i+1}/7</div>' if i else ''
    h='' if handles else ' data-handles="off"'
    return f'<section class="slide"{h}>{au}{road(i)}<div class="tag">خدمات · أبشر</div>{pg}{body}</section>'
def ic(n): return f'<img class="ic" src="assets/{n}.webp" alt="">'
def fl(n,t,l,s,r): return f'<img class="ic fl" src="assets/{n}.webp" alt="" style="top:{t}px;left:{l}px;width:{s}px;transform:rotate({r}deg)">'
S=[]
S.append(slide(0,'<h1>ضيّعت رخصتك؟<br><em>بلّغ من جوالك</em></h1><div class="hero"><div></div></div>'
+fl('idcard',655,64,220,-12)+fl('mobile',1120,90,170,10)+
'<div class="badge"><i>8</i>خدمات جديدة</div><div class="chip"><span>أطلقها الأمن العام في 21 ديسمبر</span></div><div class="swipe">اسحب ←</div><div class="hbar">{{HANDLES}}</div>'))
S.append(slide(1,f'''<h2>للأفراد<br><em>خمس خدمات</em></h2>
<div class="z bento">
<div class="glass tile hot">{ic("idcard")}<b>فقدان رخصة القيادة</b></div>
<div class="glass tile hot">{ic("car")}<b>فقدان رخصة السير</b></div>
<div class="glass tile">{ic("num")}<b>طلب لوحة مركبة</b></div>
<div class="glass tile">{ic("search")}<b>تقرير «موجز»</b></div>
<div class="glass tile w">{ic("print")}<b>طباعة «مشهد عام»</b></div></div>
<div class="cap" style="top:1306px"><div class="sm">عبر أبشر أفراد · بدون مراجعة المقار الأمنية</div></div>'''))
S.append(slide(2,f'''<h2>ولأصحاب<br><em>الأعمال ثلاث</em></h2>
<div class="z rows"><div class="glass row">{ic("key")}<div><b>صلاحيات المركبات</b><small>تسجيلها ونقل ملكيتها إلكترونياً</small></div></div>
<div class="glass row">{ic("people")}<div><b>إضافة مفوّض</b><small>لبيع المركبات وشرائها</small></div></div>
<div class="glass row">{ic("target")}<div><b>أندية الرماية</b><small>خدماتها عبر أبشر أعمال</small></div></div></div>
<div class="cap" style="top:1262px"><div class="big">كلها عبر <b>أبشر أعمال</b></div></div>'''))
S.append(slide(3,f'''<h2>ضاعت رخصتك؟<br><em>سوّ كذا</em></h2>
<div class="z rows steps"><div class="glass row"><span class="num">1</span><div><b>ادخل أبشر أفراد</b></div></div>
<div class="glass row"><span class="num">2</span><div><b>دوّر «الإبلاغ عن فقدان رخصة»</b></div></div>
<div class="glass row"><span class="num">3</span><div><b>قدّم البلاغ واحفظ رقمه</b></div></div>
<div class="glass row"><span class="num">4</span><div><b>اطلب بدل الفاقد حسب الشروط</b></div></div></div>
<div class="cap" style="top:1248px"><div class="big">لا تأجّل البلاغ <b>يوم ما تكتشف</b></div><div class="sm">أسماء القوائم قد تختلف · الرسوم والشروط حسب أبشر</div></div>'''))
S.append(slide(4,f'''<h2>بتشتري مستعملة؟<br><em>شوف «موجز» أول</em></h2>
<div class="z ph"><div></div></div>
<div class="z q"><div class="glass">{ic("warn")}<span>الحوادث المسجلة</span></div><div class="glass">{ic("num")}<span>قراءات العداد</span></div>
<div class="glass">{ic("tools")}<span>الصيانة والفحص</span></div><div class="glass">{ic("people")}<span>الملاك السابقين</span></div></div>
<div class="cap" style="top:1226px"><div class="big">ما يغني عن <b>فحص السيارة</b></div><div class="sm">محتوى التقرير حسب مواقع متخصصة · برسوم</div></div>'''))
S.append(slide(5,'''<h2>قبل تدفع<br><em>العربون</em></h2>
<div class="z rows" style="gap:18px;top:660px"><div class="glass row"><span class="tick">✓</span><div><b>اطلب تقرير «موجز»</b></div></div>
<div class="glass row"><span class="tick">✓</span><div><b>قارن العداد بالتقرير</b></div></div>
<div class="glass row"><span class="tick">✓</span><div><b>افحصها عند مختص</b></div></div>
<div class="glass row"><span class="tick">✓</span><div><b>انقل الملكية رسمياً عبر أبشر</b></div></div></div>
<div class="save">🔖 احفظها قبل ما تشتري سيارة</div>'''))
S.append(slide(6,'''<h2 style="text-align:center">مرة ضيّعت<br><em>رخصتك؟</em></h2>
<div class="rg"><div><img src="{{AVATAR}}" alt=""></div></div>
<div class="nm">علي التميمي</div><div class="ds">كل يوم جديد التقنية يوصلك</div>
<div class="ask">احكِ لنا وش صار 👇</div><div class="soc"><div>{{HANDLES}}</div></div>''',handles=False))
open(OUT,'w').write(f'<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(S)}</body></html>')
