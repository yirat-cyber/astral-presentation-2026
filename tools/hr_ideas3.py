"""Slide 30 (hr-ideas): three 2027 ideas, each with its own animated illustration.
Usage: python3 -I hr_ideas3.py path/to/index.html"""
import re, sys

p = sys.argv[1]
s = open(p, encoding='utf-8').read()
m = re.search(r'<section\b[^>]*id="hr-ideas".*?</section>', s, re.S)
sec = m.group(0)
drone = re.search(r'<svg class="dr-svg".*?</svg>', sec, re.S).group(0)
drone = drone.replace('class="dr-svg"', 'class="dr-svg id-svg"')

T = 'font-family="Heebo,Arial" direction="rtl" text-anchor="middle"'

SAM = f'''<svg class="id-svg sa-svg" viewBox="0 0 820 430" role="img" aria-label="המחשה: משפיען בדרום אמריקה משדר לייב למוצ׳ילרים ישראלים שחולמים על מיטה במלון">
<defs><linearGradient id="saSky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8f7bd6"/><stop offset=".45" stop-color="#f59fa8"/><stop offset="1" stop-color="#ffd59a"/></linearGradient>
<clipPath id="saClip"><rect width="820" height="430" rx="22"/></clipPath></defs>
<g clip-path="url(#saClip)">
<rect width="820" height="430" fill="url(#saSky)"/>
<circle cx="600" cy="230" r="70" fill="#ffe2a8" opacity=".9"/>
<path d="M0 300 L120 150 L200 230 L300 110 L420 250 L520 140 L640 260 L740 160 L820 230 V430 H0Z" fill="#6b4b8a"/>
<path d="M300 110 L330 140 L310 150 L290 135Z M520 140 L548 168 L528 176 L508 160Z" fill="#fff" opacity=".85"/>
<path d="M0 330 L160 230 L280 300 L420 220 L560 300 L700 240 L820 300 V430 H0Z" fill="#8a6aa8"/>
<path d="M0 370 Q200 320 420 350 T820 340 V430 H0Z" fill="#6f9b55"/>
<g fill="#5d8747"><rect x="430" y="318" width="120" height="10" rx="3"/><rect x="440" y="306" width="100" height="10" rx="3"/><rect x="452" y="294" width="76" height="10" rx="3"/></g>
<g class="sa-llama"><ellipse cx="690" cy="352" rx="42" ry="22" fill="#fff8ee"/>
<g fill="#fff8ee"><rect x="660" y="366" width="8" height="30" rx="3"/><rect x="676" y="368" width="8" height="28" rx="3"/><rect x="700" y="368" width="8" height="28" rx="3"/><rect x="716" y="366" width="8" height="30" rx="3"/></g>
<g class="sa-llama-head"><rect x="712" y="290" width="18" height="60" rx="8" fill="#fff8ee"/><ellipse cx="728" cy="292" rx="18" ry="12" fill="#fff8ee"/>
<path d="M716 280l-3-14 8 10zM728 278l2-14 4 13z" fill="#fff8ee"/><circle cx="732" cy="290" r="2.4" fill="#0b1622"/><path d="M740 297q4 2 6-1" stroke="#0b1622" stroke-width="1.6" fill="none"/>
<path d="M702 336h36" stroke="#e46b8f" stroke-width="5" stroke-linecap="round"/></g></g>
<g class="sa-inf"><circle cx="230" cy="250" r="17" fill="#f1c9a5"/><path d="M212 246q18-22 36 0z" fill="#e46b8f"/><rect x="244" y="241" width="16" height="5" rx="2" fill="#e46b8f"/>
<path d="M211 300q0-30 19-30t19 30v50h-38z" fill="#1d6f93"/><rect x="214" y="350" width="10" height="34" rx="4" fill="#0b1622"/><rect x="236" y="350" width="10" height="34" rx="4" fill="#0b1622"/>
<path d="M248 282 L290 226" stroke="#f1c9a5" stroke-width="8" stroke-linecap="round"/><path d="M290 226 L312 196" stroke="#40505c" stroke-width="3"/>
<rect x="302" y="170" width="22" height="36" rx="4" fill="#0b1622" transform="rotate(20 313 188)"/>
<g class="sa-live"><rect x="330" y="150" width="40" height="18" rx="5" fill="#ff3b5c"/><text x="350" y="164" font-family="Heebo,Arial" font-weight="900" font-size="12" fill="#fff" text-anchor="middle">LIVE</text></g></g>
<g class="sa-bubble"><rect x="60" y="70" width="270" height="62" rx="18" fill="#fff" stroke="#C9A86A" stroke-width="3"/><path d="M220 130l14 26 6-28z" fill="#fff"/>
<text x="195" y="99" {T} font-weight="900" font-size="20" fill="#0b1622">מוצ׳ילרים, חוזרים לאילת?</text>
<text x="195" y="122" {T} font-weight="700" font-size="15" fill="#1d6f93">נוף מהמם, מיטה נוחה. מה רע?</text></g>
<g class="sa-pack"><g><circle cx="470" cy="262" r="14" fill="#e0b08a"/><path d="M455 300q0-24 15-24t15 24v40h-30z" fill="#f2b33d"/><rect x="480" y="270" width="26" height="46" rx="10" fill="#4a7a3a"/><rect x="458" y="340" width="9" height="40" rx="4" fill="#40505c"/><rect x="474" y="340" width="9" height="40" rx="4" fill="#40505c"/></g>
<g><circle cx="540" cy="266" r="13" fill="#c98f6a"/><path d="M526 302q0-22 14-22t14 22v38h-28z" fill="#e46b8f"/><rect x="550" y="274" width="24" height="44" rx="10" fill="#1d6f93"/><rect x="528" y="340" width="9" height="40" rx="4" fill="#40505c"/><rect x="543" y="340" width="9" height="40" rx="4" fill="#40505c"/></g></g>
<g class="sa-dream"><circle cx="520" cy="232" r="5" fill="#fff"/><circle cx="532" cy="216" r="8" fill="#fff"/>
<path d="M500 190 q-30 0 -24-28 q-4-30 30-28 q14-24 44-12 q34-8 40 22 q26 8 12 32 q-6 22-40 16 q-30 16-62-2z" fill="#fff"/>
<rect x="510" y="152" width="76" height="22" rx="4" fill="#C9A86A"/><rect x="506" y="166" width="84" height="16" rx="4" fill="#f8f3e8" stroke="#C9A86A" stroke-width="2"/><rect x="516" y="156" width="26" height="12" rx="5" fill="#fff"/>
<text x="580" y="148" font-family="Heebo,Arial" font-weight="900" font-size="14" fill="#8f7bd6">z z</text></g>
</g></svg>'''

ARM = f'''<svg class="id-svg am-svg" viewBox="0 0 820 430" role="img" aria-label="המחשה: תחרות אסטרלמטרי במרכז תל אביב, סידור מיטת מלון על זמן, ערימת כלים וחביתה עם מיליון תוספות">
<defs><linearGradient id="amSky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#bfe4f5"/><stop offset="1" stop-color="#f8f3e8"/></linearGradient>
<clipPath id="amClip"><rect width="820" height="430" rx="22"/></clipPath></defs>
<g clip-path="url(#amClip)">
<rect width="820" height="430" fill="url(#amSky)"/>
<g fill="#cfd9e0"><rect x="20" y="120" width="70" height="230"/><rect x="100" y="80" width="56" height="270"/><rect x="590" y="70" width="64" height="280"/><rect x="664" y="110" width="60" height="240"/><rect x="734" y="140" width="70" height="210"/>
<path d="M330 60 h40 v290 h-40z M380 46 l40 -6 v310 h-40z M430 64 h38 v286 h-38z" opacity=".75"/></g>
<rect y="340" width="820" height="90" fill="#e9dcc2"/><path d="M0 352 H820" stroke="#d8c7a4" stroke-width="3" stroke-dasharray="18 14"/>
<g class="am-sign"><rect x="250" y="26" width="320" height="60" rx="16" fill="#0b1622"/><rect x="258" y="34" width="304" height="44" rx="11" fill="none" stroke="#C9A86A" stroke-width="2"/>
<text x="410" y="66" {T} font-weight="900" font-size="32" fill="#f3dfa6">אסטרלמטרי</text>
<g fill="#C9A86A"><circle cx="270" cy="56" r="4" class="am-bulb b1"/><circle cx="550" cy="56" r="4" class="am-bulb b2"/></g></g>
<g class="am-bed"><rect x="300" y="250" width="220" height="70" rx="10" fill="#fff" stroke="#e6dfcf" stroke-width="3"/><rect x="300" y="236" width="220" height="24" rx="10" fill="#C9A86A"/>
<rect x="296" y="318" width="10" height="26" fill="#a8823f"/><rect x="514" y="318" width="10" height="26" fill="#a8823f"/><rect x="290" y="196" width="18" height="70" rx="6" fill="#a8823f"/>
<path d="M310 262 q100 18 200 0 v40 q-100 16 -200 0z" fill="#f8f3e8"/></g>
<g class="am-pillow"><rect x="330" y="200" width="56" height="28" rx="12" fill="#fff" stroke="#e6dfcf" stroke-width="2"/></g>
<rect x="400" y="224" width="56" height="24" rx="12" fill="#fff" stroke="#e6dfcf" stroke-width="2"/>
<g class="am-p1"><circle cx="560" cy="226" r="14" fill="#f1c9a5"/><path d="M546 262q0-24 14-24t14 24v44h-28z" fill="#e46b8f"/><path class="am-throw" d="M548 252 L520 224" stroke="#f1c9a5" stroke-width="7" stroke-linecap="round"/><rect x="548" y="306" width="9" height="36" rx="4" fill="#0b1622"/><rect x="563" y="306" width="9" height="36" rx="4" fill="#0b1622"/></g>
<g class="am-clock"><circle cx="640" cy="170" r="34" fill="#fff" stroke="#0b1622" stroke-width="5"/><rect x="633" y="128" width="14" height="10" rx="3" fill="#0b1622"/>
<path class="am-hand" d="M640 170 V146" stroke="#e46b8f" stroke-width="4" stroke-linecap="round"/><circle cx="640" cy="170" r="4" fill="#0b1622"/></g>
<g class="am-waiter"><circle cx="170" cy="234" r="14" fill="#c98f6a"/><path d="M156 270q0-24 14-24t14 24v44h-28z" fill="#1d6f93"/><rect x="158" y="314" width="9" height="30" rx="4" fill="#0b1622"/><rect x="173" y="314" width="9" height="30" rx="4" fill="#0b1622"/>
<path d="M182 262 L210 244" stroke="#c98f6a" stroke-width="7" stroke-linecap="round"/>
<g class="am-plates"><rect x="196" y="234" width="50" height="8" rx="4" fill="#fff" stroke="#9aa6af"/><rect x="198" y="224" width="46" height="8" rx="4" fill="#fff" stroke="#9aa6af"/><rect x="194" y="214" width="50" height="8" rx="4" fill="#fff" stroke="#9aa6af"/><rect x="200" y="204" width="44" height="8" rx="4" fill="#fff" stroke="#9aa6af"/><rect x="196" y="194" width="48" height="8" rx="4" fill="#fff" stroke="#9aa6af"/><rect x="202" y="184" width="42" height="8" rx="4" fill="#fff" stroke="#9aa6af"/></g></g>
<g class="am-pan"><rect x="40" y="300" width="70" height="14" rx="6" fill="#40505c"/><rect x="108" y="304" width="40" height="6" rx="3" fill="#40505c"/>
<g class="am-egg"><ellipse cx="75" cy="292" rx="26" ry="9" fill="#fff"/><circle cx="75" cy="291" r="7" fill="#f2b33d"/><circle cx="62" cy="290" r="2" fill="#5d8747"/><circle cx="88" cy="293" r="2" fill="#e46b8f"/><circle cx="70" cy="296" r="2" fill="#5d8747"/></g></g>
<g class="am-kids"><circle cx="40" cy="364" r="10" fill="#e0b08a"/><circle cx="66" cy="370" r="9" fill="#c98f6a"/><circle cx="92" cy="364" r="10" fill="#f1c9a5"/><circle cx="118" cy="372" r="9" fill="#e0b08a"/>
<path d="M30 356l-6-12M50 356l6-12M82 356l-6-12M102 356l6-12" stroke="#40505c" stroke-width="3" stroke-linecap="round"/></g>
<g class="am-crowd" fill="#0b1622" opacity=".18"><circle cx="640" cy="372" r="16"/><circle cx="680" cy="368" r="18"/><circle cx="720" cy="374" r="15"/><circle cx="760" cy="368" r="18"/><circle cx="800" cy="374" r="15"/></g>
<g class="am-cam"><rect x="700" y="300" width="34" height="22" rx="4" fill="#0b1622"/><circle cx="717" cy="311" r="6" fill="#3aa6c9"/><rect x="726" y="296" width="8" height="5" fill="#0b1622"/></g>
</g></svg>'''

IDEAS = [
    ('01', '🚁', 'רחפן גיוס <em>מעל הטיילת</em>',
     'רחפן עם שלט <b>״אסטרל מגייסים עובדים!״</b> טס בין המלונות באילת. אורחים מצלמים אותו בעצמם, והתוכן מגיע לסושיאל, ואולי גם לחדשות.',
     [('📸', 'מצטלם לבד, ומייצר תוכן אורגני'), ('😄', 'קורץ, מצחיק וזכיר')], drone),
    ('02', '🎒', 'שליח אסטרל <em>בדרום אמריקה</em>',
     'שת״פ עם משפיען שמטייל בדרום אמריקה ומשדל מוצ׳ילרים ישראלים לחזור לארץ ולבוא לעבוד באסטרל. <b>נוף מהמם, ומיטה הרבה יותר נוחה. מה רע?</b>',
     [('🎓', 'פונה בדיוק לקהל של אחרי צבא וטיול'), ('🌄', 'תוכן עם נוף שעוצר את הגלילה')], SAM),
    ('03', '🛏️', '<em>אסטרלמטרי</em> במרכז ת״א',
     'מניחים מיטת מלון במרכז תל אביב, ועוברים ושבים מאותגרים: <b>לסדר את המיטה על זמן</b>, להעביר ערימת כלים, ולהכין חביתה עם מיליון תוספות למיליון ילדים.',
     [('⏱️', 'תחרות שכיף לצלם ולשתף'), ('📰', 'פעילות שמעולה גם ליח״צ')], ARM),
]
cards = ''
for i, (n, emo, h, ptxt, chips, art) in enumerate(IDEAS):
    ch = ''.join(f'<li><i aria-hidden="true">{e}</i>{c}</li>' for e, c in chips)
    cards += (f'<div class="id-card id3 reveal d{i + 2}"><div class="id-art3">{art}</div>'
              f'<span class="id-badge">רעיון {n} <span aria-hidden="true">{emo}</span></span>'
              f'<h3>{h}</h3><p>{ptxt}</p><ul class="id-chips">{ch}</ul></div>')
new_sec, k = re.subn(r'<div class="id-grid">.*?</svg></div></div>', '<div class="id-grid3">' + cards + '</div>', sec, flags=re.S)
assert k == 1
s = s.replace(sec, new_sec)

CSS = '''
.id-grid3{display:grid;grid-template-columns:repeat(3,1fr);gap:clamp(18px,2vw,30px);margin-top:clamp(26px,4vh,40px);align-items:start}
#hr-ideas .id-card.id3{padding:12px 12px 16px;transform:rotate(-1deg)}
#hr-ideas .id-card.id3:nth-child(2){transform:rotate(1deg)}
#hr-ideas .id-card.id3:hover{transform:rotate(0) translateY(-6px) scale(1.03);z-index:3}
.id-art3{line-height:0;border-radius:14px;overflow:hidden}
.id-art3 .id-svg{width:100%;height:auto;max-height:none;border-radius:14px;box-shadow:none;display:block}
#hr-ideas .id3 .id-badge{top:-14px;right:18px;font-size:13px}
#hr-ideas .id3 h3{font-size:clamp(19px,1.6vw,24px);margin:12px 6px 6px}
#hr-ideas .id3 p{font-size:14px;line-height:1.6;margin:0 6px}
#hr-ideas .id3 .id-chips{margin:10px 4px 0;gap:6px}
#hr-ideas .id3 .id-chips li{font-size:13.5px;padding:6px 10px}
#hr-ideas .id3 .id-chips i{font-size:17px}
.sa-llama-head{transform-box:fill-box;transform-origin:30% 100%;animation:saNod 2.4s ease-in-out infinite}
@keyframes saNod{0%,100%{transform:rotate(0)}50%{transform:rotate(-7deg)}}
.sa-live{animation:drLed 1.2s steps(2) infinite}
.sa-bubble{transform-box:fill-box;transform-origin:70% 100%;animation:drPop 2.2s ease-in-out infinite}
.sa-dream{animation:saFloat 3s ease-in-out infinite alternate}@keyframes saFloat{from{transform:translateY(4px)}to{transform:translateY(-6px)}}
.sa-pack{animation:saWalk .9s ease-in-out infinite alternate}@keyframes saWalk{from{transform:translateY(0)}to{transform:translateY(-3px)}}
.am-hand{transform-box:view-box;transform-origin:640px 170px;animation:amTick 3s steps(12) infinite}@keyframes amTick{to{transform:rotate(360deg)}}
.am-pillow{transform-box:fill-box;transform-origin:center;animation:amPillow 2.4s ease-in-out infinite}
@keyframes amPillow{0%,100%{transform:translate(0,0) rotate(0)}40%{transform:translate(20px,-40px) rotate(-25deg)}70%{transform:translate(40px,22px) rotate(0)}}
.am-plates{transform-box:fill-box;transform-origin:50% 100%;animation:amWobble 1.1s ease-in-out infinite alternate}@keyframes amWobble{from{transform:rotate(-5deg)}to{transform:rotate(5deg)}}
.am-egg{transform-box:fill-box;transform-origin:center;animation:amFlip 1.8s ease-in-out infinite}
@keyframes amFlip{0%,100%{transform:translateY(0) rotate(0)}45%{transform:translateY(-60px) rotate(180deg)}70%{transform:translateY(0) rotate(360deg)}}
.am-kids{animation:saWalk .5s ease-in-out infinite alternate}
.am-bulb{animation:festTw 1.2s ease-in-out infinite}.am-bulb.b2{animation-delay:.6s}
@media (prefers-reduced-motion:reduce){#hr-ideas *{animation:none!important}}
'''
i = s.rfind('</style>')
s = s[:i] + CSS + s[i:]
open(p, 'w', encoding='utf-8').write(s)
print('ok')
