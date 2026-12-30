import sys
OUT=sys.argv[1]
AR='U+0600-06FF,U+0750-077F,U+08A0-08FF,U+FB50-FDFF,U+FE70-FEFF,U+200C-200F'
LA='U+0000-00FF,U+2000-206F,U+2190-21FF'
faces=''.join(f"@font-face{{font-family:'Rb';font-weight:{w};src:url(assets/rubik-{s}-{w}-normal.woff2) format('woff2');unicode-range:{r}}}"
  for w in (500,800) for s,r in (('arabic',AR),('latin',LA)))
CSS=faces+'''
*{margin:0;padding:0;box-sizing:border-box}
body{background:#000;font-family:'Rb',sans-serif}
.slide{width:1080px;height:1920px;position:relative;overflow:hidden;direction:rtl;background:#FFF4EF;color:#2A0E12}
.slide.co{background:#FF5C6C;color:#fff}
.slide.co:before{content:"";position:absolute;inset:0;background:radial-gradient(900px 900px at 50% 46%,rgba(255,255,255,.18),transparent 70%)}
.tag{position:absolute;top:248px;right:80px;z-index:5;display:flex;gap:14px;align-items:center;padding:8px 28px 10px;border-radius:50px;background:#2A0E12;color:#fff;font:800 32px/1.4 'Rb'}
.tag img{width:40px;height:40px}
.pg{position:absolute;top:258px;left:80px;z-index:5;direction:ltr;font:800 32px 'Rb';color:#A06A70}
.co .pg{color:#fff}
h1,h2{position:absolute;z-index:3;right:80px;left:60px;top:346px;font:800 104px/1.3 'Rb'}
h2 em{font-style:normal;color:#E23C50}
.z{position:absolute;z-index:3;left:80px;right:80px}
.stack{display:flex;flex-direction:column;gap:20px}
.ic{display:block;flex:none;width:104px;height:104px}
.card{display:flex;align-items:center;gap:28px;padding:10px 30px 14px;border-radius:36px;background:#fff;box-shadow:0 16px 34px rgba(110,30,40,.12)}
.card b{display:block;font:800 46px/1.45 'Rb'}
.card span{display:block;font:500 34px/1.5 'Rb';color:#7A4C53}
.card .n{flex:none;width:96px;height:96px;border-radius:50%;background:#FF5C6C;color:#fff;font:800 52px/96px 'Rb';text-align:center}
.chat{position:absolute;z-index:3;left:80px;right:80px;border-radius:44px;background:#EFE7DE;padding:34px 34px 26px;box-shadow:0 30px 60px rgba(90,10,25,.3)}
.bub{margin-left:auto;width:max-content;max-width:100%;border-radius:34px 34px 34px 8px;background:#D9FDD3;color:#111B21;padding:16px 36px 20px;font:800 50px/1.5 'Rb'}
.bub small{display:block;font:500 32px/1.5 'Rb';color:#4F6B57}
.lbl{margin-top:14px;text-align:center;font:500 27px/1.5 'Rb';color:#6E6259}
.send{display:flex;align-items:center;gap:22px;margin-top:18px}
.send .inp{flex:1;border-radius:60px;background:#fff;padding:18px 36px 22px;font:500 38px/1.5 'Rb';color:#111B21}
.send .btn{position:relative;flex:none;width:112px;height:112px;border-radius:50%;background:#1DAA61;display:flex;align-items:center;justify-content:center}
.send .btn:after{content:"";position:absolute;inset:-18px;border-radius:50%;border:8px solid #FF5C6C}
.send .btn svg{width:56px;height:56px;fill:#fff;transform:scaleX(-1)}
.photo{position:absolute;z-index:2;left:80px;right:80px;border-radius:40px;background-size:cover}
.pill{position:absolute;z-index:4;left:80px;right:80px;text-align:center}
.pill span{display:inline-block;padding:4px 40px 12px;border-radius:40px;background:#2A0E12;color:#fff;font:800 40px/1.6 'Rb'}
.use{display:flex;align-items:center;gap:26px;padding:20px 28px 24px;border-radius:36px;background:#fff;box-shadow:0 16px 34px rgba(110,30,40,.12)}
.use p{font:800 38px/1.5 'Rb';color:#E23C50}
.use q{display:block;margin-top:8px;border-radius:26px 26px 26px 6px;background:#D9FDD3;color:#111B21;padding:8px 24px 12px;font:500 36px/1.5 'Rb';quotes:none}
.use q b{font-weight:800}
.alarm{position:absolute;z-index:2;left:80px;width:330px;height:330px;border-radius:50%;background:url(assets/alarm.jpg) 50% 50%/175% no-repeat;border:12px solid #fff;box-shadow:0 20px 40px rgba(110,30,40,.18)}
.range{position:absolute;z-index:3;right:80px;width:520px}
.range b{display:block;font:800 76px/1.35 'Rb'}
.range span{display:block;font:500 36px/1.5 'Rb';color:#7A4C53}
.chk{display:flex;align-items:center;gap:24px;padding:8px 28px 12px;border-radius:30px;background:#fff;box-shadow:0 10px 24px rgba(110,30,40,.1);font:800 40px/1.5 'Rb'}
.chk img{width:62px;height:62px}
.fl{position:absolute;z-index:4;filter:drop-shadow(0 22px 24px rgba(90,5,25,.35))}
.swipe{position:absolute;z-index:5;top:1406px;left:80px;padding:4px 30px 8px;border-radius:40px;background:#fff;color:#2A0E12;font:800 30px/1.6 'Rb'}
.hbar{position:absolute;z-index:5;top:1406px;right:80px;display:flex;gap:26px;align-items:center;padding:10px 28px;border-radius:40px;background:#2A0E12;color:#fff;font:500 27px 'Rb';direction:ltr}
.rg{position:absolute;z-index:3;top:666px;left:50%;width:380px;height:380px;margin-left:-190px;border-radius:50%;background:#fff}
.rg div{position:absolute;inset:14px;border-radius:50%;overflow:hidden;background:#2A0E12}
.rg img{width:100%;height:100%;object-fit:cover;object-position:50% 20%}
.nm{position:absolute;z-index:3;top:1060px;left:0;right:0;text-align:center;font:800 74px/1.45 'Rb'}
.ds{position:absolute;z-index:3;top:1170px;left:0;right:0;text-align:center;font:500 36px/1.6 'Rb'}
.ask{position:absolute;z-index:3;top:1234px;left:0;right:0;text-align:center;font:800 44px/1.6 'Rb';color:#2A0E12}
.soc{position:absolute;z-index:3;top:1332px;left:0;right:0;display:flex;justify-content:center}
.soc>div{display:flex;gap:26px;align-items:center;padding:12px 32px;border-radius:40px;background:#fff;color:#2A0E12;font:500 29px 'Rb';direction:ltr}
'''
ARROW='<svg viewBox="0 0 24 24"><path d="M2 21l21-9L2 3v7l15 2-15 2z"/></svg>'
def slide(i,body,co=False,handles=True):
    h='' if handles else ' data-handles="off"'
    return f'<section class="slide{" co" if co else ""}"{h}><div class="tag"><img src="assets/whatsapp.svg" alt="">واتساب · جدولة الرسائل</div><div class="pg">{i+1}/7</div>{body}</section>'
def ic(n): return f'<img class="ic" src="assets/{n}.webp" alt="">'
def fl(n,t,l,s,r): return f'<img class="fl" src="assets/{n}.webp" alt="" style="top:{t}px;left:{l}px;width:{s}px;transform:rotate({r}deg)">'
def step(n,t,s): return f'<div class="card"><div class="n">{n}</div><div><b>{t}</b><span>{s}</span></div></div>'
def card(n,t,s): return f'<div class="card">{ic(n)}<div><b>{t}</b><span>{s}</span></div></div>'
def use(n,t,m): return f'<div class="use">{ic(n)}<div><p>{t}</p><q>{m}</q></div></div>'
def chk(t): return f'<div class="chk"><img src="assets/ok.webp" alt=""><span>{t}</span></div>'
S=[]
S.append(slide(0,'<h1 style="text-align:center;left:80px;font-size:118px">رسالتك تنرسل<br>وأنت نايم</h1>'
'<div class="chat" style="top:756px"><div class="bub">صباح الخير يا الغالي ☀️<small>⏰ مجدولة · 6:00 ص</small></div>'
'<div class="lbl">واجهة توضيحية</div></div>'
'<div class="pill" style="top:1170px"><span>واتساب صار يجدولها لك</span></div>'
+fl('zzz',928,70,220,-12)+fl('clock',650,850,170,14)+'<div class="swipe">اسحب ←</div><div class="hbar">{{HANDLES}}</div>',co=True))
S.append(slide(1,'<h2>تكتبها الحين<br><em>وتوصل بعدين</em></h2>'
'<div class="photo" style="top:668px;height:450px;background-image:url(assets/sleep.jpg);background-position:30% 45%"></div>'
'<div class="z stack" style="top:1146px">'+card('moon','حتى لو جوالك طافي','تنرسل بالوقت اللي اخترته')+'</div>'))
S.append(slide(2,'<h2>ثلاث خطوات<br><em>بس</em></h2><div class="z stack" style="top:662px;gap:16px">'
+step(1,'اكتب الرسالة','لا ترسلها')+step(2,'اضغط مطوّلاً','على زر الإرسال')+step(3,'اختر اليوم والوقت','وخلاص، انتهيت')+'</div>'
f'<div class="chat" style="top:1158px;padding:14px 40px 8px"><div class="send" style="margin-top:6px"><div class="inp">كل عام وأنت بخير 🎉</div><div class="btn">{ARROW}</div></div><div class="lbl" style="margin-top:8px">واجهة توضيحية</div></div>'))
S.append(slide(3,'<h2>وين<br><em>تفيدك؟</em></h2><div class="z stack" style="top:664px;gap:18px">'
+use('gift','تهنئة ما تنساها','<b>كل عام وأنت بخير</b> يا أبو فهد')
+use('elder','تذكير للوالد','يبه، موعدك اليوم <b>الساعة 5</b> 🌹')
+use('bag','رسالة دوام بوقتها','صباح الخير، <b>هذا الملف</b> 📎')
+'</div><div class="pill" style="top:1296px"><span>أمثلة توضيحية</span></div>'))
S.append(slide(4,'<h2>اعرف<br><em>حدودها</em></h2><div class="alarm" style="top:650px"></div>'
'<div class="range" style="top:688px"><b>10 دقائق<br>إلى 14 يوم</b><span>هذي أقل وأقصى مدة</span></div>'
'<div class="z stack" style="top:1014px;gap:16px">'
+'<div class="card" style="display:block"><b>✅ نص وصور وفيديو</b><span>في المحادثات الخاصة والقروبات</span></div>'
+'<div class="card" style="display:block"><b>❌ لا صوتيات ولا ملفات</b><span>ولا واتساب الأعمال ولا الويب</span></div>'
+'</div>'))
S.append(slide(5,'<h2>احفظها<br><em>قبل تحتاجها</em></h2><div class="z stack" style="top:656px;gap:14px">'
+chk('اضغط مطوّلاً على الإرسال')+chk('من 10 دقائق إلى 14 يوم')+chk('تنرسل ولو جوالك طافي')+chk('تلغيها من معلومات المحادثة')+chk('المستلم ما يدري إنها مجدولة')+chk('ما ظهرت؟ حدّث واتساب')
+'</div><div class="pill" style="top:1286px"><span>توصل للحسابات بالتدريج</span></div>'))
S.append(slide(6,'''<h2 style="text-align:center;left:80px">وش أول رسالة<br>بتجدولها؟</h2>
<div class="rg"><div><img src="{{AVATAR}}" alt=""></div></div>
<div class="nm">علي التميمي</div><div class="ds">تابعني لحيل توفر وقتك</div>
<div class="ask">اكتبها في التعليقات 👇</div><div class="soc"><div>{{HANDLES}}</div></div>''',co=True,handles=False))
open(OUT,'w').write(f'<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(S)}</body></html>')
