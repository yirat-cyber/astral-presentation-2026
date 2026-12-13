"""December 2026 round of edits to the Astral HR deck (index.html).
Usage: python3 -I hr_update_dec.py path/to/index.html"""
import re, sys

p = sys.argv[1]
s = open(p, encoding='utf-8').read()


def sec(sid):
    m = re.search(r'<section\b[^>]*id="' + sid + r'".*?</section>', s, re.S)
    assert m, sid
    return m


def edit(sid, pairs):
    global s
    m = sec(sid)
    t = m.group(0)
    for a, b in pairs:
        assert t.count(a) == 1, (sid, a[:60])
        t = t.replace(a, b)
    s = s[:m.start()] + t + s[m.end():]


def resub(sid, pat, rep, count=1):
    global s
    m = sec(sid)
    t, n = re.subn(pat, rep, m.group(0), count=count, flags=re.S)
    assert n, (sid, pat[:60])
    s = s[:m.start()] + t + s[m.end():]


SV = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">'
# front-line employee: waiter with bow tie and a cloche tray
IC_FRONT = SV + '<circle cx="8.5" cy="6" r="2.7"/><path d="M3 21v-3a5.5 5.5 0 0 1 9.4-3.9"/><path d="M7 12.6l1.5 1 1.5-1v2l-1.5-1-1.5 1z"/><path d="M13 14.5l3-2.5"/><path d="M14.5 12h8"/><path d="M15.5 12a3 3 0 0 1 6 0"/><path d="M18.5 8.4v.6"/></svg>'
# senior / CEO: suit, tie and a small crown
IC_CEO = SV + '<path d="M9 4.2l1.4 1.2L12 3.2l1.6 2.2L15 4.2v2.3H9z"/><circle cx="12" cy="9.6" r="2.8"/><path d="M5 21v-1.5a7 7 0 0 1 14 0V21"/><path d="M9.6 14.2L12 17l2.4-2.8"/><path d="M12 17l-.9 2.6.9 1.4.9-1.4z"/></svg>'
# ambassador: person filming with a phone, recording dot and sparkle
IC_AMB = SV + '<circle cx="7.5" cy="7" r="2.7"/><path d="M2.5 21v-2.6a5.2 5.2 0 0 1 8.3-4.2"/><path d="M10.8 14.2l2.7-1.7"/><rect x="13.5" y="7.5" width="7" height="12" rx="1.6"/><circle cx="17" cy="15.6" r="1.4"/><path d="M20.5 3.2v2.6M19.2 4.5h2.6"/></svg>'

# ---------- slide 6
m = sec('hr-pillars'); t = m.group(0)
svgs = re.findall(r'<div class="ic"><svg.*?</svg></div>', t, re.S)
assert len(svgs) == 3
for old, new in zip(svgs, [IC_FRONT, IC_CEO, IC_AMB]):
    t = t.replace(old, '<div class="ic">' + new + '</div>', 1)
t = t.replace('<h3>הפכנו את הקידום ברשת לסיפור</h3>', '<h3>הפכנו את קידום העובדים ברשת לסיפור</h3>')
assert 'קידום העובדים ברשת לסיפור' in t
s = s[:m.start()] + t + s[m.end():]

# ---------- slide 7: festive title only
resub('hr-feed-intro', r'<div class="fi-row">.*?</figure></div>', '')
edit('hr-feed-intro', [
    ('<section class="slide sand hrx" id="hr-feed-intro"', '<section class="slide sand hrx fest" id="hr-feed-intro"'),
    ('<h2 class="reveal d1">בואו נראה מה עלה לפיד שלנו</h2>',
     '<div class="fest-stage reveal d1"><span class="fs s1">✦</span><span class="fs s2">✦</span><span class="fs s3">✧</span><span class="fs s4">✦</span><span class="fs s5">✧</span><span class="fs s6">✦</span>'
     '<h2 class="fest-title">בואו נראה<br><em>מה עלה לפיד שלנו</em></h2></div>'),
])

# ---------- slide 8: images only
resub('hr-stars', r'<figcaption>.*?</figcaption>', '', count=0)

# ---------- slides 15, 16
edit('hr-sample-creative', [('<h2 class="reveal d1">עוד סרטוני קריאייטיב</h2>', '<h2 class="reveal d1">עוד סרטונים שכיף לראות</h2>')])
edit('hr-sample-ceo', [('<h2 class="reveal d1">גם המנכ&quot;לים שלנו מגייסים</h2>', '<h2 class="reveal d1">גם המנכ&quot;לים שלנו בפרונט</h2>')])

# ---------- slide 17
resub('hr-budget', r'<ul class="exec reveal d1">.*?</ul>',
      '<p class="bud-sum reveal d1">הגדלנו את התקציב ל־120 אלף ₪ (86 אלף ₪ ב־2025), ו־70% ממנו הלך לגיוס.<br>'
      'על קידום פוסטים הוצאנו פחות, ובכל זאת המעורבות עלתה ב־32%.</p>')
edit('hr-budget', [('<h2 class="reveal d1">פחות כסף על קידום פוסטים, יותר כסף על גיוס</h2>',
                    '<h2 class="reveal d1">השנה השקענו יותר מדיה בגיוס, בלי לפגוע במעורבות</h2>')])

# ---------- slide 19: recruitment-report figures
resub('hr-results', r'<div class="kick reveal">.*?</div>', '<div class="kick reveal">התוצאה · ינואר–אוקטובר 2026 · לפי דוח הגיוס</div>')
resub('hr-results', r'<div class="res">.*?</div>\s*</div>\s*</div>(?=\s*<p class="org-src)',
      '<div class="res"> <div class="res-hero reveal d2"><div class="big">2,975</div><div class="big-lbl">פניות של מועמדים מפייסבוק ואינסטגרם</div>'
      '<p>בתקציב גיוס של 75 אלף ₪ (39 אלף ₪ ב־2025).</p>'
      '<small class="res-note">לפי המערכת שלנו במטא: 6,397 שיחות וואטסאפ עם מועמדים בינואר–נובמבר 2026.</small></div> <div class="res-side"> '
      '<div class="mini reveal d3"><div class="mv" style="direction:rtl">פי 3.1</div><div class="ml">יותר פניות של מועמדים מאשר ב־2025 (959)</div></div> '
      '<div class="mini reveal d4"><div class="mv" style="direction:rtl">כ־25 ₪</div><div class="ml">עלות לפנייה של מועמד, ירידה של כ־38% (כ־41 ₪ ב־2025)</div></div> '
      '<div class="mini reveal d5"><div class="mv" style="direction:rtl">92 אלף</div><div class="ml">כניסות לאתר המשרות, פי 3 מ־2025, בעלות נמוכה ב־54% לכניסה</div></div> </div> </div>')
resub('hr-results', r'<p class="org-src reveal d5">.*?</p>',
      '<p class="org-src reveal d5">מקור: דוח הגיוס של אסטרל, שורת ״פייסבוק/אינסטגרם״, ינואר–אוקטובר (במרץ 2026 לא דווחו נתונים). תקציב, שיחות וכניסות לאתר: Meta Ads Manager (כניסות: ינואר–נובמבר). עלות לפנייה: תקציב הגיוס חלקי הפניות, הערכה.</p>')

# ---------- slide 22: one image per comment
PIECES = {'cm-ayala': 6, 'cm-adi': 2, 'cm-galina': 6, 'cm-kim': 5}
m = sec('hr-signs'); t = m.group(0)
for n, k in PIECES.items():
    mm = re.search(r'<div class="cm-shot"><img src="media/' + n + r'\.png" alt="([^"]*)"></div>', t)
    assert mm, n
    alt = mm.group(1)
    imgs = ''.join(f'<img class="cm-c" src="media/{n}-{i}.png" alt="{alt}, תגובה {i}">' for i in range(1, k + 1))
    t = t.replace(mm.group(0), f'<div class="cm-list">{imgs}</div>')
s = s[:m.start()] + t + s[m.end():]

# ---------- slide 27: phone with a story poll
PHONE = ('<div class="ms-phone reveal d3" aria-label="הדמיה: סטורי באינסטגרם עם סקר ״איך אנחנו בסושיאל?״">'
         '<div class="ph-notch"></div><div class="ph-screen">'
         '<div class="ph-bars"><i class="on"></i><i class="on"></i><i class="run"></i><i></i></div>'
         '<div class="ph-user"><img src="media/411ad1fcab.svg" alt=""><b>work_at_astral</b><span>2 ש׳</span></div>'
         '<div class="ph-glow"></div>'
         '<div class="ph-sticker"><div class="ph-q">איך אנחנו בסושיאל?</div>'
         '<div class="ph-track"><div class="ph-fill"></div><div class="ph-thumb">😍</div></div>'
         '<div class="ph-res"><span>87% מהעובדים</span><span>אוהבים את מה שהם רואים</span></div></div>'
         '<div class="ph-reply">שליחת הודעה</div></div></div>')
edit('hr-measure', [
    ('<div class="cards ms-cards">', '<div class="ms-grid"><div class="ms-main"><div class="cards ms-cards">'),
    ('לתהליך הגיוס ולסקר העובדים.</span></div>', 'לתהליך הגיוס ולסקר העובדים.</span></div></div>' + PHONE + '</div>'),
])

# ---------- new slide: ideas for 2027 (drone)
DRONE = '''<svg class="dr-svg" viewBox="0 0 820 430" role="img" aria-label="המחשה: רחפן עם שלט אסטרל מגייסים עובדים טס מעל המלונות באילת">
<defs><linearGradient id="drSky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9fd3ec"/><stop offset=".75" stop-color="#f6e7c8"/></linearGradient>
<linearGradient id="drSea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3aa6c9"/><stop offset="1" stop-color="#1d6f93"/></linearGradient>
<clipPath id="drClip"><rect width="820" height="430" rx="22"/></clipPath></defs>
<g clip-path="url(#drClip)">
<rect width="820" height="430" fill="url(#drSky)"/>
<circle cx="690" cy="80" r="38" fill="#ffd977"/><circle cx="690" cy="80" r="56" fill="#ffd977" opacity=".25"/>
<g class="dr-cloud c1" fill="#fff" opacity=".9"><ellipse cx="120" cy="70" rx="44" ry="15"/><ellipse cx="150" cy="60" rx="30" ry="16"/></g>
<g class="dr-cloud c2" fill="#fff" opacity=".8"><ellipse cx="470" cy="50" rx="38" ry="12"/><ellipse cx="495" cy="42" rx="24" ry="13"/></g>
<path d="M0 250 Q120 205 240 236 T480 228 T820 238 V300 H0Z" fill="#c9a77a" opacity=".55"/>
<g class="dr-hotels">
<rect x="40" y="170" width="110" height="160" rx="4" fill="#fbf6ec"/><rect x="40" y="170" width="110" height="12" fill="#C9A86A"/>
<rect x="175" y="120" width="90" height="210" rx="4" fill="#ffffff"/><rect x="175" y="120" width="90" height="10" fill="#0b1622"/>
<rect x="290" y="190" width="130" height="140" rx="4" fill="#f3ead8"/><rect x="290" y="190" width="130" height="12" fill="#C9A86A"/>
<rect x="445" y="140" width="100" height="190" rx="4" fill="#ffffff"/><rect x="445" y="140" width="100" height="10" fill="#1d6f93"/>
<rect x="570" y="180" width="120" height="150" rx="4" fill="#fbf6ec"/><rect x="570" y="180" width="120" height="12" fill="#0b1622"/>
<rect x="712" y="150" width="80" height="180" rx="4" fill="#ffffff"/><rect x="712" y="150" width="80" height="10" fill="#C9A86A"/>
<g fill="#8fc7de" opacity=".85">
<rect x="54" y="195" width="16" height="12" rx="2"/><rect x="87" y="195" width="16" height="12" rx="2"/><rect x="120" y="195" width="16" height="12" rx="2"/><rect x="54" y="225" width="16" height="12" rx="2"/><rect x="87" y="225" width="16" height="12" rx="2"/><rect x="120" y="225" width="16" height="12" rx="2"/><rect x="54" y="255" width="16" height="12" rx="2"/><rect x="120" y="255" width="16" height="12" rx="2"/>
<rect x="188" y="145" width="14" height="12" rx="2"/><rect x="213" y="145" width="14" height="12" rx="2"/><rect x="238" y="145" width="14" height="12" rx="2"/><rect x="188" y="175" width="14" height="12" rx="2"/><rect x="238" y="175" width="14" height="12" rx="2"/><rect x="188" y="205" width="14" height="12" rx="2"/><rect x="213" y="205" width="14" height="12" rx="2"/><rect x="238" y="205" width="14" height="12" rx="2"/><rect x="213" y="235" width="14" height="12" rx="2"/>
<rect x="305" y="215" width="18" height="12" rx="2"/><rect x="340" y="215" width="18" height="12" rx="2"/><rect x="375" y="215" width="18" height="12" rx="2"/><rect x="305" y="245" width="18" height="12" rx="2"/><rect x="375" y="245" width="18" height="12" rx="2"/>
<rect x="460" y="165" width="16" height="12" rx="2"/><rect x="488" y="165" width="16" height="12" rx="2"/><rect x="516" y="165" width="16" height="12" rx="2"/><rect x="460" y="195" width="16" height="12" rx="2"/><rect x="516" y="195" width="16" height="12" rx="2"/><rect x="460" y="225" width="16" height="12" rx="2"/><rect x="488" y="225" width="16" height="12" rx="2"/>
<rect x="584" y="205" width="18" height="12" rx="2"/><rect x="620" y="205" width="18" height="12" rx="2"/><rect x="656" y="205" width="18" height="12" rx="2"/><rect x="584" y="235" width="18" height="12" rx="2"/><rect x="656" y="235" width="18" height="12" rx="2"/>
<rect x="724" y="175" width="14" height="12" rx="2"/><rect x="752" y="175" width="14" height="12" rx="2"/><rect x="724" y="205" width="14" height="12" rx="2"/><rect x="752" y="205" width="14" height="12" rx="2"/><rect x="752" y="235" width="14" height="12" rx="2"/>
</g></g>
<g class="dr-waver"><rect x="335" y="246" width="22" height="3" fill="#0b1622"/><circle cx="346" cy="236" r="5" fill="#f1c9a5"/><path d="M346 241v8" stroke="#0b1622" stroke-width="3"/>
<path class="dr-arm" d="M346 243l-9-9M346 243l9-9" stroke="#0b1622" stroke-width="2.4" stroke-linecap="round"/>
<g class="dr-bubble"><rect x="352" y="198" width="66" height="26" rx="13" fill="#fff" stroke="#C9A86A" stroke-width="1.5"/><path d="M362 223l-6 9 12-7z" fill="#fff"/><text x="385" y="216" text-anchor="middle" direction="rtl" font-family="Heebo,Arial" font-weight="800" font-size="13" fill="#0b1622">אני! אני!</text></g></g>
<g fill="#2f7a4a"><path d="M130 330c4-40 2-70-6-95" stroke="#7a5a35" stroke-width="5" fill="none"/><path d="M124 236c-20-6-34 0-44 10 16-4 30-2 44-10zM124 236c-6-16-20-24-36-24 12 6 22 14 36 24zM124 236c10-14 26-18 40-16-14 4-26 8-40 16zM124 236c18-4 32 2 40 14-14-6-26-8-40-14z"/>
<path d="M690 330c-3-36 0-62 8-84" stroke="#7a5a35" stroke-width="5" fill="none"/><path d="M698 246c-20-6-34 0-44 10 16-4 30-2 44-10zM698 246c-6-16-20-24-36-24 12 6 22 14 36 24zM698 246c10-14 26-18 40-16-14 4-26 8-40 16zM698 246c18-4 32 2 40 14-14-6-26-8-40-14z"/></g>
<rect y="330" width="820" height="14" fill="#e9d6b0"/>
<rect y="344" width="820" height="90" fill="url(#drSea)"/>
<path class="dr-wave" d="M0 362 q20-8 40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0" stroke="#bfe6f3" stroke-width="2" fill="none" opacity=".7"/>
<g class="dr-fly"><g class="dr-bob">
<g class="dr-banner"><path d="M44 30 L18 74 M104 30 L130 74" stroke="#0b1622" stroke-width="1.3"/>
<rect x="-34" y="72" width="216" height="46" rx="8" fill="#fff" stroke="#C9A86A" stroke-width="3"/>
<text x="74" y="101" text-anchor="middle" direction="rtl" font-family="Heebo,Arial" font-weight="900" font-size="18" fill="#0b1622">אסטרל מגייסים עובדים!</text></g>
<rect x="44" y="18" width="60" height="16" rx="7" fill="#0b1622"/><circle cx="74" cy="34" r="5" fill="#C9A86A"/><circle cx="74" cy="34" r="2" fill="#0b1622"/>
<path d="M44 22 L14 14 M104 22 L134 14" stroke="#0b1622" stroke-width="4" stroke-linecap="round"/>
<ellipse class="dr-prop" cx="14" cy="10" rx="18" ry="3" fill="#0b1622" opacity=".55"/><ellipse class="dr-prop" cx="134" cy="10" rx="18" ry="3" fill="#0b1622" opacity=".55"/>
<circle cx="98" cy="26" r="2" fill="#ff5b5b" class="dr-led"/>
</g>
<g class="dr-gull" transform="translate(-70 40)"><path class="dr-wing" d="M0 10 q10-12 20 0 q10-12 20 0" stroke="#40505c" stroke-width="2.6" fill="none" stroke-linecap="round"/>
<text x="22" y="-4" font-family="Heebo,Arial" font-weight="900" font-size="16" fill="#0b1622">?</text></g></g>
</g></svg>'''
IDEAS = ('<section class="slide sand hrx" id="hr-ideas" data-dot="רעיונות ל־2027"><img class="brand hr-brand" alt="Work at Astral Hotels" src="media/411ad1fcab.svg"><img class="agency-signature" src="media/8974e87165.svg" alt="לוגו משרד הפרסום"><div class="wrap">\n'
         '<div class="kick reveal">2027 · רעיונות</div>\n<h2 class="reveal d1">רעיונות ל־2027</h2>\n'
         '<div class="id-grid"><div class="id-card reveal d2"><span class="n">01</span><h3>רחפן גיוס מעל הטיילת</h3>'
         '<p>רחפן עם שלט ״אסטרל מגייסים עובדים!״ שטס בין המלונות באילת. אורחים ועוברים ושבים מצלמים אותו בעצמם, והתוכן מגיע לסושיאל ואולי גם לחדשות.</p>'
         '<ul><li>מצטלם לבד, ומייצר תוכן אורגני</li><li>מראה את כל מלונות הרשת בטיסה אחת</li><li>קורץ, מצחיק וזכיר</li></ul></div>'
         '<div class="id-art reveal d3">' + DRONE + '</div></div>\n'
         '</div><span class="slide-page-number" aria-label="שקף 0 מתוך 0">0 / 0</span></section>')
m = sec('hr-next')
s = s[:m.end()] + '\n' + IDEAS + s[m.end():]

# ---------- CSS
CSS = '''
.fest .wrap{display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}
.fest .kick{justify-content:center}
.fest-stage{position:relative;padding:30px 70px;margin-top:10px}
.fest-title{font-size:clamp(52px,6.4vw,104px);line-height:1.08;font-weight:900;color:#0b1622;letter-spacing:-.5px}
.fest-title em{font-style:normal;display:inline-block;background:linear-gradient(100deg,#a8823f 0%,#e9cf8f 35%,#b8913f 55%,#f3dfa6 75%,#a8823f 100%);background-size:220% 100%;-webkit-background-clip:text;background-clip:text;color:transparent;animation:festShine 5s linear infinite}
@keyframes festShine{to{background-position:-220% 0}}
.fs{position:absolute;color:#C9A86A;font-size:28px;animation:festTw 2.4s ease-in-out infinite;pointer-events:none}
.fs.s1{top:0;right:6%;font-size:34px}.fs.s2{top:18%;left:0;animation-delay:.5s}.fs.s3{bottom:6%;right:0;font-size:24px;animation-delay:1s}
.fs.s4{bottom:0;left:12%;font-size:38px;animation-delay:1.4s}.fs.s5{top:-6%;left:34%;font-size:20px;animation-delay:.8s}.fs.s6{bottom:22%;right:-2%;font-size:18px;animation-delay:1.8s}
@keyframes festTw{0%,100%{opacity:.25;transform:scale(.7) rotate(0)}50%{opacity:1;transform:scale(1.15) rotate(20deg)}}
#hr-stars .star-grid{max-width:min(1000px,calc((100vh - 330px) * 2.1))}
#hr-stars .star-post{background:transparent;border:none;box-shadow:0 14px 34px rgba(11,22,34,.16);transition:transform .3s}
#hr-stars .star-post:hover{transform:translateY(-4px) scale(1.03)}
.bud-sum{margin-top:8px;font-size:clamp(16px,1.35vw,19px);line-height:1.55;color:#33414d}
.res-note{display:block;margin-top:10px;font-size:12.5px;color:#6b7680}
.cm-list{display:flex;flex-direction:column;gap:6px}
.cm-c{display:block;width:100%;height:auto;background:#fff;border:1px solid #e6dfcf;border-radius:12px;box-shadow:0 6px 16px rgba(11,22,34,.08);transition:transform .25s ease,box-shadow .25s ease;position:relative;transform-origin:center}
.cm-c:hover{transform:scale(1.45);z-index:20;box-shadow:0 18px 40px rgba(11,22,34,.28)}
.cm-row .cm:first-child .cm-c:hover{transform-origin:right center}.cm-row .cm:last-child .cm-c:hover{transform-origin:left center}
.comp-t tbody tr{transition:transform .22s ease,box-shadow .22s ease;position:relative}
.comp-t tbody tr:hover{transform:scale(1.035);z-index:3;box-shadow:0 10px 26px rgba(11,22,34,.16);background:#fff}
.cf-phone{transition:transform .3s ease,box-shadow .3s ease;position:relative}
.cf:hover .cf-phone{transform:scale(1.13);z-index:5;box-shadow:0 22px 46px rgba(11,22,34,.3)}
.cf-me:hover .cf-phone{box-shadow:0 0 0 3px #f3dfa6,0 22px 50px rgba(201,168,106,.55)}
.fx-canvas{position:fixed;inset:0;pointer-events:none;z-index:60}
.ms-grid{display:grid;grid-template-columns:1fr auto;gap:clamp(20px,2.6vw,40px);align-items:center;margin-top:6px}
.ms-grid .ms-cards{margin-top:16px}
.ms-phone{position:relative;width:min(250px,calc((100vh - 330px) * .5));aspect-ratio:9/19;border-radius:36px;background:#0b1622;padding:9px;box-shadow:0 26px 50px rgba(11,22,34,.3)}
.ph-notch{position:absolute;top:13px;left:50%;transform:translateX(-50%);width:34%;height:16px;border-radius:10px;background:#0b1622;z-index:3}
.ph-screen{position:relative;width:100%;height:100%;border-radius:28px;overflow:hidden;background:linear-gradient(165deg,#13314a 0%,#1d6f93 55%,#C9A86A 120%);display:flex;flex-direction:column;align-items:center}
.ph-bars{display:flex;gap:3px;width:88%;margin-top:34px}.ph-bars i{flex:1;height:2.5px;border-radius:2px;background:rgba(255,255,255,.35);position:relative;overflow:hidden}
.ph-bars i.on{background:#fff}.ph-bars i.run::after{content:"";position:absolute;inset:0;background:#fff;transform-origin:right;animation:phRun 5s linear infinite}
@keyframes phRun{from{transform:scaleX(0)}to{transform:scaleX(1)}}
.ph-user{display:flex;align-items:center;gap:6px;width:88%;margin-top:9px;color:#fff;font-size:11px}
.ph-user img{width:22px;height:22px;border-radius:50%;background:#fff;padding:2px}.ph-user span{opacity:.7}
.ph-glow{position:absolute;width:140%;aspect-ratio:1;top:30%;border-radius:50%;background:radial-gradient(circle,rgba(243,223,166,.35),transparent 60%)}
.ph-sticker{position:relative;margin-top:auto;margin-bottom:auto;width:82%;background:#fff;border-radius:16px;padding:16px 14px 14px;box-shadow:0 12px 30px rgba(0,0,0,.25);text-align:center;transform:rotate(-2deg)}
.ph-q{font-size:17px;font-weight:900;color:#0b1622;line-height:1.2}
.ph-track{position:relative;height:9px;border-radius:6px;background:#eee;margin:22px 6px 10px}
.ph-fill{position:absolute;inset:0 auto 0 0;width:87%;border-radius:6px;background:linear-gradient(90deg,#f3dfa6,#C9A86A,#e46b8f);transform-origin:left;animation:phFill 3.2s ease-in-out infinite alternate}
.ph-thumb{position:absolute;top:50%;left:87%;transform:translate(-50%,-50%);font-size:28px;line-height:1;animation:phThumb 3.2s ease-in-out infinite alternate;filter:drop-shadow(0 3px 4px rgba(0,0,0,.2))}
@keyframes phFill{from{transform:scaleX(.15)}to{transform:scaleX(1)}}
@keyframes phThumb{from{left:13%;font-size:20px}to{left:87%;font-size:30px}}
.ph-res{display:flex;flex-direction:column;font-size:11px;color:#6b7680;line-height:1.35}.ph-res span:first-child{font-weight:800;color:#a8823f;font-size:12.5px}
.ph-reply{width:84%;margin:0 0 16px;border:1px solid rgba(255,255,255,.6);border-radius:20px;color:rgba(255,255,255,.85);font-size:11px;padding:7px 12px;text-align:right}
.id-grid{display:grid;grid-template-columns:minmax(260px,.8fr) 1.6fr;gap:clamp(20px,2.6vw,40px);align-items:center;margin-top:20px}
.id-card{background:#fff;border-radius:18px;padding:22px 24px;box-shadow:0 12px 30px rgba(11,22,34,.1);border-top:4px solid #C9A86A}
.id-card .n{font-size:14px;font-weight:800;color:#C9A86A}
.id-card h3{font-size:24px;color:#0b1622;margin:4px 0 8px}
.id-card p{font-size:15.5px;line-height:1.6;color:#3a4854}
.id-card ul{margin:12px 0 0;padding:0 18px 0 0;font-size:14.5px;color:#3a4854;line-height:1.7}
.id-card li::marker{color:#C9A86A}
.id-art{line-height:0}.dr-svg{width:100%;height:auto;max-height:calc(100vh - 300px);border-radius:22px;box-shadow:0 18px 40px rgba(11,22,34,.18)}
.dr-fly{animation:drFly 16s linear infinite}
@keyframes drFly{from{transform:translate(-260px,60px)}to{transform:translate(900px,60px)}}
.dr-bob{animation:drBob 1.6s ease-in-out infinite alternate}
@keyframes drBob{from{transform:translateY(-5px)}to{transform:translateY(6px)}}
.dr-banner{transform-box:fill-box;transform-origin:50% 0;animation:drSway 2.2s ease-in-out infinite alternate}
@keyframes drSway{from{transform:rotate(-3deg)}to{transform:rotate(3deg)}}
.dr-prop{transform-box:fill-box;transform-origin:center;animation:drProp .12s linear infinite alternate}
@keyframes drProp{from{transform:scaleX(1)}to{transform:scaleX(.3)}}
.dr-led{animation:drLed 1s steps(2) infinite}@keyframes drLed{50%{opacity:0}}
.dr-wing{transform-box:fill-box;transform-origin:center;animation:drWing .5s ease-in-out infinite alternate}
@keyframes drWing{from{transform:scaleY(1)}to{transform:scaleY(-.6)}}
.dr-arm{transform-box:fill-box;transform-origin:50% 100%;animation:drArm .45s ease-in-out infinite alternate}
@keyframes drArm{from{transform:rotate(-8deg)}to{transform:rotate(8deg)}}
.dr-bubble{transform-box:fill-box;transform-origin:0 100%;animation:drPop 2s ease-in-out infinite}
@keyframes drPop{0%,100%{transform:scale(.92)}50%{transform:scale(1.06)}}
.dr-cloud.c1{animation:drCloud 40s linear infinite}.dr-cloud.c2{animation:drCloud 55s linear infinite reverse}
@keyframes drCloud{from{transform:translateX(-40px)}to{transform:translateX(60px)}}
.dr-wave{animation:drWave 3s linear infinite}@keyframes drWave{to{transform:translateX(-40px)}}
@media (prefers-reduced-motion:reduce){.dr-fly{animation:none;transform:translate(330px,60px)}.dr-fly *,.fest *,.ph-screen *{animation:none!important}}
'''
i = s.rfind('</style>')
s = s[:i] + CSS + s[i:]

# ---------- JS: sparkles + fireworks on the Astral feed
JS = '''<script>
(function(){var me=document.querySelector('#hr-comp-feeds .cf-me');if(!me)return;
var cv=document.createElement('canvas');cv.className='fx-canvas';document.body.appendChild(cv);var ctx=cv.getContext('2d');
var P=[],on=false,timer=null,raf=null,D=window.devicePixelRatio||1;
function size(){cv.width=innerWidth*D;cv.height=innerHeight*D;cv.style.width=innerWidth+'px';cv.style.height=innerHeight+'px';ctx.setTransform(D,0,0,D,0,0)}size();addEventListener('resize',size);
var cols=['#C9A86A','#F3DFA6','#ffffff','#F4C95D','#7FD3E6','#E46B8F'];
function star(x,y,r){ctx.beginPath();for(var i=0;i<8;i++){var a=i*Math.PI/4,rr=i%2?r*.38:r;ctx.lineTo(x+Math.cos(a)*rr,y+Math.sin(a)*rr)}ctx.closePath();ctx.fill()}
function burst(){var r=me.getBoundingClientRect(),x=r.left+r.width*(.15+Math.random()*.7),y=r.top+r.height*(.05+Math.random()*.45),c=cols[Math.random()*cols.length|0];
for(var i=0;i<46;i++){var a=Math.random()*6.283,sp=1.4+Math.random()*3.6;P.push({x:x,y:y,vx:Math.cos(a)*sp,vy:Math.sin(a)*sp,l:1,c:c,r:1.4+Math.random()*1.8,s:Math.random()<.3})}}
function sparkle(){var r=me.getBoundingClientRect();for(var i=0;i<5;i++)P.push({x:r.left+Math.random()*r.width,y:r.top+Math.random()*r.height,vx:0,vy:-.25,l:1,c:'#FFF6D8',r:2.5+Math.random()*3.5,s:true,tw:true})}
function step(){ctx.clearRect(0,0,innerWidth,innerHeight);P=P.filter(function(p){return p.l>0});
P.forEach(function(p){p.x+=p.vx;p.y+=p.vy;if(!p.tw){p.vy+=.05;p.vx*=.985}p.l-=p.tw?.022:.013;ctx.globalAlpha=Math.max(0,p.l);ctx.fillStyle=p.c;
if(p.s)star(p.x,p.y,p.tw?p.r*(1+Math.sin(p.l*14)*.45):p.r*1.7);else{ctx.beginPath();ctx.arc(p.x,p.y,p.r,0,6.283);ctx.fill()}});
ctx.globalAlpha=1;raf=(on||P.length)?requestAnimationFrame(step):null}
me.addEventListener('mouseenter',function(){on=true;burst();sparkle();clearInterval(timer);timer=setInterval(function(){burst();sparkle();sparkle()},420);if(!raf)step()});
me.addEventListener('mouseleave',function(){on=false;clearInterval(timer)});})();
</script>
'''
i = s.rfind('</body>')
s = s[:i] + JS + s[i:]

# ---------- renumber slides
spans = list(re.finditer(r'<span class="slide-page-number" aria-label="שקף \d+ מתוך \d+">\d+ / \d+</span>', s))
N = len(spans)
for k, mm in reversed(list(enumerate(spans, 1))):
    s = s[:mm.start()] + f'<span class="slide-page-number" aria-label="שקף {k} מתוך {N}">{k} / {N}</span>' + s[mm.end():]
open(p, 'w', encoding='utf-8').write(s)
print('slides', N)
