"""Social vs the other digital recruitment tools: inquiries and actual hires, Jan-Oct 2025 vs 2026.
Inserted after hr-funnel. Usage: python3 -I tools/hr_add_tools.py "<deck html>"  (rebuilds if present)
Data: Astral HR report "דוחות שיווק לשנת 2026" (Dec 2026 copy), sheets ריכוז פניות / ריכוז פניות 2025.
2025 Jan-Apr social row = "אסטרל פייסבוק/אינסטגרם אתר חברה". March 2026 was not reported for any source.
Language campaigns (Arabic/Russian/English, Jun-Jul 2026: 920 inquiries, 0 hires) are reported separately and excluded.
"""
import re, sys

path = sys.argv[1]
s = open(path, encoding="utf-8").read()
if 'id="hr-tools"' in s:
    s = re.sub(r'<section\b[^>]*id="hr-tools".*?</section>\s*', '', s, flags=re.S)
    s = re.sub(r'<style>\s*/\* ===== HR · tools.*?</style>\s*', '', s, flags=re.S)

SIG = '<img class="agency-signature" src="media/8974e87165.svg" alt="לוגו משרד הפרסום">'
HRLOGO = '<img class="brand hr-brand" alt="Work at Astral Hotels" src="media/411ad1fcab.svg">'

# tool, (inquiries 2025, hired 2025), (inquiries 2026, hired 2026), Jan-Oct
TOOLS = [
    ("פייסבוק ואינסטגרם", (959, 42), (2975, 36)),
    ("סחבק", (87, 4), (856, 7)),
    ("JobMaster", (341, 9), (238, 6)),
    ("Alljobs", (548, 3), (166, 2)),
    ("לינקדאין", (35, 0), (33, 0)),
]
SOC = TOOLS[0]
inq26 = sum(t[2][0] for t in TOOLS); hir26 = sum(t[2][1] for t in TOOLS)
inq25 = sum(t[1][0] for t in TOOLS); hir25 = sum(t[1][1] for t in TOOLS)
share_h26 = SOC[2][1] / hir26
share_h25 = SOC[1][1] / hir25
share_i26 = SOC[2][0] / inq26
peak = max(t[2][0] for t in TOOLS)

def tr(name, a, b, hl=False):
    small = '<small>שנה שעברה כללה גם את אתר החברה בינואר–אפריל</small>' if hl else ''
    if name == "סחבק":
        small = '<small>ב־2025 פעל רק מספטמבר</small>'
    bar = f'<div class="tl-bar"><i style="width:{b[0] / peak * 100:.1f}%"></i></div>'
    return (f'<tr{" class=hl" if hl else ""}><th>{name}{small}</th>'
            f'<td class="y25">{a[0]:,}</td><td class="y26">{b[0]:,}{bar}</td>'
            f'<td class="y25">{a[1]}</td><td class="y26">{b[1]}</td></tr>')

rows = "".join(tr(n, a, b, i == 0) for i, (n, a, b) in enumerate(TOOLS))

slide = f'''<section class="slide sand hrx" id="hr-tools" data-dot="הסושיאל מול כלי הגיוס">{HRLOGO}{SIG}<div class="wrap">
<div class="kick reveal">פניות וגיוסים בפועל לפי כלי · ינואר–אוקטובר</div>
<h2 class="reveal d1">הסושיאל הוא כלי הגיוס הדיגיטלי המוביל של אסטרל</h2>
<div class="tl-grid">
<table class="org-t tl-t reveal d2">
<thead><tr><th rowspan="2">כלי</th><th colspan="2">פניות</th><th colspan="2">גויסו בפועל</th></tr>
<tr><th>2025</th><th>2026</th><th>2025</th><th>2026</th></tr></thead>
<tbody>{rows}</tbody>
<tfoot><tr><th>סה״כ הכלים הדיגיטליים</th><td class="y25">{inq25:,}</td><td class="y26">{inq26:,}</td><td class="y25">{hir25}</td><td class="y26">{hir26}</td></tr></tfoot>
</table>
<div class="tl-side reveal d3">
<div class="tl-box"><b>גיוסים בפועל · 2026</b>
<div class="tl-big"><bdi>7</bdi> מכל <bdi>10</bdi></div>
<div class="tl-lbl">עובדים שגויסו מפרסום דיגיטלי הגיעו מפייסבוק ואינסטגרם</div>
<div class="tl-was"><bdi>{SOC[2][1]}</bdi> מתוך <bdi>{hir26}</bdi>. גם ב־2025: <bdi>{SOC[1][1]}</bdi> מתוך <bdi>{hir25}</bdi></div></div>
<div class="tl-box light"><b>פניות · 2026</b>
<div class="tl-mid"><bdi>{SOC[2][0]:,}</bdi> <span class="tl-chg">פי {SOC[2][0] / SOC[1][0]:.1f}</span></div>
<div class="tl-lbl2"><bdi>{share_i26:.0%}</bdi> מכל הפניות מהכלים הדיגיטליים, לעומת <bdi>{SOC[1][0]:,}</bdi> ב־2025</div></div>
</div>
</div>
<p class="org-src reveal d4">מקור: דוח הגיוס של אסטרל. במרץ 2026 לא דווחו נתונים לאף כלי, ולכן 2026 כוללת 9 חודשים מדווחים. לא כולל קמפייני שפות (ערבית, רוסית, אנגלית), שמדווחים בנפרד. גויסו בפועל = ״התקבלו״ בדוח.</p>
</div></section>'''

CSS = '''<style>
/* ===== HR · tools (social vs other digital recruitment tools) ===== */
#hr-tools{padding-top:88px;padding-bottom:30px}
#hr-tools h2{font-size:clamp(28px,3vw,44px)}
.hrx .tl-grid{display:grid;grid-template-columns:1.55fr 1fr;gap:24px;margin-top:22px;align-items:stretch}
.hrx .tl-t{margin-top:0}
.hrx .tl-t thead th{padding:9px 14px}
.hrx .tl-t thead tr:first-child th{color:#0b1622;font-size:14px}
.hrx .tl-t thead tr:first-child th[colspan]{border-right:1px solid #e6dfcf}
.hrx .tl-t tbody th,.hrx .tl-t td{padding:10px 14px}
.hrx .tl-t tbody th{font-size:16px}
.hrx .tl-t .y26{font-size:18px}.hrx .tl-t .y25{font-size:15px}
.hrx .tl-t td:nth-child(2),.hrx .tl-t td:nth-child(4){border-right:1px solid #efe9dc}
.hrx .tl-bar{height:5px;background:#f3efe6;border-radius:3px;margin-top:5px;overflow:hidden}
.hrx .tl-bar i{display:block;height:100%;background:#C9A86A;border-radius:3px;margin-right:0}
.hrx .tl-t tfoot th,.hrx .tl-t tfoot td{border-top:2px solid #e6dfcf;padding:10px 14px;background:#faf7f0;text-align:center;font-size:14px}
.hrx .tl-t tfoot th{text-align:right;color:#4a5965}
.hrx .tl-t tfoot .y26{font-size:16px}
.hrx .tl-side{display:flex;flex-direction:column;gap:14px}
.hrx .tl-box{background:#0b1622;color:#fff;border-radius:16px;padding:22px 24px;display:flex;flex-direction:column;gap:6px;flex:1.3;justify-content:center}
.hrx .tl-box b{font-size:13px;color:#C9A86A;font-weight:700}
.hrx .tl-big{font-size:clamp(48px,5vw,76px);font-weight:800;line-height:1;color:#C9A86A}
.hrx .tl-lbl{font-size:18px;font-weight:700;line-height:1.35}
.hrx .tl-was{font-size:14px;color:#c9d3dc}
.hrx .tl-box.light{background:#fff;color:#0b1622;border:1px solid #e6dfcf;flex:1}
.hrx .tl-box.light b{color:#95743b}
.hrx .tl-mid{font-size:clamp(34px,3.2vw,48px);font-weight:800;line-height:1;display:flex;align-items:center;gap:12px}
.hrx .tl-chg{font-size:14px;font-weight:700;color:#95743b;background:rgba(201,168,106,.15);border:1px solid rgba(201,168,106,.45);border-radius:100px;padding:4px 12px}
.hrx .tl-lbl2{font-size:14px;color:#4a5965;line-height:1.45}
@media(max-width:900px){.hrx .tl-grid{grid-template-columns:1fr}.hrx .tl-t tbody th small{display:none}}
</style>'''

m = re.search(r'<section\b[^>]*id="hr-funnel".*?</section>', s, re.S)
s = s[:m.end()] + "\n\n" + slide + s[m.end():]

secs = list(re.finditer(r'<section\b.*?</section>', s, re.S))
total = len(secs)
out, last = [], 0
for i, m in enumerate(secs, 1):
    tx = re.sub(r'<span class="slide-page-number"[^>]*>.*?</span>', '', m.group(0))
    tx = tx[:-len("</section>")] + f'<span class="slide-page-number" aria-label="שקף {i} מתוך {total}">{i} / {total}</span></section>'
    out.append(s[last:m.start()] + tx)
    last = m.end()
s = "".join(out) + s[last:]
s = s.replace("</head>", CSS + "\n</head>", 1)
open(path, "w", encoding="utf-8").write(s)
print("slides:", total, "digital totals 25:", inq25, hir25, "26:", inq26, hir26, f"share hires {share_h25:.0%}/{share_h26:.0%} inq26 {share_i26:.0%}")
