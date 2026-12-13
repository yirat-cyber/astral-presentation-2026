"""Update Meta figures in the HR deck from Jan-Oct to Jan-Nov (2025 and 2026).
Usage: python3 -I tools/hr_update_nov.py "<deck html>"

Sources (pulled 13.12.2026):
  Ads Manager, account Astral - HR, Jan 1 - Nov 30:
    2025: total 85,940; Engagement (boost) 128 campaigns 43,912; other 42,028;
          messaging conversations 4,068 (spend 35,215); link clicks 30,027
    2026: total 120,483; Engagement 162 campaigns 36,130; other 84,353;
          messaging conversations 6,397 (spend 65,010); link clicks 91,501
  Business Suite, Work at Astral page, feed posts (no stories), IG+FB:
    2025: Jan-Oct values saved 10.11.2026 (Meta has since lost part of the
          "from ads" split for old posts) + Nov 2025 pulled now
          views 4,094,328 / from ads 3,821,414; interactions 25,621 / ads 23,982;
          shares 729 / ads 502; follows 71 / ads 9
    2026: views 2,714,319 / ads 2,101,259; interactions 33,929 / ads 26,201;
          shares 3,785 / ads 394; follows 165 / ads 5
    Instagram feed organic reach: 38,104 (2025), 175,742 (2026)
Recruitment-report slides (hr-funnel, hr-tools) and the Instagram competitor
slides stay Jan-Oct: no November 2026 report / recount yet.
"""
import re, sys

path = sys.argv[1]
s = open(path, encoding="utf-8").read()
L = "‎"
JO, JN = "ינואר–אוקטובר", "ינואר–נובמבר"


def sec_replace(sid, pairs):
    global s
    m = re.search(rf'<section\b[^>]*id="{sid}".*?</section>', s, re.S)
    sec = m.group(0)
    for a, b in pairs:
        if a not in sec:
            sys.exit(f"{sid}: not found: {a!r}")
        sec = sec.replace(a, b)
    s = s[:m.start()] + sec + s[m.end():]


# hero
sec_replace("hero", [(f'<div class="hero-period">{JO}</div>', f'<div class="hero-period">{JN}</div>')])

# budget
sec_replace("hr-budget", [
    (f"המדיה הממומנת · {JO}", f"המדיה הממומנת · {JN}"),
    ("סך התקציב: 79 אלף ₪ ב־2025, 104 אלף ₪ ב־2026", "סך התקציב: 86 אלף ₪ ב־2025, 120 אלף ₪ ב־2026"),
    ('style="width:28%">קידום פוסטים 28%', 'style="width:30%">קידום פוסטים 30%'),
    ('style="width:72%">גיוס 72%', 'style="width:70%">גיוס 70%'),
    ('<td class="y25">40 אלף ₪</td><td class="y26">30 אלף ₪</td><td><span class="chg">' + L + '-27%',
     '<td class="y25">44 אלף ₪</td><td class="y26">36 אלף ₪</td><td><span class="chg">' + L + '-18%'),
    ('<td class="y25">113</td><td class="y26">138</td><td><span class="chg">' + L + '+22%',
     '<td class="y25">128</td><td class="y26">162</td><td><span class="chg">' + L + '+27%'),
    ('<td class="y25">₪358</td><td class="y26">₪214</td><td><span class="chg">' + L + '-40%',
     '<td class="y25">₪343</td><td class="y26">₪223</td><td><span class="chg">' + L + '-35%'),
    ('<td class="y25">24,003</td><td class="y26">28,081</td><td><span class="chg">' + L + '+17%',
     '<td class="y25">25,621</td><td class="y26">33,929</td><td><span class="chg">' + L + '+32%'),
    ('<td class="y25">₪1.80</td><td class="y26">₪1.41</td><td><span class="chg">' + L + '-22%',
     '<td class="y25">₪1.83</td><td class="y26">₪1.38</td><td><span class="chg">' + L + '-25%'),
    ('<td class="y25">39 אלף ₪</td><td class="y26">75 אלף ₪</td><td><span class="chg">' + L + '+93%',
     '<td class="y25">42 אלף ₪</td><td class="y26">84 אלף ₪</td><td><span class="chg">פי 2'),
    ('<td class="y25">3,630</td><td class="y26">5,375</td><td><span class="chg">' + L + '+48%',
     '<td class="y25">4,068</td><td class="y26">6,397</td><td><span class="chg">' + L + '+57%'),
    ('<td class="y25">28 אלף</td><td class="y26">89 אלף</td><td><span class="chg">פי 3.1',
     '<td class="y25">30 אלף</td><td class="y26">92 אלף</td><td><span class="chg">פי 3'),
    ('<td class="y25">₪2.79</td><td class="y26">₪1.17</td><td><span class="chg">' + L + '-58%',
     '<td class="y25">₪2.86</td><td class="y26">₪1.32</td><td><span class="chg">' + L + '-54%'),
    ("ו־Meta Business Suite. מעורבות: אורגני וממומן יחד.",
     f"ו־Meta Business Suite · {JN}. מעורבות: אורגני וממומן יחד."),
])

# organic
sec_replace("hr-organic", [
    ("התקציב לקידום פוסטים ירד ב־27%, ובכל זאת התוכן הגיע כמעט לפי 5 אנשים, הקהל מגיב פי 5 יותר ומשתף את התוכן עם חברים פי 17 יותר.",
     "התקציב לקידום פוסטים ירד ב־18%, ובכל זאת התוכן הגיע כמעט לפי 5 אנשים, הקהל מגיב פי 5 יותר ומשתף את התוכן עם חברים פי 15 יותר."),
    (f"<th>{JO} 2025</th><th>{JO} 2026</th>", f"<th>{JN} 2025</th><th>{JN} 2026</th>"),
    ('<td class="y25">33 אלף</td><td class="y26">163 אלף</td><td><span class="chg">פי 4.9',
     '<td class="y25">38 אלף</td><td class="y26">176 אלף</td><td><span class="chg">פי 4.6'),
    ('<td class="y25">246 אלף</td><td class="y26">559 אלף</td><td><span class="chg">פי 2.3',
     '<td class="y25">273 אלף</td><td class="y26">613 אלף</td><td><span class="chg">פי 2.2'),
    ('<td class="y25">1,450</td><td class="y26">7,100</td><td><span class="chg">פי 4.9',
     '<td class="y25">1,640</td><td class="y26">7,700</td><td><span class="chg">פי 4.7'),
    ('<td class="y25">197</td><td class="y26">3,289</td><td><span class="chg">פי 17',
     '<td class="y25">227</td><td class="y26">3,391</td><td><span class="chg">פי 15'),
    ('<td class="y25">56</td><td class="y26">150</td><td><span class="chg">פי 2.7',
     '<td class="y25">62</td><td class="y26">160</td><td><span class="chg">פי 2.6'),
    ('<td class="y25">0.59%</td><td class="y26">1.27%</td><td><span class="chg">פי 2.2',
     '<td class="y25">0.60%</td><td class="y26">1.26%</td><td><span class="chg">פי 2.1'),
])

# results
sec_replace("hr-results", [
    (f"התוצאה · {JO} 2026", f"התוצאה · {JN} 2026"),
    ('<div class="big">5,375</div>', '<div class="big">6,397</div>'),
    ("כ־18 פניות של מועמדים בכל יום, בתקציב גיוס של 75 אלף ₪ (39 אלף ₪ ב־2025).",
     "כ־19 פניות של מועמדים בכל יום, בתקציב גיוס של 84 אלף ₪ (42 אלף ₪ ב־2025)."),
    ('<div class="mv">&#x200e;+48%</div><div class="ml">יותר פניות מאשר ב־2025 (3,630), כשתקציב הגיוס כמעט הוכפל',
     '<div class="mv">&#x200e;+57%</div><div class="ml">יותר פניות מאשר ב־2025 (4,068), כשתקציב הגיוס הוכפל'),
    ('<div class="mv">₪9.68</div><div class="ml">עלות לשיחה עם מועמד (₪8.78 ב־2025)',
     '<div class="mv">₪10.16</div><div class="ml">עלות לשיחה עם מועמד (₪8.66 ב־2025)'),
    ('direction:rtl">89 אלף</div><div class="ml">כניסות לאתר המשרות, פי 3.1 מ־2025, בעלות נמוכה ב־58% לכניסה',
     'direction:rtl">92 אלף</div><div class="ml">כניסות לאתר המשרות, פי 3 מ־2025, בעלות נמוכה ב־54% לכניסה'),
    (f"חשבון Astral - HR · {JO}.", f"חשבון Astral - HR · {JN}."),
])

# conclusions
sec_replace("hr-conclusions", [
    ('<span class="cc-v">פי 4.9</span>', '<span class="cc-v">פי 4.6</span>'),
    ("163 אלף איש באורגני, כשתקציב קידום הפוסטים ירד ב־27%.", "176 אלף איש באורגני, כשתקציב קידום הפוסטים ירד ב־18%."),
    ('<span class="cc-v">פי 17</span>', '<span class="cc-v">פי 15</span>'),
    ("3,289 שיתופים מול 197.", "3,391 שיתופים מול 227."),
    ("מול <bdi>959</bdi> ב־2025.</span>", f"מול <bdi>959</bdi> ב־2025 ({JO}).</span>"),
    ("<bdi>&#x200e;-58%</bdi>", "<bdi>&#x200e;-54%</bdi>"),
    ("ירדה מ־<bdi>2.79 ₪</bdi> ל־<bdi>1.17 ₪</bdi>, והכניסות עלו פי 3.1.",
     "ירדה מ־<bdi>2.86 ₪</bdi> ל־<bdi>1.32 ₪</bdi>, והכניסות עלו פי 3."),
])

open(path, "w", encoding="utf-8").write(s)
print("updated")
