"""Full-year leads update (Astral report received 28.12.2026): slides hr-results, hr-funnel, hr-tools, hr-conclusions.
Usage: python3 -I tools/hr_leads_fullyear.py index.html
Totals are summed from the monthly columns: the report's own annual column (AL) adds December HIRES (AJ)
instead of December inquiries (AI) in most rows, so it shows 3,959 for social instead of 4,408.
"""
import re, sys
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
MON = 'ינואר פברואר מרץ אפריל מאי יוני יולי אוגוסט ספטמבר אוקטובר נובמבר דצמבר'.split()
Y25 = [52, 79, 82, 24, 71, 126, 223, 136, 62, 104, 362, 521]
Y26 = [512, 289, None, 366, 449, 334, 328, 362, 176, 332, 809, 451]
# tool: (inq25, hired25), (inq26, hired26), Jan-Dec
T = [('פייסבוק ואינסטגרם', 'שנה שעברה כללה גם את אתר החברה בינואר–אפריל', (sum(Y25), 54), (sum(x or 0 for x in Y26), 48)),
     ('סחבק', 'ב־2025 פעל רק מספטמבר', (212, 6), (928, 7)),
     ('JobMaster', '', (401, 9), (304, 7)),
     ('Alljobs', '', (616, 4), (167, 2)),
     ('לינקדאין', '', (35, 0), (106, 0))]
t25, t26 = T[0][2][0], T[0][3][0]
assert (t25, t26) == (1842, 4408)
i25, h25, i26, h26 = (sum(t[a][b] for t in T) for a, b in ((2, 0), (2, 1), (3, 0), (3, 1)))
X = f'פי {t26 / t25:.1f}'
n25, n26 = sum(Y25[:11]), sum(x or 0 for x in Y26[:11])
c25, c26 = 42028 / n25, 84353 / n26          # Meta recruitment budget Jan-Nov / inquiries Jan-Nov
print(X, n25, n26, c25, c26, c26 / c25 - 1, i25, i26, h25, h26, 48 / h26, 54 / h25, t26 / i26)

def edit(sid, reps):
    global s
    m = re.search(rf'<section\b[^>]*id="{sid}".*?</section>', s, re.S); t = m.group(0)
    for a, b in reps:
        n = t.count(a) if isinstance(a, str) else len(a.findall(t))
        assert n == 1, (sid, n, a)
        t = t.replace(a, b) if isinstance(a, str) else a.sub(lambda _: b, t)
    s = s[:m.start()] + t + s[m.end():]
R = lambda x: re.compile(x, re.S)
DEC = 'דצמבר 2026 לפי הדוח שהתקבל ב־28.12.'

edit('hr-results', [
    ('התוצאה · ינואר–אוקטובר 2026 · לפי דוח הגיוס', 'התוצאה · 2026 · לפי דוח הגיוס'),
    ('<div class="big">2,975</div>', f'<div class="big">{t26:,}</div>'),
    ('<p>בתקציב גיוס של 75 אלף ₪ (39 אלף ₪ ב־2025).</p>', '<p>בתקציב גיוס של 84 אלף ₪ בינואר–נובמבר (42 אלף ₪ ב־2025).</p>'),
    ('פי 3.1</div><div class="ml">יותר פניות של מועמדים מאשר ב־2025 (959)', f'{X}</div><div class="ml">יותר פניות של מועמדים מאשר ב־2025 ({t25:,})'),
    ('כ־25 ₪</div><div class="ml">עלות לפנייה של מועמד, ירידה של כ־38% (כ־41 ₪ ב־2025)',
     f'כ־{c26:.0f} ₪</div><div class="ml">עלות לפנייה של מועמד, ירידה של כ־{1 - c26 / c25:.0%} (כ־{c25:.0f} ₪ ב־2025)'),
    (R(r'<p class="org-src.*?</p>'), '<p class="org-src reveal d5">מקור: דוח הגיוס של אסטרל, שורת ״פייסבוק/אינסטגרם״, ינואר–דצמבר (במרץ 2026 לא דווחו נתונים). '
     + DEC + ' תקציב, שיחות וכניסות לאתר: Meta Ads Manager, ינואר–נובמבר. עלות לפנייה: תקציב הגיוס חלקי הפניות בינואר–נובמבר, הערכה.</p>'),
])

pk = max(x for x in Y25 + Y26 if x)
bar = lambda c, v: f'<div class="fn-bar {c}" style="width:{(v or 0) / pk * 100:.1f}%"></div>'
rows = ''.join(f'<tr><th>{m}</th><td class="y25">{a}</td><td class="y26">{b if b else "<span class=" + chr(34) + "fn-na" + chr(34) + ">לא דווח</span>"}</td>'
               f'<td class="fn-bars">{bar("b25", a)}{bar("b26", b)}</td></tr>' for m, a, b in zip(MON, Y25, Y26))
rows += f'<tr class="hl"><th>סה״כ</th><td class="y25">{t25:,}</td><td class="y26">{t26:,}</td><td><span class="chg">{X}</span></td></tr>'
edit('hr-funnel', [
    ('פייסבוק ואינסטגרם · ינואר–אוקטובר</div>', 'פייסבוק ואינסטגרם · ינואר–דצמבר</div>'),
    ('פי 3 יותר מועמדים פנו אלינו דרך הסושיאל', f'{X} יותר מועמדים פנו אלינו דרך הסושיאל'),
    (R(r'<tbody>.*?</tbody>'), f'<tbody>{rows}</tbody>'),
    ('<b>ינואר–אוקטובר · 2025 מול 2026</b>', '<b>ינואר–דצמבר · 2025 מול 2026</b>'),
    ('<div class="fn-big"><bdi>2,975</bdi>', f'<div class="fn-big"><bdi>{t26:,}</bdi>'),
    ('לעומת <bdi>959</bdi>', f'לעומת <bdi>{t25:,}</bdi>'),
    ('</div>\n<span class="chg">פי 3.1</span>', f'</div>\n<span class="chg">{X}</span>'),
    ('במרץ 2026 לא דווחו נתונים.', 'במרץ 2026 לא דווחו נתונים. ' + DEC),
])

def tr(i, t):
    n, sm, a, b = t
    return (f'<tr{" class=hl" if i == 0 else ""}><th>{n}{"<small>" + sm + "</small>" if sm else ""}</th><td class="y25">{a[0]:,}</td>'
            f'<td class="y26">{b[0]:,}<div class="tl-bar"><i style="width:{b[0] / t26 * 100:.1f}%"></i></div></td><td class="y25">{a[1]}</td><td class="y26">{b[1]}</td></tr>')
edit('hr-tools', [
    ('לפי כלי · ינואר–אוקטובר', 'לפי כלי · ינואר–דצמבר'),
    (R(r'<tbody>.*?</tbody>'), '<tbody>' + ''.join(tr(i, t) for i, t in enumerate(T)) + '</tbody>'),
    (R(r'<tfoot>.*?</tfoot>'), f'<tfoot><tr><th>סה״כ הכלים הדיגיטליים</th><td class="y25">{i25:,}</td><td class="y26">{i26:,}</td><td class="y25">{h25}</td><td class="y26">{h26}</td></tr></tfoot>'),
    ('<bdi>7</bdi> מכל <bdi>10</bdi>', '<bdi>3</bdi> מכל <bdi>4</bdi>'),
    ('<bdi>36</bdi> מתוך <bdi>51</bdi>. גם ב־2025: <bdi>42</bdi> מתוך <bdi>58</bdi>', f'<bdi>48</bdi> מתוך <bdi>{h26}</bdi>. גם ב־2025: <bdi>54</bdi> מתוך <bdi>{h25}</bdi>'),
    ('<bdi>2,975</bdi> <span class="tl-chg">פי 3.1</span>', f'<bdi>{t26:,}</bdi> <span class="tl-chg">{X}</span>'),
    ('<bdi>70%</bdi>', f'<bdi>{t26 / i26:.0%}</bdi>'),
    ('לעומת <bdi>959</bdi> ב־2025', f'לעומת <bdi>{t25:,}</bdi> ב־2025'),
    ('ולכן 2026 כוללת 9 חודשים מדווחים.', 'ולכן 2026 כוללת 11 חודשים מדווחים. ' + DEC),
])
edit('hr-conclusions', [
    ('<span class="cc-v">פי 3.1</span>', f'<span class="cc-v">{X}</span>'),
    ('<bdi>2,975</bdi> פניות מפייסבוק ואינסטגרם, מול <bdi>959</bdi> ב־2025 (ינואר–אוקטובר).', f'<bdi>{t26:,}</bdi> פניות מפייסבוק ואינסטגרם, מול <bdi>{t25:,}</bdi> ב־2025.'),
])
open(p, 'w', encoding='utf-8').write(s)
