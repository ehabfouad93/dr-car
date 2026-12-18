"""Signalytics dashboard concept: the real Overview page, drawn in the green identity. Design mockup only."""
import math

OUT = "/home/user/dr-car/brand/site-redesign/dashboard-concept.html"
C = dict(em="#12B76A", te="#0E9384", aq="#2ED3B7", sk="#3B9EEB", li="#8ACB1F", sa="#F3B547", co="#F0705A")
PLAT = [("Meta", C["em"]), ("Google Ads", C["te"]), ("TikTok", C["aq"]), ("LinkedIn", C["sk"]), ("Snapchat", C["li"]), ("DV360", C["sa"])]


def spark(vals, color, w=120, h=34, fill=True):
    lo, hi = min(vals), max(vals)
    pts = [(i * w / (len(vals) - 1), h - 3 - (v - lo) / (hi - lo or 1) * (h - 8)) for i, v in enumerate(vals)]
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    area = f'<path d="{d} L{w} {h} L0 {h}Z" fill="{color}" opacity=".12"/>' if fill else ""
    return f'<svg viewBox="0 0 {w} {h}" width="100%" height="{h}" preserveAspectRatio="none">{area}<path d="{d}" fill="none" stroke="{color}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/></svg>'


KPIS = [
    ("Spend", "2.41M", "EGP", "+12%", "neutral", C["em"], [3, 4, 4, 5, 5, 6, 6, 7, 7, 8]),
    ("Impressions", "18.6M", "", "+9%", "good", C["te"], [5, 5, 6, 5, 6, 7, 7, 7, 8, 8]),
    ("Clicks", "212K", "", "+14%", "good", C["aq"], [4, 5, 5, 6, 6, 6, 7, 8, 8, 9]),
    ("CTR", "1.14%", "", "+0.05", "good", C["sk"], [5, 5, 6, 6, 5, 6, 6, 7, 6, 7]),
    ("CPC", "11.37", "EGP", "−2%", "good", C["te"], [7, 7, 6, 6, 6, 6, 5, 5, 5, 5]),
    ("CPM", "129.6", "EGP", "+3%", "bad", C["sa"], [4, 4, 5, 5, 5, 5, 6, 6, 6, 6]),
    ("Conversions", "4,180", "", "+16%", "good", C["em"], [3, 4, 4, 5, 6, 6, 7, 7, 8, 9]),
    ("Leads", "2,914", "", "+18%", "good", C["em"], [3, 3, 4, 5, 5, 6, 7, 7, 8, 9]),
    ("Cost / lead", "827", "EGP", "−5%", "good", C["te"], [8, 8, 7, 7, 7, 6, 6, 6, 5, 5]),
    ("Cost / action", "577", "EGP", "−3%", "good", C["aq"], [7, 7, 7, 6, 6, 6, 6, 5, 5, 5]),
    ("ROAS", "4.1×", "", "+0.6", "good", C["em"], [3, 3, 4, 4, 5, 5, 6, 6, 7, 8]),
    ("Reach", "3.9M", "", "−4%", "bad", C["co"], [8, 8, 7, 7, 7, 6, 6, 6, 6, 5]),
]

kpi_html = ""
for name, val, unit, delta, tone, col, series in KPIS:
    cls = {"good": "up", "bad": "down", "neutral": "flat"}[tone]
    kpi_html += f'''<div class="kpi"><div class="kt"><span>{name}</span><em class="{cls}">{delta}</em></div>
      <div class="kv">{val}<small>{unit}</small></div>{spark(series, col)}</div>'''

# Trend: 30 days of stacked spend by platform + conversions line.
days = 30
bars = ""
conv = []
for d in range(days):
    base = 1 + 0.35 * math.sin(d / 4.2) + d / 40
    vals = [base * 34, base * 22, base * 11, base * 7, base * 4, base * 5]
    if d in (11, 12):  # the wasteful lookalike days, marked in sand
        vals[0] *= 1.25
    bars += '<div class="sb">' + "".join(f'<i style="height:{v * 1.2:.1f}px;background:{c}"></i>' for v, (_, c) in zip(vals, PLAT)) + "</div>"
    conv.append(90 + 40 * math.sin(d / 5) + d * 3.2)
lo, hi = min(conv), max(conv)
W, H = 1000, 200
pts = [(d * W / (days - 1), 20 + (1 - (v - lo) / (hi - lo)) * (H - 70)) for d, v in enumerate(conv)]
conv_path = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
marker = pts[12]

# Donut of spend by platform.
shares = [46, 31, 11, 7, 2, 3]
acc, stops = 0, []
for pct, (_, c) in zip(shares, PLAT):
    stops.append(f"{c} {acc}% {acc + pct}%"); acc += pct
amounts = ["1.11M", "747K", "265K", "169K", "48K", "72K"]
donut_legend = "".join(f'<div><i style="background:{c}"></i><span>{n}</span><b>{a}</b><em>{p}%</em></div>' for (n, c), a, p in zip(PLAT, amounts, shares))

PROWS = [
    ("Meta", C["em"], "1.11M", 46, "1,612", "689", "4.6×", "+14%", "up"),
    ("Google Ads", C["te"], "747K", 31, "842", "887", "4.9×", "+21%", "up"),
    ("TikTok", C["aq"], "265K", 11, "301", "880", "2.1×", "−8%", "down"),
    ("LinkedIn", C["sk"], "169K", 7, "96", "1,760", "3.2×", "+4%", "up"),
    ("DV360", C["sa"], "72K", 3, "41", "1,756", "1.8×", "+2%", "up"),
    ("Snapchat", C["li"], "48K", 2, "22", "2,182", "1.2×", "−11%", "down"),
]
prow = "".join(f'''<tr><td><span class="pd" style="background:{c}"></span>{n}</td><td class="num">{s}</td>
  <td><div class="sh"><i style="width:{p * 2}%;background:{c}"></i></div><small>{p}%</small></td><td class="num">{l}</td><td class="num">{cpl}</td><td class="num"><b>{ro}</b></td><td class="num"><em class="{t}">{dl}</em></td></tr>''' for n, c, s, p, l, cpl, ro, dl, t in PROWS)

CAMPS = [
    ("Sea View Residences · Leads", "Meta · Nile Homes Coast", "Active", "412K", "684", "602", 0.45, "5.1×", C["em"], [3, 4, 4, 5, 6, 6, 7, 8]),
    ("Brand search · Arabic + English", "Google Ads · Nile Homes", "Active", "288K", "401", "718", 0.55, "6.3×", C["te"], [4, 4, 5, 5, 6, 6, 6, 7]),
    ("Lookalike 3% · Prospecting", "Meta · Nile Homes Coast", "Review", "231K", "139", "1,662", 1.0, "1.4×", C["sa"], [6, 6, 5, 5, 4, 4, 3, 3]),
    ("Short video · Launch teaser", "TikTok · Nile Homes City", "Active", "176K", "214", "822", 0.5, "2.3×", C["aq"], [3, 3, 4, 4, 5, 5, 5, 6]),
    ("Decision makers · Offices", "LinkedIn · Nile Business Parks", "Active", "169K", "96", "1,760", 0.9, "3.2×", C["sk"], [4, 4, 4, 5, 5, 5, 5, 6]),
    ("Performance Max · Units", "Google Ads · Nile Homes City", "Learning", "142K", "188", "755", 0.47, "4.0×", C["te"], [2, 3, 3, 4, 4, 5, 6, 6]),
]
STAT = {"Active": ("#E3F7EC", "#0E8A50"), "Review": ("#FDF2DC", "#9A6A0C"), "Learning": ("#E4F1FC", "#1F6FB0")}
crow = ""
for n, sub, st, sp, ld, cpl, cplw, ro, col, ser in CAMPS:
    bg, fg = STAT[st]
    crow += f'''<tr><td><b class="cn">{n}</b><small>{sub}</small></td><td><span class="st" style="background:{bg};color:{fg}">{st}</span></td>
      <td class="num">{sp}</td><td class="num">{ld}</td><td><div class="cpl"><span>{cpl}</span><div><i style="width:{cplw * 100:.0f}%;background:{C["co"] if cplw > .8 else C["em"]}"></i></div></div></td>
      <td class="num"><b>{ro}</b></td><td style="width:110px">{spark(ser, col, 100, 26, False)}</td></tr>'''

NAV = [
    ("Analyse", [("Overview", True, ""), ("Performance", False, ""), ("Campaigns", False, ""), ("Creatives", False, ""), ("Spend", False, "")]),
    ("Customers", [("Audiences", False, ""), ("Customers", False, ""), ("Revenue", False, "")]),
    ("Channels", [("Programmatic", False, ""), ("Google", False, ""), ("Websites", False, "")]),
    ("Act", [("To-do", False, "3"), ("Ask AI", False, "")]),
    ("Share", [("Reports", False, "")]),
    ("Setup", [("Ad accounts", False, ""), ("Companies", False, ""), ("Team", False, ""), ("Settings", False, "")]),
]
ICON = {
    "Overview": '<rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="4" rx="1.5"/><rect x="14" y="11" width="7" height="10" rx="1.5"/><rect x="3" y="14" width="7" height="7" rx="1.5"/>',
    "Performance": '<path d="M3 17l5-6 4 4 8-9"/><path d="M15 6h5v5"/>',
    "Campaigns": '<path d="M4 10v4h3l6 4V6L7 10H4z"/><path d="M17 9a4 4 0 0 1 0 6"/>',
    "Creatives": '<rect x="3" y="4" width="18" height="16" rx="2"/><circle cx="9" cy="10" r="2"/><path d="M21 16l-5-5-9 9"/>',
    "Spend": '<circle cx="12" cy="12" r="9"/><path d="M15 9.5c-.6-1-1.7-1.5-3-1.5-1.7 0-3 .9-3 2.2 0 3 6 1.6 6 4.6 0 1.3-1.3 2.2-3 2.2-1.4 0-2.6-.6-3.1-1.6M12 6v2M12 16v2"/>',
    "Audiences": '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0"/><path d="M16 4.5a3.5 3.5 0 0 1 0 7M18 14a6 6 0 0 1 3.5 6"/>',
    "Customers": '<path d="M4 20V10l8-6 8 6v10"/><path d="M9 20v-6h6v6"/>',
    "Revenue": '<path d="M3 20h18"/><rect x="5" y="11" width="3" height="7"/><rect x="10.5" y="7" width="3" height="11"/><rect x="16" y="4" width="3" height="14"/>',
    "Programmatic": '<circle cx="12" cy="12" r="3"/><path d="M12 3v3M12 18v3M3 12h3M18 12h3M5.6 5.6l2.1 2.1M16.3 16.3l2.1 2.1M5.6 18.4l2.1-2.1M16.3 7.7l2.1-2.1"/>',
    "Google": '<circle cx="11" cy="11" r="7"/><path d="M21 21l-5-5"/>',
    "Websites": '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 9h18M7 6.5h.01M10 6.5h.01"/>',
    "To-do": '<path d="M9 11l3 3 8-8"/><path d="M20 12v7a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h9"/>',
    "Ask AI": '<path d="M12 3l1.8 4.7L18.5 9.5l-4.7 1.8L12 16l-1.8-4.7L5.5 9.5l4.7-1.8z"/><path d="M19 15l.8 2.2L22 18l-2.2.8L19 21l-.8-2.2L16 18l2.2-.8z"/>',
    "Reports": '<path d="M6 3h9l4 4v14H6z"/><path d="M14 3v5h5M9 13h7M9 17h5"/>',
    "Ad accounts": '<path d="M10 14a5 5 0 0 0 7 0l3-3a5 5 0 0 0-7-7l-1 1"/><path d="M14 10a5 5 0 0 0-7 0l-3 3a5 5 0 0 0 7 7l1-1"/>',
    "Companies": '<path d="M3 21h18M5 21V7l7-4 7 4v14M9 9h1M14 9h1M9 13h1M14 13h1M9 17h1M14 17h1"/>',
    "Team": '<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>',
    "Settings": '<circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.7 1.7 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-1.8-.3 1.7 1.7 0 0 0-1 1.5V21a2 2 0 1 1-4 0v-.1a1.7 1.7 0 0 0-1.1-1.5 1.7 1.7 0 0 0-1.8.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.7 1.7 0 0 0 .3-1.8 1.7 1.7 0 0 0-1.5-1H3a2 2 0 1 1 0-4h.1a1.7 1.7 0 0 0 1.5-1.1 1.7 1.7 0 0 0-.3-1.8l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.7 1.7 0 0 0 1.8.3H9a1.7 1.7 0 0 0 1-1.5V3a2 2 0 1 1 4 0v.1a1.7 1.7 0 0 0 1 1.5 1.7 1.7 0 0 0 1.8-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.7 1.7 0 0 0-.3 1.8V9a1.7 1.7 0 0 0 1.5 1H21a2 2 0 1 1 0 4h-.1a1.7 1.7 0 0 0-1.5 1z"/>',
}
nav = ""
for grp, items in NAV:
    nav += f'<div class="ng">{grp}</div>'
    for name, on, badge in items:
        b = f'<span class="nb">{badge}</span>' if badge else ""
        nav += f'<div class="ni{" on" if on else ""}"><svg viewBox="0 0 24 24" width="17" height="17" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{ICON[name]}</svg>{name}{b}</div>'

TODO = [
    (C["co"], "#FDECE8", "#B4432F", "Waste", "“Lookalike 3%” costs twice your average per lead", "It took 22% of Meta spend this week for 9% of leads.", "Review change"),
    (C["sa"], "#FDF2DC", "#9A6A0C", "Creative fatigue", "“Sea view” video is getting tired", "CTR fell 32% in 7 days after 4.1 views per person.", "See creatives"),
    (C["sk"], "#E4F1FC", "#1F6FB0", "Pacing", "Brand search will run out on 26 May", "At today’s pace the monthly budget ends 5 days early.", "Adjust budget"),
]
todo = "".join(f'''<div class="todo"><div class="tt"><span class="tg" style="background:{bg};color:{fg}"><i style="background:{c}"></i>{tag}</span><span class="tm">from today’s audit</span></div>
  <b>{title}</b><p>{body}</p><div class="ta"><span class="tb">{btn}</span><span class="tl">Not now</span></div></div>''' for c, bg, fg, tag, title, body, btn in TODO)

html = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Signalytics — dashboard concept (design mockup)</title>
<link rel="stylesheet" href="fonts/fonts.css">
<style>
:root{{--forest:#0B2A1F;--forest2:#0F3427;--side-ink:#A3BDB0;--bg:#F5F6F2;--panel:#fff;--ink:#10201A;--muted:#66736C;--line:#E4E8E2;--em:#12B76A;--emd:#0E8A50;--co:#F0705A;--lime:#C6F36B}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:Inter,system-ui,sans-serif;color:var(--ink);background:var(--bg);-webkit-font-smoothing:antialiased;display:grid;grid-template-columns:252px 1fr;min-height:100vh}}
.side{{background:var(--forest);color:var(--side-ink);padding:20px 14px;display:flex;flex-direction:column;gap:2px}}
.logo{{display:flex;align-items:center;gap:10px;padding:2px 8px 18px}}.logo b{{display:block;color:#fff;font-family:"Inter Display",Inter;font-size:19px;font-weight:600;letter-spacing:-.02em;line-height:1}}.logo small{{display:block;font-size:8.5px;letter-spacing:.22em;font-weight:600;margin-top:4px}}
.ws{{display:flex;align-items:center;gap:10px;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.08);border-radius:12px;padding:9px 10px;margin-bottom:12px}}
.ws .lg{{width:32px;height:32px;border-radius:9px;background:#fff;display:grid;place-items:center;font-family:"Instrument Serif",serif;font-size:20px;color:var(--forest)}}
.ws b{{display:block;color:#fff;font-size:13.5px}}.ws small{{font-size:11px}}.ws .cv{{margin-left:auto;font-size:11px}}
.ng{{font-size:10.5px;font-weight:600;letter-spacing:.12em;text-transform:uppercase;color:#6F8E80;padding:12px 10px 5px}}
.ni{{position:relative;display:flex;align-items:center;gap:10px;font-size:13.5px;padding:7px 10px;border-radius:9px}}
.ni.on{{background:rgba(198,243,107,.1);color:#fff;font-weight:500}}.ni.on:before{{content:"";position:absolute;left:-14px;top:8px;bottom:8px;width:3px;border-radius:0 3px 3px 0;background:var(--lime)}}
.ni.on svg{{color:var(--lime)}}
.nb{{margin-left:auto;background:var(--co);color:#fff;font-size:10.5px;font-weight:700;border-radius:99px;padding:1px 7px}}
.me{{margin-top:auto;border-top:1px solid rgba(255,255,255,.08);padding:14px 8px 0;display:flex;align-items:center;gap:10px;font-size:12px}}
.me .av{{width:32px;height:32px;border-radius:50%;background:#1E4A39;color:#fff;display:grid;place-items:center;font-weight:600}}
.me b{{display:block;color:#fff;font-weight:500}}.me .lang{{margin-left:auto;border:1px solid rgba(255,255,255,.15);border-radius:7px;padding:3px 7px}}
main{{padding:22px 30px 40px;min-width:0}}
.top{{display:flex;align-items:flex-start;justify-content:space-between;gap:20px}}
h1{{font-family:"Inter Display",Inter;font-size:26px;font-weight:600;letter-spacing:-.02em}}
.sub{{font-size:13px;color:var(--muted);margin-top:3px}}
.acts{{display:flex;gap:8px;align-items:center}}
.fresh{{font-size:12px;color:var(--muted);display:flex;align-items:center;gap:6px;margin-right:6px}}.fresh i{{width:7px;height:7px;border-radius:50%;background:var(--em);box-shadow:0 0 0 3px rgba(18,183,106,.18)}}
.b1{{font-size:13px;font-weight:600;border-radius:10px;padding:9px 14px;background:var(--forest);color:#fff}}.b2{{font-size:13px;font-weight:600;border-radius:10px;padding:9px 14px;background:#fff;border:1px solid var(--line);display:flex;gap:6px;align-items:center}}
.filters{{display:flex;gap:8px;margin-top:16px;flex-wrap:wrap}}
.f{{font-size:12.5px;background:#fff;border:1px solid var(--line);border-radius:99px;padding:7px 12px;display:flex;align-items:center;gap:6px}}.f b{{font-weight:600}}.f.on{{border-color:var(--forest);background:var(--forest);color:#fff}}
.hello{{margin-top:22px;background:linear-gradient(120deg,#FBF8EF,#F2F7EC);border:1px solid #E7E4D6;border-radius:18px;padding:18px 18px 18px 22px;display:grid;grid-template-columns:230px 1fr;gap:18px;align-items:stretch}}
.hello h2{{font-family:"Instrument Serif",serif;font-weight:400;font-size:30px;line-height:1.05;letter-spacing:-.01em}}
.hello h2 em{{font-style:italic;color:var(--emd)}}
.hello .hp{{font-size:13px;color:var(--muted);margin-top:8px;line-height:1.5}}
.hello .hand{{font-family:Caveat,cursive;font-size:20px;color:var(--emd);margin-top:10px;display:block}}
.todos{{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}}
.todo{{background:#fff;border:1px solid var(--line);border-radius:14px;padding:14px;display:flex;flex-direction:column}}
.tt{{display:flex;justify-content:space-between;align-items:center}}.tg{{display:inline-flex;align-items:center;gap:6px;font-size:11px;font-weight:700;border-radius:99px;padding:3px 9px}}.tg i{{width:7px;height:7px;border-radius:50%}}
.tm{{font-size:11px;color:#9AA49E}}
.todo b{{font-size:14px;margin-top:10px;line-height:1.35}}.todo p{{font-size:12.5px;color:var(--muted);margin-top:4px;line-height:1.45}}
.ta{{display:flex;gap:8px;align-items:center;margin-top:auto;padding-top:12px}}.tb{{font-size:12px;font-weight:600;color:#fff;background:var(--em);border-radius:8px;padding:6px 10px}}.tl{{font-size:12px;color:var(--muted)}}
.kpis{{display:grid;grid-template-columns:repeat(6,1fr);gap:12px;margin-top:18px}}
.kpi{{background:#fff;border:1px solid var(--line);border-radius:14px;padding:12px 14px 8px}}
.kt{{display:flex;justify-content:space-between;align-items:center;font-size:12px;color:var(--muted)}}
.kt em{{font-style:normal;font-size:11px;font-weight:700;border-radius:99px;padding:2px 7px}}.up{{background:#E3F7EC;color:#0E8A50}}.down{{background:#FDECE8;color:#B4432F}}.flat{{background:#EEF1EE;color:#55625B}}
.kv{{font-size:22px;font-weight:600;letter-spacing:-.02em;margin:6px 0 4px;font-variant-numeric:tabular-nums}}.kv small{{font-size:11px;font-weight:500;color:var(--muted);margin-left:4px}}
.row{{display:grid;grid-template-columns:2fr 1fr;gap:14px;margin-top:14px}}
.card{{background:#fff;border:1px solid var(--line);border-radius:16px;padding:16px 18px}}
.ch{{display:flex;justify-content:space-between;align-items:center}}.ch h3{{font-size:14.5px;font-weight:600}}.ch .sw{{display:flex;background:var(--bg);border-radius:8px;padding:3px}}.ch .sw span{{font-size:12px;padding:4px 10px;border-radius:6px;color:var(--muted)}}.ch .sw span.on{{background:#fff;color:var(--ink);font-weight:600;box-shadow:0 1px 2px rgba(0,0,0,.06)}}
.lgd{{display:flex;flex-wrap:wrap;gap:4px 14px;font-size:12px;color:var(--muted);margin-top:10px}}.lgd span{{display:flex;align-items:center;gap:6px}}.lgd i{{width:9px;height:9px;border-radius:3px}}
.trend{{position:relative;margin-top:14px;height:210px;border-bottom:1px solid var(--line)}}
.grid-l{{position:absolute;inset:0;background:repeating-linear-gradient(to bottom,transparent 0 51px,#EEF1EC 51px 52px)}}
.bars{{position:absolute;inset:0 0 0 0;display:flex;align-items:flex-end;gap:5px;padding:0 2px}}
.sb{{flex:1;display:flex;flex-direction:column-reverse;border-radius:3px 3px 0 0;overflow:hidden}}.sb i{{display:block}}
.cvl{{position:absolute;inset:0;width:100%;height:100%;overflow:visible}}
.ann{{position:absolute;font-family:Caveat,cursive;font-size:19px;color:#9A6A0C;line-height:1.05}}
.xl{{display:flex;justify-content:space-between;font-size:11px;color:#9AA49E;margin-top:6px}}
.donut{{width:170px;height:170px;border-radius:50%;margin:16px auto 6px;position:relative;background:conic-gradient({",".join(stops)})}}
.donut div{{position:absolute;inset:30px;border-radius:50%;background:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center}}.donut b{{font-size:22px;letter-spacing:-.02em}}.donut small{{font-size:11px;color:var(--muted)}}
.dl{{display:grid;gap:7px;margin-top:10px}}.dl div{{display:grid;grid-template-columns:10px 1fr auto 40px;gap:10px;align-items:center;font-size:12.5px}}.dl i{{width:10px;height:10px;border-radius:3px}}.dl b{{font-variant-numeric:tabular-nums}}.dl em{{font-style:normal;color:var(--muted);text-align:right}}
table{{width:100%;border-collapse:collapse;margin-top:10px;font-size:13px}}
th{{text-align:left;font-size:11px;font-weight:600;letter-spacing:.06em;text-transform:uppercase;color:#8A958F;padding:8px 10px;border-bottom:1px solid var(--line)}}
td{{padding:10px 10px;border-bottom:1px solid #F0F2EE;vertical-align:middle}}tr:last-child td{{border-bottom:0}}
.num{{text-align:right;font-variant-numeric:tabular-nums}}th.num{{text-align:right}}
.pd{{display:inline-block;width:10px;height:10px;border-radius:3px;margin-right:9px;vertical-align:-1px}}
.sh{{display:inline-block;width:110px;height:7px;border-radius:99px;background:#EEF1EC;overflow:hidden;vertical-align:middle;margin-right:8px}}.sh i{{display:block;height:100%;border-radius:99px}}
td small{{color:var(--muted);font-size:12px}}
td em{{font-style:normal;font-size:11.5px;font-weight:700;border-radius:99px;padding:2px 8px}}
.cn{{display:block;font-weight:600}}td .cn+small{{display:block;margin-top:2px}}
.st{{font-size:11.5px;font-weight:600;border-radius:99px;padding:3px 9px}}
.cpl{{display:flex;align-items:center;gap:8px;justify-content:flex-end}}.cpl span{{font-variant-numeric:tabular-nums;width:48px;text-align:right}}.cpl div{{width:70px;height:6px;border-radius:99px;background:#EEF1EC;overflow:hidden}}.cpl i{{display:block;height:100%;border-radius:99px}}
.two{{display:grid;grid-template-columns:1fr;gap:14px;margin-top:14px}}
.ex{{text-align:right;font-size:11px;color:#9AA49E;margin-top:12px}}
</style></head><body>
<svg width="0" height="0" style="position:absolute"><defs><symbol id="mk" viewBox="0 0 64 64">
  <g fill="none" stroke-linecap="round" stroke-width="4"><path d="M18.6 18.6 A19 19 0 0 0 18.6 45.4" stroke="#6CE9A6" opacity=".75"/><path d="M45.4 18.6 A19 19 0 0 1 45.4 45.4" stroke="#6CE9A6" opacity=".75"/><path d="M24.2 24.2 A11 11 0 0 0 24.2 39.8" stroke="#C6F36B"/><path d="M39.8 24.2 A11 11 0 0 1 39.8 39.8" stroke="#C6F36B"/></g>
  <rect x="26.4" y="32.5" width="3.4" height="5.5" rx="1.7" fill="#fff"/><rect x="30.3" y="28.8" width="3.4" height="9.2" rx="1.7" fill="#fff"/><rect x="34.2" y="25" width="3.4" height="13" rx="1.7" fill="#C6F36B"/></symbol></defs></svg>

<aside class="side">
  <div class="logo"><svg width="32" height="32"><use href="#mk"/></svg><span><b>Signalytics</b><small>BY GILDANA</small></span></div>
  <div class="ws"><span class="lg">N</span><span><b>Nile Homes</b><small>Brand · 3 companies</small></span><span class="cv">⌄</span></div>
  {nav}
  <div class="me"><span class="av">M</span><span><b>Marketing team</b>Owner</span><span class="lang">العربية</span></div>
</aside>

<main>
  <div class="top">
    <div><h1>Overview</h1><div class="sub">Nile Homes · 1 May → 30 May 2026 · EGP · compared with the previous 30 days</div></div>
    <div class="acts"><span class="fresh"><i></i>Updated 12 min ago</span><span class="b2"><svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="#0E8A50" stroke-width="2"><path d="M12 3l1.8 4.7L18.5 9.5l-4.7 1.8L12 16l-1.8-4.7L5.5 9.5l4.7-1.8z"/></svg>Ask AI</span><span class="b1">Share report</span></div>
  </div>
  <div class="filters">
    <span class="f on"><b>Last 30 days</b> ⌄</span><span class="f">All platforms ⌄</span><span class="f">All companies ⌄</span><span class="f">8 ad accounts ⌄</span><span class="f">Tags ⌄</span>
  </div>

  <section class="hello">
    <div>
      <h2>Good morning. <em>Three things</em> need you today.</h2>
      <p class="hp">From last night’s audit of 8 ad accounts. Everything else looks on track.</p>
      <span class="hand">↳ the rest can wait till Monday</span>
    </div>
    <div class="todos">{todo}</div>
  </section>

  <div class="kpis">{kpi_html}</div>

  <div class="row">
    <div class="card">
      <div class="ch"><h3>Trend · spend by platform and conversions</h3><div class="sw"><span class="on">Daily</span><span>Weekly</span><span>Monthly</span></div></div>
      <div class="lgd">{"".join(f'<span><i style="background:{c}"></i>{n}</span>' for n, c in PLAT)}<span><i style="background:#10201A;border-radius:50%"></i>Conversions</span></div>
      <div class="trend">
        <div class="grid-l"></div>
        <div class="bars">{bars}</div>
        <svg class="cvl" viewBox="0 0 {W} {H + 10}" preserveAspectRatio="none"><path d="{conv_path}" fill="none" stroke="#10201A" stroke-width="2.4" stroke-linejoin="round" vector-effect="non-scaling-stroke"/></svg>
        <div class="ann" style="left:{marker[0] / W * 100 - 4:.1f}%;top:-6px">Lookalike spike ↓</div>
      </div>
      <div class="xl"><span>1 May</span><span>8 May</span><span>15 May</span><span>22 May</span><span>30 May</span></div>
    </div>
    <div class="card">
      <div class="ch"><h3>Spend · by platform</h3><span class="sub" style="margin:0">EGP</span></div>
      <div class="donut"><div><b>2.41M</b><small>total spend</small></div></div>
      <div class="dl">{donut_legend}</div>
    </div>
  </div>

  <div class="two">
    <div class="card">
      <div class="ch"><h3>By platform</h3><span class="sub" style="margin:0">Click a platform to open its performance</span></div>
      <table><tr><th>Platform</th><th class="num">Spend</th><th>Share of spend</th><th class="num">Leads</th><th class="num">Cost / lead</th><th class="num">ROAS</th><th class="num">vs last period</th></tr>{prow}</table>
    </div>
    <div class="card">
      <div class="ch"><h3>Top campaigns</h3><span class="b2" style="padding:6px 10px;font-size:12px">Download CSV</span></div>
      <table><tr><th>Campaign</th><th>Status</th><th class="num">Spend</th><th class="num">Leads</th><th class="num">Cost / lead</th><th class="num">ROAS</th><th>Last 8 weeks</th></tr>{crow}</table>
    </div>
  </div>
  <div class="ex">Design concept · example data</div>
</main>
</body></html>'''
open(OUT, "w").write(html)
print("ok")
