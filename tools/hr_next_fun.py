"""Slide 29 (hr-next): festive redesign. Usage: python3 -I hr_next_fun.py index.html"""
import re, sys
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
m = re.search(r'(<section class="slide sand hrx" id="hr-next"[^>]*>.*?<div class="wrap">).*?(</div><span class="slide-page-number")', s, re.S)
built = [('🌟', 'העובדים הפכו <b>לפנים של Astral HR</b>', 'b1'),
         ('🚀', 'הקידום ברשת הוא כבר לא הבטחה, אלא <b>סיפור עם שמות ופנים</b>', 'b2'),
         ('🙋', 'הפיד מביא <b>אלפי מועמדים</b> שרוצים להיות חלק מהרשת', 'b3'),
         ('🎬', '<b>שגרירים מהשטח</b> שמצלמים בעצמם את הסרטונים המובילים בעמוד', 'b4')]
nxt = [('🎵', 'להיכנס בכוח לטיקטוק', 'תקציב קידום לחשבון הגיוס, שם אינטראקציה זולה פי 2.4 ממטא'),
       ('💬', 'גיוס דרך וואטסאפ', 'להוביל את הקמפיינים לוואטסאפ ולא לטופס במערכת אדם: בתקופת הוואטסאפ גויסו בממוצע 67% יותר עובדים בחודש'),
       ('⭐', 'פרצופים מוכרים לצד העובדים', 'לחזק את המיתוג מעסיק עם פרצופים מוכרים: ישרוטל כבר עשו את זה בעבר עם דה כהן ומאסטר אוהד'),
       ('📈', 'למדוד את ההשפעה', 'יחד עם HR, על שימור העובדים')]
tiles = ''.join(f'<li class="nx-tile {c}"><span class="nx-emo" aria-hidden="true">{e}</span><p>{t}</p></li>' for e, t, c in built)
steps = ''.join(f'<li class="nx-step"><span class="nx-num">{i+1:02d}</span><span class="nx-ico" aria-hidden="true">{e}</span><div><b>{h}</b><span>{d}</span></div></li>' for i, (e, h, d) in enumerate(nxt))
body = f'''
<div class="kick reveal">לסיכום</div>
<h2 class="nx-title reveal d1"><span class="id-sp sp1">✦</span><span class="id-sp sp3">✧</span>מותג מעסיק <em>שעובדים גאים בו</em></h2>
<div class="nx-grid">
<div class="nx-built reveal d2"><h3><span class="nx-tag">2026</span> מה בנינו</h3><ul class="nx-tiles">{tiles}</ul></div>
<div class="nx-next reveal d3"><span class="nx-conf" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i></span><h3><span class="nx-tag gold">2027</span> מה הלאה <span class="nx-rocket" aria-hidden="true">🚀</span></h3><ol class="nx-steps">{steps}</ol></div>
</div>
'''
s = s[:m.start()] + m.group(1) + body + m.group(2) + s[m.end():]
css = '''
#hr-next .nx-title{position:relative;display:inline-block;font-size:clamp(40px,4.4vw,68px);font-weight:900;line-height:1.1}
#hr-next .nx-title em{font-style:normal;background:linear-gradient(100deg,#a8823f 0%,#e9cf8f 35%,#b8913f 55%,#f3dfa6 75%,#a8823f 100%);background-size:220% 100%;-webkit-background-clip:text;background-clip:text;color:transparent;animation:festShine 5s linear infinite}
.nx-grid{display:grid;grid-template-columns:1fr 1.15fr;gap:clamp(18px,2.2vw,32px);margin-top:clamp(20px,3.4vh,36px);align-items:stretch}
.nx-built h3,.nx-next h3{display:flex;align-items:center;gap:10px;font-size:clamp(20px,1.8vw,26px);font-weight:900;margin:0 0 14px}
.nx-tag{font-size:13px;font-weight:800;padding:4px 12px;border-radius:999px;background:#0b1622;color:#f3dfa6;letter-spacing:.5px}
.nx-tag.gold{background:#f3dfa6;color:#0b1622}
.nx-tiles{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:1fr 1fr;gap:12px}
.nx-tile{position:relative;border-radius:18px;padding:16px 16px 14px;box-shadow:0 10px 24px rgba(11,22,34,.10);transition:transform .3s cubic-bezier(.3,1.6,.5,1)}
.nx-tile:nth-child(odd){transform:rotate(-1.4deg)}.nx-tile:nth-child(even){transform:rotate(1.2deg)}
.nx-tile:hover{transform:rotate(0) scale(1.06);z-index:2}
.nx-tile.b1{background:#fff4d6}.nx-tile.b2{background:#e3f3f8}.nx-tile.b3{background:#fde6ec}.nx-tile.b4{background:#ece6fb}
.nx-emo{display:inline-grid;place-items:center;width:46px;height:46px;border-radius:50%;background:#fff;font-size:24px;box-shadow:0 4px 10px rgba(11,22,34,.10);margin-bottom:8px;animation:nxBob 3s ease-in-out infinite}
.nx-tile.b2 .nx-emo{animation-delay:.4s}.nx-tile.b3 .nx-emo{animation-delay:.8s}.nx-tile.b4 .nx-emo{animation-delay:1.2s}
@keyframes nxBob{0%,100%{transform:translateY(0)}50%{transform:translateY(-5px)}}
.nx-tile p{margin:0;font-size:clamp(14px,1.1vw,16px);line-height:1.5;color:#3a4854}
.nx-tile p b{color:#0b1622}
.nx-next{position:relative;overflow:hidden;border-radius:24px;padding:22px 24px;background:radial-gradient(120% 90% at 100% 0%,#1d4f6e 0%,#0b1622 60%);color:#fff;box-shadow:0 18px 40px rgba(11,22,34,.28)}
.nx-next h3{color:#fff}
.nx-rocket{display:inline-block;animation:nxRocket 2.4s ease-in-out infinite}
@keyframes nxRocket{0%,100%{transform:translate(0,0) rotate(-45deg)}50%{transform:translate(4px,-6px) rotate(-45deg)}}
.nx-steps{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:10px;position:relative}
.nx-steps:before{content:"";position:absolute;right:21px;top:20px;bottom:20px;border-right:2px dashed rgba(243,223,166,.45)}
.nx-step{position:relative;display:grid;grid-template-columns:44px 36px 1fr;align-items:center;gap:10px;padding:10px 12px 10px 14px;margin-right:-4px;border-radius:14px;background:rgba(255,255,255,.06);transition:background .25s,transform .25s}
.nx-step:hover{background:rgba(243,223,166,.16);transform:translateX(-6px)}
.nx-num{display:grid;place-items:center;width:38px;height:38px;border-radius:50%;background:linear-gradient(135deg,#f3dfa6,#C9A86A);color:#0b1622;font-weight:900;font-size:15px;position:relative;z-index:1;box-shadow:0 0 0 4px #0b1622}
.nx-ico{font-size:24px;line-height:1}
.nx-step b{display:block;font-size:clamp(15px,1.25vw,18px);font-weight:800;color:#f3dfa6;margin-bottom:2px}
.nx-step div span{display:block;font-size:clamp(12.5px,.98vw,14px);line-height:1.45;color:rgba(255,255,255,.82)}
.nx-conf i{position:absolute;width:8px;height:14px;border-radius:2px;opacity:.85;animation:nxConf 6s linear infinite}
.nx-conf i:nth-child(1){left:8%;background:#f3dfa6;animation-delay:0s}.nx-conf i:nth-child(2){left:22%;background:#e46b8f;animation-delay:1.4s}
.nx-conf i:nth-child(3){left:36%;background:#3aa6c9;animation-delay:2.8s}.nx-conf i:nth-child(4){left:50%;background:#f2b33d;animation-delay:.7s}
.nx-conf i:nth-child(5){left:64%;background:#8e5bd6;animation-delay:2.1s}.nx-conf i:nth-child(6){left:78%;background:#f3dfa6;animation-delay:3.5s}
.nx-conf i:nth-child(7){left:90%;background:#e46b8f;animation-delay:4.2s}.nx-conf i:nth-child(8){left:14%;background:#3aa6c9;animation-delay:4.9s}
@keyframes nxConf{0%{top:-20px;transform:rotate(0)}100%{top:110%;transform:rotate(540deg)}}
.nx-conf{position:absolute;inset:0;pointer-events:none;opacity:.55}
@media (prefers-reduced-motion:reduce){#hr-next *{animation:none!important}}
'''
i = s.rfind('</style>'); s = s[:i] + css + s[i:]
open(p, 'w', encoding='utf-8').write(s); print('ok')
