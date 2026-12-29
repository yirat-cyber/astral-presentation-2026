"""Meta figures -> Jan 1 - Dec 28, both years (pulled 29.12.2026). Usage: python3 -I tools/hr_update_paid_dec.py index.html
Ads Manager, Astral - HR (every campaign summed, equals the account total):
  2025: 95,319.76 | boost 137 campaigns 45,843.73 | recruitment 49,476.03 | WhatsApp conversations 4,742 | link clicks 31,828
        (29-31.12.2025 added only 419 more; included in the 2025 cost per inquiry, whose inquiries cover the full year)
  2026: 130,713.45 | boost 179 campaigns 39,160.53 | recruitment 91,552.92 | conversations 6,965 | link clicks 93,138
Business Suite, feed posts IG+FB (2025 = saved Jan-Nov values + posts of 1-28.12.2025; 2026 pulled in full):
  2025: views 4,284,653 / ads 3,989,692; interactions 26,594 / 24,886; shares 763 / 530; follows 71 / 9
  2026: views 2,832,157 / ads 2,181,996; interactions 37,613 / 29,534; shares 3,832 / 411; follows 180 / 5
  Instagram feed organic reach: 41,358 (38,104 + 3,254) -> 178,716
"""
import re, sys
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
L = '\u200e'
A = dict(tot=95319.76, bo=45843.73, n=137, rec=49476.03, wa=4742, lk=31828, v=4284653-3989692, it=26594, ia=24886, sh=763-530, fo=71-9, re=41358, lead=1842, rec_y=49476.03+418.83)
B = dict(tot=130713.45, bo=39160.53, n=179, rec=91552.92, wa=6965, lk=93138, v=2832157-2181996, it=37613, ia=29534, sh=3832-411, fo=180-5, re=178716, lead=4408, rec_y=91552.92)
pc = lambda a, b: f'{L}{(b/a-1)*100:+.0f}%'
x = lambda a, b: f'פי {b/a:.1f}'
k = lambda v: f'{v/1000:.0f} אלף'
row = lambda a, b, c: f'<td class="y25">{a}</td><td class="y26">{b}</td><td><span class="chg">{c}'
def edit(sid, reps):
    global s
    m = re.search(rf'<section\b[^>]*id="{sid}".*?</section>', s, re.S); t = m.group(0)
    for a, b in reps:
        assert t.count(a) == 1, (sid, t.count(a), a)
        t = t.replace(a, b)
    s = s[:m.start()] + t + s[m.end():]
c25, c26 = A['tot']/A['lk'], B['tot']/B['lk']
i25, i26 = A['bo']/A['ia'], B['bo']/B['ia']
l25, l26 = A['rec_y']/A['lead'], B['rec_y']/B['lead']
b25, b26 = A['bo']/A['tot'], B['bo']/B['tot']
e25, e26 = (A['it']-A['ia'])/A['v'], (B['it']-B['ia'])/B['v']
o25, o26 = A['it']-A['ia'], B['it']-B['ia']
print(c25, c26, i25, i26, l25, l26, b25, b26, e25, e26, o25, o26, B['re']/A['re'], B['lk']/A['lk'], B['sh']/A['sh'], B['fo']/A['fo'], A['v'], B['v'])
JN, JD, D = 'ינואר–נובמבר', 'ינואר–דצמבר', '1.1–28.12 בכל שנה'
boost_drop = f"{(1-B['bo']/A['bo'])*100:.0f}%"
eng = f"{(B['it']/A['it']-1)*100:.0f}%"
edit('hero', [(f'{JN}</div>', f'{JD}</div>')])
edit('hr-budget', [
    (f'המדיה הממומנת · {JN}', f'המדיה הממומנת · {JD}'),
    ('ל־120 אלף ₪ (86 אלף ₪ ב־2025)', f"ל־{k(B['tot'])} ₪ ({k(A['tot'])} ₪ ב־2025)"),
    ('ו־70% ממנו', f'ו־{(1-b26)*100:.0f}% ממנו'), ('עלתה ב־32%', f'עלתה ב־{eng}'),
    ('style="width:51%">קידום פוסטים 51%', f'style="width:{b25*100:.0f}%">קידום פוסטים {b25*100:.0f}%'),
    ('style="width:49%">גיוס 49%', f'style="width:{100-b25*100:.0f}%">גיוס {100-b25*100:.0f}%'),
    ('style="width:30%">קידום פוסטים 30%', f'style="width:{b26*100:.0f}%">קידום פוסטים {b26*100:.0f}%'),
    ('style="width:70%">גיוס 70%', f'style="width:{100-b26*100:.0f}%">גיוס {100-b26*100:.0f}%'),
    (row('44 אלף ₪', '36 אלף ₪', L+'-18%'), row(k(A['bo'])+' ₪', k(B['bo'])+' ₪', pc(A['bo'], B['bo']))),
    (row('128', '162', L+'+27%'), row(A['n'], B['n'], pc(A['n'], B['n']))),
    (row('₪343', '₪223', L+'-35%'), row(f"₪{A['bo']/A['n']:.0f}", f"₪{B['bo']/B['n']:.0f}", pc(A['bo']/A['n'], B['bo']/B['n']))),
    (row('25,621', '33,929', L+'+32%'), row(f"{A['it']:,}", f"{B['it']:,}", pc(A['it'], B['it']))),
    (row('₪1.83', '₪1.38', L+'-25%'), row(f'₪{i25:.2f}', f'₪{i26:.2f}', pc(i25, i26))),
    (row('42 אלף ₪', '84 אלף ₪', 'פי 2'), row(k(A['rec'])+' ₪', k(B['rec'])+' ₪', pc(A['rec'], B['rec']))),
    (row('4,068', '6,397', L+'+57%'), row(f"{A['wa']:,}", f"{B['wa']:,}", pc(A['wa'], B['wa']))),
    (row('30 אלף', '92 אלף', 'פי 3'), row(k(A['lk']), k(B['lk']), x(A['lk'], B['lk']))),
    (row('₪2.86', '₪1.32', L+'-54%'), row(f'₪{c25:.2f}', f'₪{c26:.2f}', pc(c25, c26))),
    (f'Meta Business Suite · {JN}.', f'Meta Business Suite · {D}.'),
])
edit('hr-organic', [
    ('ירד ב־18%', f'ירד ב־{boost_drop}'), ('התוכן הגיע כמעט לפי 5 אנשים', f"התוכן הגיע ל{x(A['re'], B['re'])} אנשים"),
    ('הקהל מגיב פי 5 יותר', 'הקהל מגיב כמעט פי 5 יותר'),
    (f'<th>{JN} 2025</th><th>{JN} 2026</th>', f'<th>{JD} 2025</th><th>{JD} 2026</th>'),
    (row('38 אלף', '176 אלף', 'פי 4.6'), row(k(A['re']), k(B['re']), x(A['re'], B['re']))),
    (row('273 אלף', '613 אלף', 'פי 2.2'), row(k(A['v']), k(B['v']), x(A['v'], B['v']))),
    (row('1,640', '7,700', 'פי 4.7'), row(f'{o25:,}', f'{o26:,}', x(o25, o26))),
    (row('227', '3,391', 'פי 15'), row(A['sh'], f"{B['sh']:,}", f"פי {B['sh']/A['sh']:.0f}")),
    (row('62', '160', 'פי 2.6'), row(A['fo'], B['fo'], x(A['fo'], B['fo']))),
    (row('0.60%', '1.26%', 'פי 2.1'), row(f'{e25:.2%}', f'{e26:.2%}', x(e25, e26))),
    ('Meta Business Suite · ', f'Meta Business Suite · {D} · '),
])
edit('hr-results', [
    ('בתקציב גיוס של 84 אלף ₪ בינואר–נובמבר (42 אלף ₪ ב־2025).', f"בתקציב גיוס של {k(B['rec'])} ₪ ({k(A['rec'])} ₪ ב־2025)."),
    ('6,397 שיחות וואטסאפ עם מועמדים בינואר–נובמבר 2026.', f"{B['wa']:,} שיחות וואטסאפ עם מועמדים ב־2026."),
    ('כ־21 ₪</div>', f'כ־{l26:.0f} ₪</div>'),
    ('ירידה של כ־33% (כ־32 ₪ ב־2025)', f'ירידה של כ־{(1-l26/l25)*100:.0f}% (כ־{l25:.0f} ₪ ב־2025)'),
    ('92 אלף</div><div class="ml">כניסות לאתר המשרות, פי 3 מ־2025, בעלות נמוכה ב־54% לכניסה',
     f"{k(B['lk'])}</div><div class=\"ml\">כניסות לאתר המשרות, {x(A['lk'], B['lk'])} מ־2025, בעלות נמוכה ב־{(1-c26/c25)*100:.0f}% לכניסה"),
    ('Meta Ads Manager, ינואר–נובמבר. עלות לפנייה: תקציב הגיוס חלקי הפניות בינואר–נובמבר, הערכה.', f'Meta Ads Manager, {D}. עלות לפנייה: תקציב הגיוס חלקי הפניות, הערכה.'),
])
edit('hr-conclusions', [
    ('<span class="cc-v">פי 4.6</span>', f"<span class=\"cc-v\">{x(A['re'], B['re'])}</span>"),
    ('176 אלף איש באורגני, כשתקציב קידום הפוסטים ירד ב־18%.', f"{k(B['re'])} איש באורגני, כשתקציב קידום הפוסטים ירד ב־{boost_drop}."),
    ('3,391 שיתופים מול 227.', f"{B['sh']:,} שיתופים מול {A['sh']}."),
    ('&#x200e;-54%', f'&#x200e;-{(1-c26/c25)*100:.0f}%'),
    ('<bdi>2.86 ₪</bdi> ל־<bdi>1.32 ₪</bdi>, והכניסות עלו פי 3.', f"<bdi>{c25:.2f} ₪</bdi> ל־<bdi>{c26:.2f} ₪</bdi>, והכניסות עלו {x(A['lk'], B['lk'])}."),
])
assert 'ינואר–נובמבר' not in s, [s[m.start()-80:m.end()+40] for m in re.finditer('ינואר–נובמבר', s)]
open(p, 'w', encoding='utf-8').write(s)
