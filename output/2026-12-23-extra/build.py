import sys, math
OUT=sys.argv[1]
faces=''.join(f"@font-face{{font-family:'Alx';font-weight:{w};src:url(assets/alexandria-{s}-{w}-normal.woff2) format('woff2');unicode-range:{r}}}"
  for w in (400,600,800,900) for s,r in (('arabic','U+0600-06FF,U+0750-077F,U+08A0-08FF,U+FB50-FDFF,U+FE70-FEFF,U+200C-200F'),('latin','U+0000-00FF,U+2000-206F,U+2190-21FF')))
CSS=faces+'''
*{margin:0;padding:0;box-sizing:border-box}
body{background:#000;font-family:'Alx',sans-serif}
.slide{width:1080px;height:1920px;position:relative;overflow:hidden;direction:rtl;color:#fff;background:#07071A}
.au{position:absolute;border-radius:50%;filter:blur(90px);z-index:0}
.grain{position:absolute;inset:0;z-index:0;background-image:linear-gradient(rgba(255,255,255,.045) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.045) 1px,transparent 1px);background-size:90px 90px;-webkit-mask-image:linear-gradient(180deg,#000,transparent 75%)}
.wave{position:absolute;left:0;top:0;z-index:1}
.en{font-family:'Alx';direction:ltr;unicode-bidi:isolate}
.tag{position:absolute;top:248px;right:80px;z-index:5;display:flex;align-items:center;gap:14px;padding:10px 26px 12px;border-radius:50px;background:rgba(255,255,255,.09);border:2px solid rgba(255,255,255,.18);font:600 28px 'Alx'}
.tag img{width:40px;height:40px}
.pg{position:absolute;top:262px;left:80px;z-index:5;font:600 28px 'Alx';direction:ltr;color:rgba(255,255,255,.55)}
h2{position:absolute;top:350px;right:80px;left:80px;z-index:3;font:900 100px/1.34 'Alx'}
.gr{background:linear-gradient(95deg,#FF6FB0,#B47CFF 45%,#5EA8FF 80%,#5EE7FF);-webkit-background-clip:text;background-clip:text;color:transparent;display:inline-block;padding:0 0 36px;margin-bottom:-22px}
.glass{background:linear-gradient(160deg,rgba(255,255,255,.13),rgba(255,255,255,.045));border:2px solid rgba(255,255,255,.17);border-radius:44px;backdrop-filter:blur(26px);box-shadow:0 30px 60px rgba(0,0,0,.35),inset 0 1px 0 rgba(255,255,255,.18)}
.z{position:absolute;z-index:3;left:80px;right:80px}
.ic{display:block;filter:drop-shadow(0 18px 24px rgba(0,0,0,.45))}
.cap{position:absolute;z-index:3;left:80px;right:80px;top:1218px;text-align:center}
.big{font:800 44px/1.55 'Alx'}
.sm{font:400 28px/1.7 'Alx';color:rgba(255,255,255,.62);margin-top:8px}
/* cover */
h1{position:absolute;top:340px;right:80px;left:50px;z-index:3;font:900 90px/1.5 'Alx'}
.hero{position:absolute;z-index:2;left:80px;right:80px;top:740px;height:545px;border-radius:64px;overflow:hidden;border:3px solid rgba(255,255,255,.22);box-shadow:0 0 120px rgba(155,92,255,.45)}
.hero .p{position:absolute;inset:0;background:url(assets/buds.jpg) 50% 62%/cover}
.hero .s{position:absolute;inset:0;background:linear-gradient(180deg,rgba(7,7,26,.25),rgba(7,7,26,0) 45%,rgba(7,7,26,.55))}
.fl{position:absolute;z-index:4}
.chip{position:absolute;z-index:4;top:1316px;left:0;right:0;text-align:center}
.chip span{display:inline-block;padding:10px 34px 12px;border-radius:50px;background:#fff;color:#0B0B22;font:800 32px 'Alx'}
.swipe{position:absolute;z-index:5;top:1406px;left:80px;padding:12px 28px;border-radius:40px;background:rgba(255,255,255,.12);border:2px solid rgba(255,255,255,.2);font:600 26px 'Alx'}
.hbar{position:absolute;z-index:5;top:1406px;right:80px;display:flex;gap:26px;align-items:center;padding:12px 28px;border-radius:40px;background:rgba(255,255,255,.12);border:2px solid rgba(255,255,255,.2);font:600 26px 'Alx'}
/* 2 */
.ba{display:flex;gap:24px;top:660px;height:530px}
.ba>div{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:22px;text-align:center;padding:24px}
.ba .ic{width:200px;height:200px}
.ba .k{font:600 30px 'Alx';padding:6px 30px 8px;border-radius:30px;background:rgba(255,255,255,.12)}
.ba .t{font:800 46px/1.5 'Alx'}
.ba .old{opacity:.62}
.ba .new{border-color:#B47CFF;box-shadow:0 0 90px rgba(155,92,255,.45),inset 0 1px 0 rgba(255,255,255,.25)}
.ba .new .k{background:linear-gradient(95deg,#FF6FB0,#8A6BFF)}
/* 3 */
.say{top:640px;padding:30px 40px 34px;text-align:center}
.say .h{display:inline-block;font:800 30px 'Alx';padding:6px 30px 8px;border-radius:30px;background:linear-gradient(95deg,#FF6FB0,#8A6BFF)}
.say p{font:800 40px/1.7 'Alx';margin-top:14px}
.tl{top:985px;display:flex;align-items:stretch;gap:14px}
.tl>div{flex:1;display:flex;flex-direction:column;align-items:center;gap:12px;padding:24px 8px 26px;border-radius:36px;text-align:center}
.tl .ic{width:116px;height:116px}
.tl b{font:600 28px/1.55 'Alx'}
/* rows */
.rows{top:650px;display:flex;flex-direction:column;gap:22px}
.row{display:flex;align-items:center;gap:30px;padding:24px 34px;border-radius:38px}
.row .ic{width:118px;height:118px;flex:none}
.row b{display:block;font:800 39px/1.55 'Alx'}
.row small{display:block;font:400 28px/1.6 'Alx';color:rgba(255,255,255,.65)}
.steps .row{padding:11px 30px;gap:26px}.steps .num{width:74px;height:74px}
.num{flex:none;width:84px;height:84px;border-radius:28px;display:grid;place-items:center;font:900 40px 'Alx';background:linear-gradient(135deg,#FF6FB0,#8A6BFF 60%,#5EA8FF)}
.steps b{font-size:37px}
.ck .row{padding:30px 34px}
.tick{flex:none;width:74px;height:74px;border-radius:24px;border:4px solid #8AF0C4;color:#8AF0C4;display:grid;place-items:center;font:900 38px 'Alx'}
.save{position:absolute;z-index:3;top:1322px;left:80px;right:80px;text-align:center;font:800 32px 'Alx';color:#FFB3D4}
/* 7 */
.rg{position:absolute;z-index:3;top:650px;left:50%;width:400px;height:400px;margin-left:-200px;border-radius:50%;background:conic-gradient(#FF6FB0,#8A6BFF,#5EE7FF,#FF6FB0);box-shadow:0 0 120px rgba(155,92,255,.6)}
.rg div{position:absolute;inset:14px;border-radius:50%;overflow:hidden;background:#12122E}
.rg img{width:100%;height:100%;object-fit:cover;object-position:50% 20%}
.nm{position:absolute;z-index:3;top:1080px;left:0;right:0;text-align:center;font:900 76px/1.5 'Alx'}
.ds{position:absolute;z-index:3;top:1208px;left:0;right:0;text-align:center;font:400 30px 'Alx';color:rgba(255,255,255,.7)}
.ask{position:absolute;z-index:3;top:1266px;left:0;right:0;text-align:center;font:800 36px 'Alx';color:#FFB3D4}
.soc{position:absolute;z-index:3;top:1346px;left:0;right:0;display:flex;justify-content:center}
.soc>div{display:flex;gap:26px;align-items:center;padding:12px 30px;border-radius:40px;background:#fff;color:#0B0B22;font:600 28px 'Alx'}
/* table */
.tbl{top:636px;padding:8px 30px}
.sub{display:flex;align-items:center;gap:22px;padding:8px 0 12px;border-bottom:2px solid rgba(255,255,255,.1)}
.sub:last-child{border:0}
.sub .ic{width:84px;height:84px;flex:none}
.nmx{flex:1}.nmx b{display:block;font:800 34px/1.5 'Alx'}.nmx small{display:block;font:400 25px/1.6 'Alx';color:rgba(255,255,255,.62)}
.pr{font:900 50px 'Alx';display:flex;align-items:baseline;gap:8px}.pr i{font:400 24px 'Alx';font-style:normal;color:rgba(255,255,255,.6)}
.sub.hot small{color:#FF8FC0;font-weight:600}.sub.hot .pr{color:#FF8FC0}
.tot{top:1146px;display:flex;align-items:center;gap:24px;padding:16px 34px 18px;border-color:#B47CFF;box-shadow:0 0 90px rgba(155,92,255,.45)}
.tot .ic{width:110px;height:110px;flex:none}
.tot small{display:block;font:600 28px 'Alx';color:rgba(255,255,255,.75)}
.tot b{display:block;font:900 56px/1.45 'Alx'}
'''
W=1080
def wave(i):
    # موجة صوت متصلة عبر الشرائح السبع
    paths=''
    for k,(amp,per,ph,col,op,sw) in enumerate([(120,900,0,'url(#g)',.85,7),(80,620,1.7,'#5EE7FF',.35,4),(150,1300,3.1,'#FF6FB0',.28,3)]):
        pts=[]
        for x in range(-20,1101,12):
            gx=x+i*W
            y=1010+amp*math.sin(gx*2*math.pi/per+ph)*(0.65+0.35*math.sin(gx/410))
            pts.append(f'{x},{y:.1f}')
        paths+=f'<polyline points="{" ".join(pts)}" fill="none" stroke="{col}" stroke-width="{sw}" opacity="{op}" stroke-linecap="round"/>'
    return f'<svg class="wave" width="1080" height="1920"><defs><linearGradient id="g" x1="0" y1="0" x2="1080" y2="0" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#8A6BFF"/><stop offset=".5" stop-color="#FF6FB0"/><stop offset="1" stop-color="#8A6BFF"/></linearGradient></defs>{paths}</svg>'
AU=[[('#4F5BFF',-200,120,620,.55),('#C04CFF',640,900,640,.40),('#FF4F93',-150,1420,520,.28)],
    [('#8A4CFF',600,80,620,.45),('#2E7BFF',-240,900,620,.40),('#FF4F93',650,1500,460,.22)],
    [('#FF4F93',-220,180,560,.32),('#4F5BFF',640,780,640,.45),('#27C7FF',-160,1520,480,.22)],
    [('#2E7BFF',580,140,620,.45),('#8A4CFF',-260,950,640,.40),('#27C7FF',700,1480,420,.2)],
    [('#C04CFF',-200,100,620,.42),('#2E7BFF',660,980,600,.40),('#FF4F93',-100,1540,420,.2)],
    [('#27C7FF',620,100,520,.28),('#8A4CFF',-260,760,660,.45),('#FF4F93',620,1420,500,.22)],
    [('#2E7BFF',-200,240,560,.38),('#FF4F93',620,900,560,.30),('#27C7FF',-100,1540,420,.18)],
    [('#8A4CFF',220,520,660,.55),('#2E7BFF',-260,1200,520,.35),('#FF4F93',660,140,460,.28)]]
def slide(i,body,cls='',handles=True):
    au=''.join(f'<i class="au" style="background:{c};left:{x}px;top:{y}px;width:{s}px;height:{s}px;opacity:{o}"></i>' for c,x,y,s,o in AU[i])
    pg=f'<div class="pg">{i+1}/8</div>' if i else ''
    tag='<div class="tag"><img src="assets/gemini-color.svg" alt=""><span class="en">Gemini · Live</span></div>'
    h='' if handles else ' data-handles="off"'
    return f'<section class="slide {cls}"{h}>{au}<div class="grain"></div>{wave(i)}{tag}{pg}{body}</section>'
def ic(n,extra=''): return f'<img class="ic" src="assets/{n}.webp" alt="" {extra}>'
def fl(n,t,l,s,r): return f'<img class="ic fl" src="assets/{n}.webp" alt="" style="top:{t}px;left:{l}px;width:{s}px;transform:rotate({r}deg)">'
S=[]
S.append(slide(0,'''<h1>اقفل المكالمة…<br><span class="gr">وهو يكمّل شغلك!</span></h1>
<div class="hero"><div class="p"></div><div class="s"></div></div>'''
+fl('phone',700,56,170,-14)+fl('check',720,850,170,12)+fl('mail',1150,66,160,-8)+fl('cal',1140,860,160,10)+
'''<div class="chip"><span>تحديث مجاني · ديسمبر 2026</span></div>
<div class="swipe">اسحب ←</div><div class="hbar">{{HANDLES}}</div>''','s1'))
S.append(slide(1,f'''<h2>وش<br><span class="gr">اللي تغيّر؟</span></h2>
<div class="z ba"><div class="glass old">{ic("mic")}<span class="k">قبل</span><span class="t">تسأله<br>فيجاوبك</span></div>
<div class="glass new">{ic("check")}<span class="k">الحين</span><span class="t">تطلب منه<br>فينفّذ</span></div></div>
<div class="cap"><div class="big">ويرسل لك <span class="gr">إشعار</span> لما يخلص</div><div class="sm">أعلنته جوجل على مدونتها الرسمية</div></div>'''))
S.append(slide(2,f'''<h2>فلوسك تنسحب<br><span class="gr">وأنت ما تحس؟</span></h2>
<div class="z glass say"><span class="h">قلها كذا</span><p>«دوّر في إيميلي على كل اشتراكاتي المدفوعة، رتّبها بجدول، وحط لي تنبيه قبل كل تجديد»</p></div>
<div class="z tl" style="top:1040px"><div class="glass">{ic("mail")}<b>يفتّش<br>الفواتير</b></div><div class="glass">{ic("chart")}<b>يرتّبها<br>بجدول</b></div><div class="glass">{ic("bell")}<b>ينبّهك<br>قبل السحب</b></div></div>
<div class="cap" style="top:1328px"><div class="sm" style="margin:0">مثال توضيحي · يحتاج ربط <span class="en">Gmail</span> والتقويم</div></div>'''))
def sub(n,t,d,p,hot=''):
    return f'<div class="sub {hot}">{ic(n)}<div class="nmx"><b>{t}</b><small>{d}</small></div><span class="pr">{p}<i>ريال</i></span></div>'
S.append(slide(3,f'''<h2>وهذي<br><span class="gr">النتيجة</span></h2>
<div class="z glass tbl">{sub("gym","نادي رياضي","أغلى اشتراك.. تحتاجه؟","199","hot")}{sub("film","منصة مشاهدة","يتجدد بعد 3 أيام","45")}{sub("music","تطبيق موسيقى","يتجدد بعد 9 أيام","22")}{sub("cloud","تخزين سحابي","يتجدد بعد 20 يوم","12")}</div>
<div class="z glass tot">{ic("money")}<div><small>278 ريال بالشهر، يعني</small><b><span class="gr">3,336 ريال بالسنة</span></b></div></div>
<div class="cap" style="top:1348px"><div class="sm" style="margin:0">أرقام افتراضية · يطلع اللي له فواتير في إيميلك فقط</div></div>'''))
S.append(slide(4,f'''<h2>لا تخاف:<br><span class="gr">القرار لك</span></h2>
<div class="z rows"><div class="glass row">{ic("lock")}<div><b>يستأذنك أول</b><small>قبل إرسال إيميل أو تعديل موعد أو شراء</small></div></div>
<div class="glass row">{ic("search")}<div><b>تتابع شغله</b><small>من صفحة <span class="en">Activity</span></small></div></div>
<div class="glass row">{ic("hand")}<div><b>تستلم عنه</b><small>تقدر تتحكم بالشاشة بنفسك</small></div></div></div>
<div class="cap" style="top:1250px"><div class="big">ما يخلّص المهم <span class="gr">بدون موافقتك</span></div></div>'''))
S.append(slide(5,f'''<h2>شغّلها<br><span class="gr">بأربع خطوات</span></h2>
<div class="z rows steps" style="gap:18px;top:655px"><div class="glass row"><span class="num">1</span><div><b>حدّث تطبيق <span class="en">Gemini</span></b></div></div>
<div class="glass row"><span class="num">2</span><div><b>ابدأ محادثة <span class="en">Live</span></b></div></div>
<div class="glass row"><span class="num">3</span><div><b>اربط تطبيقاتك</b></div></div>
<div class="glass row"><span class="num">4</span><div><b>اطلب المهمة بصوتك</b></div></div></div>
<div class="cap" style="top:1222px"><div class="big">مجاني على <span class="gr">أندرويد وآيفون</span></div><div class="sm">أكثر من 70 لغة حيث <span class="en">Live</span> متاح · الطرح قد يختلف حسب بلدك</div></div>'''))
S.append(slide(6,'''<h2>احفظها<br><span class="gr">قبل ما تعتمد</span></h2>
<div class="z rows ck" style="top:662px;gap:18px"><div class="glass row"><span class="tick">✓</span><div><b>راجع التطبيقات المربوطة</b></div></div>
<div class="glass row"><span class="tick">✓</span><div><b>اقرأ الطلب قبل ما توافق</b></div></div>
<div class="glass row"><span class="tick">✓</span><div><b>تأكد من المواعيد بنفسك</b></div></div>
<div class="glass row"><span class="tick">✓</span><div><b>لا تعطيه بيانات حساسة</b></div></div></div>
<div class="save">🔖 احفظ المنشور وأرسله لصاحبك المشغول</div>'''))
S.append(slide(7,'''<h2 style="text-align:center">وش أول مهمة<br><span class="gr">بتعطيه إياها؟</span></h2>
<div class="rg"><div><img src="{{AVATAR}}" alt=""></div></div>
<div class="nm">علي التميمي</div><div class="ds">كل يوم جديد التقنية يوصلك</div>
<div class="ask">اكتبها في التعليقات 👇</div><div class="soc"><div>{{HANDLES}}</div></div>''',handles=False))
open(OUT,'w').write(f'<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(S)}</body></html>')
