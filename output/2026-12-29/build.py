import sys
OUT=sys.argv[1]
AR='U+0600-06FF,U+0750-077F,U+08A0-08FF,U+FB50-FDFF,U+FE70-FEFF,U+200C-200F'
LA='U+0000-00FF,U+2000-206F,U+2190-21FF'
faces=''.join(f"@font-face{{font-family:'Bl';font-weight:{w};src:url(assets/baloo-bhaijaan-2-{s}-{w}-normal.woff2) format('woff2');unicode-range:{r}}}"
  for w in (600,800) for s,r in (('arabic',AR),('latin',LA)))
CSS=faces+'''
*{margin:0;padding:0;box-sizing:border-box}
body{background:#000;font-family:'Bl',sans-serif}
.slide{width:1080px;height:1920px;position:relative;overflow:hidden;direction:rtl;background:#F3FBF5;color:#072A18}
.slide.gr{background:radial-gradient(1200px 1100px at 50% 42%,#14B866 0,#0E9F5B 45%,#087341 100%);color:#fff}
.dot{position:absolute;border-radius:50%;background:#C9F2D9;z-index:0}
.gr .dot{background:rgba(255,255,255,.08)}
.tag{position:absolute;top:248px;right:80px;z-index:5;padding:2px 30px 8px;border-radius:50px;background:#072A18;color:#fff;font:800 32px/1.55 'Bl'}
.gr .tag{background:#fff;color:#072A18}
.pg{position:absolute;top:256px;left:80px;z-index:5;direction:ltr;font:800 32px 'Bl';color:#5C8570}
.gr .pg{color:#D9F7E5}
h1,h2{position:absolute;z-index:3;right:80px;left:60px;top:340px;font:800 108px/1.32 'Bl'}
h2 em{font-style:normal;color:#0B8A4E}
.z{position:absolute;z-index:3;left:80px;right:80px}
.ic{display:block;flex:none}
.stack{display:flex;flex-direction:column;gap:20px}
.card{display:flex;align-items:center;gap:30px;padding:10px 34px 14px;border-radius:36px;background:#fff;box-shadow:0 18px 36px rgba(7,60,32,.13)}
.card .ic{width:108px;height:108px}
.card b{display:block;font:800 48px/1.45 'Bl'}
.card span{display:block;font:600 34px/1.5 'Bl';color:#47705A}
.huge{position:absolute;z-index:2;left:0;right:0;top:506px;text-align:center;font:800 450px/1.2 'Bl';color:#fff;text-shadow:0 18px 0 rgba(5,60,32,.45);direction:ltr}
.unit{position:absolute;z-index:3;left:0;right:0;top:1004px;text-align:center}
.unit span{display:inline-block;padding:0 56px 14px;border-radius:60px;background:#FFD54A;color:#072A18;font:800 66px/1.55 'Bl'}
.q{position:absolute;z-index:3;left:80px;right:80px;top:1170px;text-align:center;font:800 54px/1.5 'Bl'}
.fl{position:absolute;z-index:4;filter:drop-shadow(0 24px 26px rgba(3,45,23,.4))}
.swipe{position:absolute;z-index:5;top:1406px;left:80px;padding:0 30px 8px;border-radius:40px;background:#fff;color:#072A18;font:800 30px/1.6 'Bl'}
.hbar{position:absolute;z-index:5;top:1406px;right:80px;display:flex;gap:26px;align-items:center;padding:10px 28px;border-radius:40px;background:#072A18;color:#fff;font:600 27px 'Bl';direction:ltr}
.photo{position:absolute;z-index:2;left:80px;right:80px;border-radius:40px;background-size:cover}
.tl{display:flex;align-items:center;gap:28px;padding:20px 30px 24px;border-radius:36px;background:#fff;box-shadow:0 18px 36px rgba(7,60,32,.13)}
.tl .d{flex:none;width:250px;border-radius:28px;background:#0E9F5B;color:#fff;text-align:center;padding:6px 0 12px}
.tl .d b{display:block;font:800 92px/1.15 'Bl'}
.tl .d span{display:block;font:800 36px/1.3 'Bl'}
.tl.on{background:#072A18;color:#fff}
.tl.on .d{background:#FFD54A;color:#072A18}
.tl p{font:800 48px/1.45 'Bl'}
.tl p small{display:block;font:600 32px/1.5 'Bl';opacity:.75}
.note{position:absolute;z-index:4;left:80px;right:80px;text-align:center}
.note span{display:inline-block;padding:2px 40px 12px;border-radius:32px;background:#072A18;color:#fff;font:800 40px/1.6 'Bl'}
.note span i{font-style:normal;color:#FFD54A}
.say{border-radius:36px;background:#fff;border:6px dashed #E0483B;padding:22px 34px 28px;text-align:center}
.say small{display:block;font:800 32px/1.5 'Bl';color:#C0342A}
.say b{display:block;font:800 50px/1.5 'Bl'}
.chk{display:flex;align-items:center;gap:26px;padding:12px 30px 16px;border-radius:30px;background:#fff;box-shadow:0 12px 26px rgba(7,60,32,.11);font:800 40px/1.5 'Bl'}
.chk .ic{width:62px;height:62px}
.rg{position:absolute;z-index:3;top:666px;left:50%;width:380px;height:380px;margin-left:-190px;border-radius:50%;background:#FFD54A}
.rg div{position:absolute;inset:14px;border-radius:50%;overflow:hidden;background:#072A18}
.rg img{width:100%;height:100%;object-fit:cover;object-position:50% 20%}
.nm{position:absolute;z-index:3;top:1058px;left:0;right:0;text-align:center;font:800 76px/1.45 'Bl'}
.ds{position:absolute;z-index:3;top:1168px;left:0;right:0;text-align:center;font:600 36px/1.6 'Bl';color:#D9F7E5}
.ask{position:absolute;z-index:3;top:1232px;left:0;right:0;text-align:center;font:800 46px/1.6 'Bl';color:#FFD54A}
.soc{position:absolute;z-index:3;top:1332px;left:0;right:0;display:flex;justify-content:center}
.soc>div{display:flex;gap:26px;align-items:center;padding:12px 32px;border-radius:40px;background:#fff;color:#072A18;font:600 29px 'Bl';direction:ltr}
'''
def slide(i,body,gr=False,handles=True):
    h='' if handles else ' data-handles="off"'
    dots='<i class="dot" style="width:520px;height:520px;left:-260px;top:-170px"></i><i class="dot" style="width:420px;height:420px;right:-210px;top:1500px"></i>'
    return f'<section class="slide{" gr" if gr else ""}"{h}>{dots}<div class="tag">السعودية · بدل 500</div><div class="pg">{i+1}/7</div>{body}</section>'
def ic(n): return f'<img class="ic" src="assets/{n}.webp" alt="">'
def fl(n,t,l,s,r): return f'<img class="fl" src="assets/{n}.webp" alt="" style="top:{t}px;left:{l}px;width:{s}px;transform:rotate({r}deg)">'
def card(n,t,s): return f'<div class="card">{ic(n)}<div><b>{t}</b><span>{s}</span></div></div>'
def tl(d,m,t,s,on=''): return f'<div class="tl {on}"><div class="d"><b>{d}</b><span>{m}</span></div><p>{t}<small>{s}</small></p></div>'
def chk(t): return f'<div class="chk">{ic("ok")}<span>{t}</span></div>'
S=[]
S.append(slide(0,'<h1 style="text-align:center;left:80px">متى تنزل لك؟</h1><div class="huge">500</div>'
'<div class="unit"><span>ريال إضافية كل شهر</span></div><div class="q">ناس تستلمها هالخميس!</div>'
+fl('coin',566,70,140,-16)+fl('coin',480,850,170,14)+'<div class="swipe">اسحب ←</div><div class="hbar">{{HANDLES}}</div>',gr=True))
S.append(slide(1,'<h2>مين<br><em>يستحقها؟</em></h2><div class="photo" style="top:648px;height:220px;background-image:url(assets/riyadh.jpg);background-position:50% 38%"></div>'
'<div class="z stack" style="top:886px;gap:14px">'+card('worker','موظفو الدولة','مدنيين وعسكريين')+card('elder','المتقاعدون','ومستحقو معاش المتوفى')+card('family','أسر الضمان','المستفيدة من الضمان الاجتماعي')+'</div>'))
S.append(slide(2,'<h2>ثلاث فئات<br><em>ثلاث مواعيد</em></h2><div class="z stack" style="top:668px">'
+tl('31','ديسمبر','المتقاعدون','هالخميس مع معاش يناير','on')+tl('27','يناير','موظفو الدولة','مع راتب يناير (المتوقع)')+tl('1','فبراير','الضمان','أول إيداع')
+'</div>'))
S.append(slide(3,'<h2>البنك<br><em>ما يلمسها</em></h2><div class="photo" style="top:668px;height:300px;background-image:url(assets/card-hand.jpg);background-position:30% 45%"></div>'
'<div class="z stack" style="top:996px">'+card('card','ما تُستقطع للقروض','تعميم من «ساما» لجهات التمويل')+card('coin','ما تُحسب ضمن دخلك','عند منح تمويل أو إعادة جدولة')+'</div>'))
S.append(slide(4,'<h2>رابط «سجّل<br><em>للبدل»؟ لا!</em></h2><div class="z stack" style="top:672px;gap:26px">'
+card('shield','المتقاعد ما يقدّم طلب','تنزل تلقائياً مع المعاش')
+'<div class="say"><small>مثال توضيحي لرسالة مشبوهة</small><b>«سجّل بياناتك البنكية<br>لاستلام بدل 500 ريال»</b></div></div>'
'<div class="note" style="top:1236px"><span>لا تضغط · <i>ولا تعطي رمز التحقق</i></span></div>'))
S.append(slide(5,'<h2>احفظها<br><em>وأرسلها لأهلك</em></h2><div class="z stack" style="top:660px;gap:16px">'
+chk('المتقاعد: الخميس 31 ديسمبر')+chk('موظف الدولة: مع راتب يناير')+chk('الضمان: أول إيداع 1 فبراير')+chk('أكثر من معاش؟ بدل واحد فقط')+chk('مستفيد «ساند» غير مشمول')+chk('البنك ما يستقطعها')
+'</div>'))
S.append(slide(6,'''<h2 style="text-align:center;left:80px">أنت من<br><em style="color:#FFD54A">أي فئة؟</em></h2>
<div class="rg"><div><img src="{{AVATAR}}" alt=""></div></div>
<div class="nm">علي التميمي</div><div class="ds">تابعني لأشياء تمس جيبك ووقتك</div>
<div class="ask">أرسلها لوالدك المتقاعد 👇</div><div class="soc"><div>{{HANDLES}}</div></div>''',gr=True,handles=False))
open(OUT,'w').write(f'<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(S)}</body></html>')
