import sys
OUT=sys.argv[1]
AR='U+0600-06FF,U+0750-077F,U+08A0-08FF,U+FB50-FDFF,U+FE70-FEFF,U+200C-200F'
LA='U+0000-00FF,U+2000-206F,U+2190-21FF'
faces=''
for s,r in (('arabic',AR),('latin',LA)):
    faces+=f"@font-face{{font-family:'El';font-weight:700;src:url(assets/el-messiri-{s}-700-normal.woff2) format('woff2');unicode-range:{r}}}"
    for w in (500,700,800):
        faces+=f"@font-face{{font-family:'Md';font-weight:{w};src:url(assets/mada-{s}-{w}-normal.woff2) format('woff2');unicode-range:{r}}}"
CSS=faces+'''
*{margin:0;padding:0;box-sizing:border-box}
body{background:#000;font-family:'Md',sans-serif}
.slide{width:1080px;height:1920px;position:relative;overflow:hidden;direction:rtl;background:#F4EFE4;color:#14110E}
.slide.dk{background:#0E0C0A;color:#fff}
.band{position:absolute;left:0;right:0;top:0;height:200px;background:#14110E;z-index:1}
.band::after{content:'';position:absolute;left:0;right:0;bottom:-18px;height:8px;background:#C79A3B}
.tag{position:absolute;top:248px;right:80px;z-index:5;padding:6px 30px 12px;border-radius:50px;background:#C79A3B;color:#14110E;font:800 32px/1.4 'Md'}
.pg{position:absolute;top:258px;left:80px;z-index:5;direction:ltr;font:800 30px 'Md';color:#8A8071}
.dk .pg{color:#E9DCC0}
h1,h2{position:absolute;z-index:3;right:80px;left:60px;top:336px;font-family:'El';font-weight:700}
h1{font-size:118px;line-height:1.34}
h2{font-size:104px;line-height:1.34}
h2 em{font-style:normal;color:#8F6A1C}
h1 em{font-style:normal;color:#F0C766}
.bg{position:absolute;inset:-110px 0 0 0;background:url(assets/haram-night.jpg) 50% 100%/cover}
.shade{position:absolute;inset:0;background:linear-gradient(180deg,rgba(8,7,6,.93) 0,rgba(8,7,6,.82) 30%,rgba(8,7,6,.08) 45%,rgba(8,7,6,0) 62%,rgba(8,7,6,.55) 70%,rgba(8,7,6,.9) 100%)}
.z{position:absolute;z-index:3;left:80px;right:80px}
.ic{display:block;flex:none}
.card{display:flex;align-items:center;gap:30px;padding:20px 34px;border-radius:34px;background:#fff;border:3px solid #E6DCC6;box-shadow:0 18px 34px rgba(70,52,16,.10)}
.card .ic{width:100px;height:100px}
.card b{display:block;font:800 46px/1.45 'Md'}
.card span{display:block;font:500 34px/1.55 'Md';color:#5C5446}
.stack{display:flex;flex-direction:column;gap:22px}
.step{position:relative;border-radius:40px;padding:24px 40px 28px;background:#fff;border:3px solid #E6DCC6}
.step.on{background:#14110E;border-color:#14110E;color:#fff}
.step small{display:block;font:800 34px/1.5 'Md';color:#8F6A1C}
.step.on small{color:#F0C766}
.step b{display:block;font:700 64px/1.45 'El'}
.step span{display:block;font:500 34px/1.55 'Md';opacity:.82}
.photo{position:absolute;z-index:2;left:80px;right:80px;border-radius:40px;background:url(assets/kiswa.jpg) 62% 30%/cover}
.note{position:absolute;z-index:4;left:80px;right:80px;text-align:center}
.note span{display:inline-block;padding:10px 38px 18px;border-radius:30px;background:#14110E;color:#fff;font:800 38px/1.5 'Md'}
.note span i{font-style:normal;color:#F0C766}
.sm{position:absolute;z-index:4;left:80px;right:80px;text-align:center;font:500 30px/1.6 'Md';color:#6B6253}
.date{position:absolute;z-index:4;right:80px;left:80px;top:1130px;display:flex;align-items:center;gap:34px;padding:26px 30px;border-radius:44px;background:rgba(14,12,10,.94);border:3px solid #C79A3B}
.cal{width:200px;border-radius:30px;overflow:hidden;background:#fff;color:#14110E;text-align:center}
.cal i{display:block;background:#C79A3B;font:800 32px/1.5 'Md';font-style:normal;padding-bottom:6px}
.cal b{display:block;font:800 120px/1.15 'Md';padding-bottom:6px}
.date p{font:800 46px/1.6 'Md';color:#fff}
.date p u{display:block;text-decoration:none;color:#F0C766;font-size:36px}
.swipe{position:absolute;z-index:5;top:1410px;left:80px;padding:6px 30px 12px;border-radius:40px;background:#fff;color:#14110E;font:800 28px 'Md'}
.hbar{position:absolute;z-index:5;top:1406px;right:80px;display:flex;gap:26px;align-items:center;padding:12px 28px;border-radius:40px;background:#14110E;border:2px solid #C79A3B;color:#fff;font:700 25px 'Md';direction:ltr}
.chk{display:flex;align-items:center;gap:26px;padding:12px 32px;border-radius:28px;background:#fff;border:3px solid #E6DCC6;font:800 40px/1.5 'Md'}
.chk .ic{width:62px;height:62px}
.rg{position:absolute;z-index:3;top:666px;left:50%;width:380px;height:380px;margin-left:-190px;border-radius:50%;background:#C79A3B}
.rg div{position:absolute;inset:14px;border-radius:50%;overflow:hidden;background:#14110E}
.rg img{width:100%;height:100%;object-fit:cover;object-position:50% 20%}
.nm{position:absolute;z-index:3;top:1064px;left:0;right:0;text-align:center;font:700 74px/1.45 'El'}
.ds{position:absolute;z-index:3;top:1172px;left:0;right:0;text-align:center;font:500 34px/1.7 'Md';color:#D9D0BE}
.ask{position:absolute;z-index:3;top:1238px;left:0;right:0;text-align:center;font:800 42px/1.7 'Md';color:#F0C766}
.soc{position:absolute;z-index:3;top:1332px;left:0;right:0;display:flex;justify-content:center}
.soc>div{display:flex;gap:26px;align-items:center;padding:14px 32px;border-radius:40px;background:#F4EFE4;color:#14110E;font:700 27px 'Md';direction:ltr}
'''
def slide(i,body,dk=False,handles=True,band=True):
    h='' if handles else ' data-handles="off"'
    b='<div class="band"></div>' if band and not dk else ''
    return f'<section class="slide{" dk" if dk else ""}"{h}>{b}<div class="tag">السعودية · حج 1448</div><div class="pg">{i+1}/7</div>{body}</section>'
def ic(n): return f'<img class="ic" src="assets/{n}.webp" alt="">'
def card(n,t,s): return f'<div class="card">{ic(n)}<div><b>{t}</b><span>{s}</span></div></div>'
def chk(t): return f'<div class="chk">{ic("ok")}<span>{t}</span></div>'
S=[]
S.append(slide(0,'<div class="bg"></div><div class="shade"></div><h1>حجز الحج<br>يفتح <em>الأربعاء</em></h1>'
'<div class="date"><div class="cal"><i>ديسمبر</i><b>30</b></div><p>عبر تطبيق «نسك»<u>لحجاج الداخل · جهّز قبلها</u></p></div>'
'<div class="swipe">اسحب ←</div><div class="hbar">{{HANDLES}}</div>',dk=True))
S.append(slide(1,'<h2>مرحلتين<br><em>لا تخلط بينها</em></h2>'
'<div class="z stack" style="top:672px"><div class="step on"><small>الحين · من 24 ديسمبر</small><b>سجّل بياناتك</b><span>في «نسك» وتأكد من أهليتك</span></div>'
'<div class="step"><small>الأربعاء 30 ديسمبر</small><b>احجز باقتك</b><span>يستمر حتى 7 ذي الحجة</span></div></div>'
'<div class="note" style="top:1262px"><span>التسجيل <i>ما يضمن</i> لك مقعد</span></div>'))
S.append(slide(2,'<h2>مين له<br><em>الأولوية؟</em></h2><div class="photo" style="top:664px;height:300px"></div>'
'<div class="z stack" style="top:988px">'+card('kaaba','اللي ما قد حج','له الأولوية الآن')+card('cal','حج قبل أكثر من 5 سنين','من 25 شوال حسب المقاعد · والمحرم مستثنى')+'</div>'))
S.append(slide(3,'<h2>تأكد من<br><em>شروطك</em></h2><div class="z stack" style="top:680px">'
+card('id','هوية أو إقامة سارية','لين نهاية ذي الحجة')
+card('age','العمر 15 سنة وأكثر','بالتقويم الميلادي')
+card('home','المقيم: سنة على الأقل','من تاريخ إصدار إقامته')
+'</div><div class="sm" style="top:1250px">والأهلية تخضع لبقية شروط الوزارة وتوفر المقاعد</div>'))
S.append(slide(4,'<h2>اللقاح<br><em>شرط، لا تأجله</em></h2><div class="z stack" style="top:680px">'
+card('vaccine','لقاح الحمى الشوكية','إلزامي · وآخر جرعة خلال 5 سنين')
+card('phone','احجزه من «صحتي»','عيادة تطعيم الكبار ← المنشأة ← الموعد')
+'</div><div class="note" style="top:1120px"><span>أخذته من قبل؟ <i>شيّك على تاريخه</i></span></div>'
'<div class="sm" style="top:1250px">وتوصي «الصحة» كذلك بلقاحي الإنفلونزا وكوفيد-19</div>'))
S.append(slide(5,'<h2>احفظها<br><em>قبل الأربعاء</em></h2><div class="z stack" style="top:656px;gap:16px">'
+chk('حدّث «نسك» وسجّل بياناتك')+chk('تأكد من الهوية أو الإقامة')+chk('راجع لقاحك في «صحتي»')+chk('ادفع عبر «سداد» خلال المهلة')+chk('لا تتعامل مع حملة خارج «نسك»')
+'</div><div class="note" style="top:1270px"><span>استفسارك: <i>1966</i></span></div>'))
S.append(slide(6,'''<h2 style="text-align:center;left:80px">ناوي تحج<br><em style="color:#F0C766">هالسنة؟</em></h2>
<div class="rg"><div><img src="{{AVATAR}}" alt=""></div></div>
<div class="nm">علي التميمي</div><div class="ds">تابعني لأشياء تمس جيبك ووقتك</div>
<div class="ask">أرسلها لواحد ناوي يحج 👇</div><div class="soc"><div>{{HANDLES}}</div></div>''',dk=True,handles=False))
open(OUT,'w').write(f'<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(S)}</body></html>')
