import sys, os
OUT=sys.argv[1]
AR='U+0600-06FF,U+0750-077F,U+08A0-08FF,U+FB50-FDFF,U+FE70-FEFF,U+200C-200F'
LA='U+0000-00FF,U+2000-206F,U+2190-21FF'
faces=''.join(f"@font-face{{font-family:'Al';font-weight:{w};src:url(assets/almarai-{s}-{w}-normal.woff2) format('woff2');unicode-range:{r}}}"
  for w in (400,700,800) for s,r in (('arabic',AR),('latin',LA)) if os.path.exists(os.path.join(os.path.dirname(OUT),f'assets/almarai-{s}-{w}-normal.woff2')))
CSS=faces+'''
*{margin:0;padding:0;box-sizing:border-box}
body{background:#000;font-family:'Al',sans-serif}
.slide{width:1080px;height:1920px;position:relative;overflow:hidden;direction:rtl;color:#111114;background:#FFD21F}
.ring{position:absolute;border-radius:50%;border:70px solid rgba(255,255,255,.22);z-index:0}
.tag{position:absolute;top:248px;right:80px;z-index:5;padding:13px 30px;border-radius:50px;background:#111114;color:#FFD21F;font:800 29px 'Al'}
.pg{position:absolute;top:258px;left:80px;z-index:5;direction:ltr;font:800 30px 'Al'}
h1,h2{position:absolute;z-index:3;right:80px;left:60px;top:352px}
h1{font:800 104px/1.36 'Al'}
h2{font:800 100px/1.36 'Al'}
h1 em,h2 em{font-style:normal;display:inline-block;background:#111114;color:#FFD21F;padding:0 26px;border-radius:24px}
.z{position:absolute;z-index:3;left:80px;right:80px}
/* بطاقات بشكل شريحة: ركن مقصوص */
.simc{background:#fff;clip-path:polygon(0 70px,70px 0,100% 0,100% 100%,0 100%);border-radius:34px}
.sh{filter:drop-shadow(0 26px 30px rgba(120,80,0,.35))}
.ic{display:block;filter:drop-shadow(0 14px 18px rgba(80,50,0,.3))}
.rows{top:690px;display:flex;flex-direction:column;gap:22px}
.row{display:flex;align-items:center;gap:30px;padding:28px 36px 28px 70px}
.row .ic{width:112px;height:112px;flex:none}
.row b{display:block;font:800 39px/1.55 'Al'}
.row small{display:block;font:700 29px/1.6 'Al';color:#5B5B66}
.tight .row{padding-top:18px;padding-bottom:18px}
.num{flex:none;width:86px;height:86px;border-radius:26px;background:#111114;color:#FFD21F;display:grid;place-items:center;font:800 46px 'Al'}
.cap{position:absolute;z-index:3;left:80px;right:80px;text-align:center}
.big{font:800 43px/1.6 'Al'}
.sm{font:700 29px/1.75 'Al';color:#33290A}
.photo{position:absolute;z-index:2;left:200px;right:80px;top:712px;height:540px;border-radius:56px;background:url(assets/locked.jpg) 50% 52%/cover;box-shadow:0 36px 70px rgba(120,80,0,.4)}
.sim{position:absolute;z-index:4;width:300px;height:390px;transform:rotate(-11deg)}
.sim .b{position:absolute;inset:0;background:#111114;clip-path:polygon(0 86px,86px 0,100% 0,100% 100%,0 100%);border-radius:36px}
.chip{position:absolute;left:52px;top:118px;width:196px;height:188px;border-radius:30px;background:linear-gradient(140deg,#FFE7A0,#D9A514 55%,#FFE08A);border:5px solid #8A6500}
.chip i{position:absolute;background:#8A6500}
.note{position:absolute;z-index:4;top:1290px;left:0;right:0;text-align:center}
.note span{display:inline-block;padding:11px 38px;border-radius:50px;background:#111114;color:#fff;font:800 33px 'Al'}
.fl{position:absolute;z-index:5}
.swipe{position:absolute;z-index:5;top:1406px;left:80px;padding:12px 30px;border-radius:40px;background:#111114;color:#fff;font:800 27px 'Al'}
.hbar{position:absolute;z-index:5;top:1406px;right:80px;display:flex;gap:26px;align-items:center;padding:12px 28px;border-radius:40px;background:#111114;color:#fff;font:700 25px 'Al'}
.warn{top:672px;background:#111114;color:#fff;border-radius:44px;padding:30px 36px;text-align:center;box-shadow:0 30px 60px rgba(120,80,0,.4)}
.warn .x{font:800 58px/1.5 'Al';color:#FF6B5E}
.warn .y{font:700 33px/1.7 'Al'}
.tips{top:928px;display:flex;flex-direction:column;gap:18px}
.tips .row{padding-top:22px;padding-bottom:22px}
.tips .row b{font-size:34px}
.path{top:680px;padding:28px 36px 30px;text-align:center}
.path .h{display:inline-block;font:800 29px 'Al';padding:6px 34px;border-radius:40px;background:#111114;color:#FFD21F}
.step{margin-top:10px;padding:8px;border-radius:26px;background:#FFF1BF;font:800 38px/1.55 'Al'}
.step.win{background:#111114;color:#FFD21F}
.down{font:800 26px/.8 'Al';margin-top:10px;color:#B98900}
.rg{position:absolute;z-index:3;top:682px;left:50%;width:372px;height:372px;margin-left:-186px;border-radius:50%;background:#111114;box-shadow:0 30px 60px rgba(120,80,0,.4)}
.rg div{position:absolute;inset:16px;border-radius:50%;overflow:hidden;background:#fff}
.rg img{width:100%;height:100%;object-fit:cover;object-position:50% 20%}
.nm{position:absolute;z-index:3;top:1076px;left:0;right:0;text-align:center;font:800 66px/1.45 'Al'}
.ds{position:absolute;z-index:3;top:1180px;left:0;right:0;text-align:center;font:700 30px/1.7 'Al'}
.ask{position:absolute;z-index:3;top:1244px;left:0;right:0;text-align:center;font:800 38px/1.7 'Al'}
.soc{position:absolute;z-index:3;top:1332px;left:0;right:0;display:flex;justify-content:center}
.soc>div{display:flex;gap:26px;align-items:center;padding:14px 32px;border-radius:40px;background:#111114;color:#fff;font:700 27px 'Al'}
'''
RG=[[(-330,1100,760),(700,-200,620)],[(720,900,700),(-300,-100,560)],[(-360,500,720),(640,1360,640)],[(700,200,640),(-300,1300,700)],[(-320,900,700),(720,1400,560)],[(660,-160,640),(-340,1240,700)],[(180,560,720),(-300,1500,600)]]
def slide(i,body,handles=True):
    r=''.join(f'<i class="ring" style="left:{x}px;top:{y}px;width:{s}px;height:{s}px"></i>' for x,y,s in RG[i])
    pg=f'<div class="pg">{i+1}/7</div>'
    h='' if handles else ' data-handles="off"'
    return f'<section class="slide"{h}>{r}<div class="tag">تقنية · قفل الشريحة</div>{pg}{body}</section>'
def ic(n): return f'<img class="ic" src="assets/{n}.webp" alt="">'
def row(lead,b,s=''):
    return f'<div class="sh"><div class="simc row">{lead}<div><b>{b}</b>'+(f'<small>{s}</small>' if s else '')+'</div></div></div>'
def num(n,b,s=''): return row(f'<span class="num">{n}</span>',b,s)
def sim(l,t,sc=1):
    return (f'<div class="sim sh" style="left:{l}px;top:{t}px;zoom:{sc}"><div class="b"></div><div class="chip">'
      '<i style="left:0;right:0;top:58px;height:5px"></i><i style="left:0;right:0;top:120px;height:5px"></i>'
      '<i style="top:0;bottom:0;left:60px;width:5px"></i><i style="top:0;bottom:0;right:60px;width:5px"></i></div></div>')
def path(h,steps):
    body='<div class="down">↓</div>'.join(f'<div class="step{" win" if k==len(steps)-1 else ""}">{s}</div>' for k,s in enumerate(steps))
    return f'<div class="z sh" style="top:680px"><div class="simc path" style="position:static"><span class="h">{h}</span>{body}</div></div>'
L=lambda t:f'<span dir="ltr">{t}</span>'
S=[]
S.append(slide(0,'<h1>جوالك مقفل..<br><em>وشريحتك؟</em></h1><div class="photo"></div>'+sim(80,896)+
'<img class="ic fl" src="assets/unlock.webp" alt="" style="left:318px;top:1090px;width:150px;transform:rotate(10deg)">'
'<div class="note"><span>تقفلها في دقيقة</span></div><div class="swipe">اسحب ←</div><div class="hbar">{{HANDLES}}</div>'))
S.append(slide(1,f'''<h2>السارق ما يحتاج<br><em>يفتح جوالك</em></h2>
<div class="z rows">{row(ic("thief"),"يطلّع الشريحة","من جوالك المقفل")}{row(ic("mobile"),"يحطها في جوال ثاني","لو ما عليها رمز")}{row(ic("sms"),"توصله رموز التحقق","الرسائل اللي تجي على رقمك")}</div>
<div class="cap" style="top:1286px"><div class="big">رمز الشريحة يوقف هذا</div></div>'''))
S.append(slide(2,f'''<h2>قبل ما تبدأ<br><em>لا تخمّن!</em></h2>
<div class="z warn"><div class="x">3 محاولات غلط</div><div class="y">تنقفل الشريحة وتحتاج رمز {L("PUK")}</div></div>
<div class="z rows tips">{num(1,"اسأل مشغلك عن الرمز الحالي")}{num(2,"غيّره لرمز ما تنساه")}{num(3,"بيطلبه بعد كل إعادة تشغيل")}</div>'''))
S.append(slide(3,f'''<h2>اقفلها<br><em>على آيفون</em></h2>
{path("افتح كذا",["الإعدادات","خلوي (شبكة الجوال)",L("SIM PIN"),"فعّله وأدخل الرمز"])}
<div class="cap" style="top:1300px"><div class="sm">تشتغل مع {L("eSIM")} بعد · أسماء القوائم قد تختلف</div></div>'''))
S.append(slide(4,f'''<h2>اقفلها<br><em>على سامسونج</em></h2>
{path("افتح كذا",["الإعدادات","الأمان والخصوصية","إعدادات أمان أخرى","قفل بطاقة "+L("SIM")])}
<div class="cap" style="top:1300px"><div class="sm">جهازك غير؟ ابحث «قفل {L("SIM")}» في الإعدادات</div></div>'''))
S.append(slide(5,f'''<h2>انسرق الجوال؟<br><em>بالترتيب</em></h2>
<div class="z rows tight" style="gap:14px;top:664px">{num(1,"أوقف الشريحة","كلّم مشغلك")}{num(2,"فعّل «وضع الفقدان»","من جهاز ثاني")}{num(3,"كلّم بنكك","أوقف التطبيق والبطاقات")}{num(4,"بلّغ الشرطة")}</div>
<div class="cap" style="top:1330px"><div class="sm">🔖 احفظها، وقتها ما بتلقى وقت تبحث</div></div>'''))
S.append(slide(6,'''<h2 style="text-align:center;left:80px">كنت تدري<br><em>عن هالرمز؟</em></h2>
<div class="rg"><div><img src="{{AVATAR}}" alt=""></div></div>
<div class="nm">علي التميمي</div><div class="ds">تابعني لأشياء تقنية تحميك</div>
<div class="ask">أرسلها لأهلك، وقل لنا 👇</div><div class="soc"><div>{{HANDLES}}</div></div>''',handles=False))
open(OUT,'w').write(f'<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(S)}</body></html>')
