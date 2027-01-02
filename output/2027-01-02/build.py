import sys
OUT=sys.argv[1]
AR='U+0600-06FF,U+0750-077F,U+08A0-08FF,U+FB50-FDFF,U+FE70-FEFF,U+200C-200F'
LA='U+0000-00FF,U+2000-206F,U+2190-21FF'
faces=''.join(f"@font-face{{font-family:'Ca';font-weight:{w};src:url(assets/cairo-{s}-{w}-normal.woff2) format('woff2');unicode-range:{r}}}"
  for w in (700,900) for s,r in (('arabic',AR),('latin',LA)))
CSS=faces+'''
*{margin:0;padding:0;box-sizing:border-box}
body{background:#000;font-family:'Ca',sans-serif}
.slide{width:1080px;height:1920px;position:relative;overflow:hidden;direction:rtl;background:#F5F2FF;color:#170B3B}
.slide.vi{background:#5B2BE0;color:#fff}
.tag{position:absolute;top:246px;right:80px;z-index:5;display:flex;gap:14px;align-items:center;padding:0 28px 4px;border-radius:50px;background:#170B3B;color:#fff;font:900 34px/1.9 'Ca'}
.tag img{width:38px;height:38px;margin-top:2px}
.pg{position:absolute;top:252px;left:80px;z-index:5;direction:ltr;font:900 36px 'Ca';color:#5F5784}
.vi .pg{color:#fff}
h1,h2{position:absolute;z-index:3;right:80px;left:80px;top:334px;font:900 98px/1.42 'Ca'}
h2 em{font-style:normal;background:linear-gradient(transparent 56%,#FFD84D 56%,#FFD84D 88%,transparent 88%)}
.z{position:absolute;z-index:3;left:80px;right:80px}
.stack{display:flex;flex-direction:column;gap:18px}
.ic{display:block;flex:none;width:96px;height:96px}
.card{display:flex;align-items:center;gap:26px;padding:10px 30px 16px;border-radius:32px;background:#fff;color:#170B3B;box-shadow:0 14px 30px rgba(35,15,90,.12)}
.card b{display:block;font:900 45px/1.6 'Ca'}
.card span{display:block;font:700 33px/1.6 'Ca';color:#58507C}
.photo{position:absolute;z-index:2;left:80px;right:80px;border-radius:40px;background-size:cover}
.pill{position:absolute;z-index:4;left:60px;right:60px;text-align:center}
.pill span{display:inline-block;padding:0 40px 6px;border-radius:40px;background:#170B3B;color:#fff;font:900 40px/1.9 'Ca'}
.pill i{font-style:normal;color:#FFD84D}
.sw{position:absolute;z-index:2;left:140px;right:140px;top:728px;height:460px;border-radius:56px;background:#fff;color:#170B3B;text-align:center;box-shadow:0 34px 70px rgba(20,0,80,.4)}
.sw .lb{direction:ltr;font:900 44px/1.5 'Ca';padding-top:30px}
.tg{position:relative;width:500px;height:240px;margin:24px auto 0;border-radius:130px;background:#CFCBDD;box-shadow:inset 0 6px 16px rgba(0,0,0,.14)}
.tg i{position:absolute;top:14px;right:14px;width:212px;height:212px;border-radius:50%;background:#fff;box-shadow:0 12px 24px rgba(0,0,0,.25)}
.tg b{position:absolute;left:52px;top:58px;font:900 60px/1.9 'Ca';color:#5F5784}
.sw small{display:block;margin-top:18px;font:700 29px 'Ca';color:#7A7399}
.lv{display:flex;align-items:center;justify-content:space-between;border-radius:34px;padding:12px 44px 22px;color:#fff}
.lv b{font:900 66px/1.6 'Ca'}
.lv span{font:700 34px/1.6 'Ca'}
.path{display:flex;flex-direction:column;align-items:center;gap:4px}
.path div{width:100%;border-radius:30px;background:#fff;box-shadow:0 14px 30px rgba(35,15,90,.11);padding:0 0 8px;text-align:center;font:900 46px/1.8 'Ca'}
.path div.en{direction:ltr;font-size:44px;line-height:1.9}
.path div.last{background:#170B3B;color:#FFD84D;padding:6px 0 14px;line-height:1.6}
.path div.last small{display:block;direction:ltr;color:#fff;font:900 44px/1.5 'Ca'}
.path i{font:900 38px/1.1 'Ca';font-style:normal;color:#5F5784}
.chk{display:flex;align-items:center;gap:22px;padding:0 26px 6px;border-radius:28px;background:#fff;box-shadow:0 10px 22px rgba(35,15,90,.1);font:900 37px/2.1 'Ca'}
.chk img{width:52px;height:52px}
.fl{position:absolute;z-index:4;filter:drop-shadow(0 20px 22px rgba(20,0,70,.35))}
.swipe{position:absolute;z-index:5;top:1396px;left:80px;padding:0 30px 4px;border-radius:40px;background:#fff;color:#170B3B;font:900 30px/1.9 'Ca'}
.hbar{position:absolute;z-index:5;top:1396px;right:80px;display:flex;gap:22px;align-items:center;line-height:1.6;padding:3px 26px 5px;border-radius:40px;background:#170B3B;color:#fff;font:700 28px 'Ca';direction:ltr}
.rg{position:absolute;z-index:3;top:700px;left:50%;width:380px;height:380px;margin-left:-190px;border-radius:50%;background:#170B3B}
.rg div{position:absolute;inset:14px;border-radius:50%;overflow:hidden;background:#F5F2FF}
.rg img{width:100%;height:100%;object-fit:cover;object-position:50% 20%}
.nm{position:absolute;z-index:3;top:1090px;left:0;right:0;text-align:center;font:900 70px/1.6 'Ca'}
.ds{position:absolute;z-index:3;top:1196px;left:0;right:0;text-align:center;font:700 38px/1.6 'Ca'}
.ask{position:absolute;z-index:3;top:1252px;left:0;right:0;text-align:center;font:900 44px/1.7 'Ca'}
.soc{position:absolute;z-index:3;top:1348px;left:0;right:0;display:flex;justify-content:center}
.soc>div{display:flex;gap:26px;align-items:center;padding:10px 32px;border-radius:40px;background:#170B3B;color:#fff;font:700 31px 'Ca';direction:ltr}
'''
def slide(i,body,vi=False,handles=True):
    h='' if handles else ' data-handles="off"'
    return f'<section class="slide{" vi" if vi else ""}"{h}><div class="tag"><img src="assets/apple.svg" alt="">آيفون · ضد الاحتيال</div><div class="pg">{i+1}/7</div>{body}</section>'
def ic(n): return f'<img class="ic" src="assets/{n}.webp" alt="">'
def fl(n,t,l,s,r): return f'<img class="fl" src="assets/{n}.webp" alt="" style="top:{t}px;left:{l}px;width:{s}px;transform:rotate({r}deg)">'
def card(n,t,s): return f'<div class="card">{ic(n)}<div><b>{t}</b><span>{s}</span></div></div>'
def chk(t): return f'<div class="chk"><img src="assets/ok.webp" alt=""><span>{t}</span></div>'
def lv(c,t,s): return f'<div class="lv" style="background:{c}"><b>{t}</b><span>{s}</span></div>'
S=[]
S.append(slide(0,'<h1 style="text-align:center;font-size:112px;line-height:1.45;top:322px">كاشف محتالين<br>مقفّل بآيفونك</h1>'
'<div class="sw"><div class="lb">Share with App Developers</div><div class="tg"><b>مقفّل</b><i></i></div><small>واجهة توضيحية</small></div>'
+fl('finger',1068,660,170,-22)+fl('spy',660,80,200,-12)+
'<div class="pill" style="top:1258px"><span>شغّله <i>في دقيقة</i></span></div>'
'<div class="swipe">اسحب ←</div><div class="hbar">{{HANDLES}}</div>',vi=True))
S.append(slide(1,'<h2>يساعد تطبيقك<br><em>يكشف الخدعة</em></h2>'
'<div class="photo" style="top:668px;height:400px;background-image:url(assets/phone.jpg);background-position:50% 45%"></div>'
'<div class="z stack" style="top:1094px">'+card('siren','محتال يستعجلك تحوّل؟','التطبيق المدعوم يسأل آيفونك قبل ما تكمّل')+'</div>'
'<div class="pill" style="top:1296px"><span>جديد مع <i>iOS 27</i></span></div>'))
S.append(slide(2,'<h2>ثلاث درجات<br><em>للخطر</em></h2><div class="z stack" style="top:672px;gap:20px">'
+lv('#6E6893','غير معروف','مو معناها آمن')+lv('#C96A00','متوسط','إشارات تستدعي الانتباه')+lv('#D02B2B','مرتفع','إشارات خطر واضحة')+'</div>'
'<div class="pill" style="top:1250px"><span>التطبيق يقرر: <i>تحقق أو تأخير أو تحذير</i></span></div>'))
S.append(slide(3,'<h2>شغّله<br><em>من هنا</em></h2><div class="z path" style="top:652px">'
'<div>الإعدادات</div><i>↓</i><div>الخصوصية والأمن</div><i>↓</i><div class="en">Impersonation Risk Detection</div><i>↓</i><div class="last">فعّل الخيار<small>Share with App Developers</small></div></div>'
'<div class="pill" style="top:1290px"><span>ممكن يطلب <i>دخولك في App Store</i></span></div>'))
S.append(slide(4,'<h2>وخصوصيتك؟<br><em>محفوظة</em></h2><div class="z stack" style="top:668px">'
+card('shield','التحليل داخل جهازك','Apple ما تستلم البيانات المستخدمة')+card('lock','التطبيق يشوف الدرجة فقط','مو البيانات اللي وراها')+card('mail','ما يحلّل محتوى رسائلك','ولا صورك ولا بريدك')
+'</div><div class="pill" style="top:1236px"><span>حسب <i>صفحة دعم Apple</i></span></div>'))
S.append(slide(5,'<h2>لا تعتمد<br><em>عليه وحده</em></h2><div class="z stack" style="top:660px;gap:14px">'
+chk('يشتغل مع التطبيقات الداعمة بس')+chk('ما لقينا قائمة رسمية بها')+chk('«غير معروف» ما تعني آمن')+chk('لا تعطي أحد رمز التحقق')+chk('متصل يستعجلك؟ سكّر')+chk('كلّم البنك من رقمه الرسمي')
+'</div><div class="pill" style="top:1274px"><span>احفظها <i>وشغّله لأهلك</i></span></div>'))
S.append(slide(6,'''<h2 style="text-align:center">شغّلته<br>ولا باقي؟</h2>
<div class="rg"><div><img src="{{AVATAR}}" alt=""></div></div>
<div class="nm">علي التميمي</div><div class="ds">تابعني قبل ما يفوتك الجديد</div>
<div class="ask">قل لي في التعليقات 👇</div><div class="soc"><div>{{HANDLES}}</div></div>''',vi=True,handles=False))
open(OUT,'w').write(f'<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(S)}</body></html>')
