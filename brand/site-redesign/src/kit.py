"""Signalytics design kit: page shell (light sidebar) and reusable parts for the page concepts.
Design mockups only. All numbers are example data."""
import math
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
PAGES = os.path.join(ROOT, "pages")
os.makedirs(PAGES, exist_ok=True)

E, T, A, S, L, SA, CO = "#12B76A", "#0E9384", "#2ED3B7", "#3B9EEB", "#8ACB1F", "#F3B547", "#F0705A"
INK, MUTED, FOREST, LIME = "#10201A", "#66736C", "#0B2A1F", "#C6F36B"
PLAT = {"Meta": E, "Google Ads": T, "TikTok": A, "LinkedIn": S, "Snapchat": L, "DV360": SA}

_base = open(os.path.join(ROOT, "dashboard-concept.html")).read()
_head, _rest = _base.split("<main>", 1)
_tail = _rest.split("</main>", 1)[1]
_head = _head.replace('<link rel="stylesheet" href="fonts/fonts.css">', '<link rel="stylesheet" href="../fonts/fonts.css">')


def _sidebar(active):
    h = _head.replace('<div class="si on">', '<div class="si">')
    if active:
        h = re.sub(r'<div class="si">(<svg[^>]*>(?:(?!</svg>).)*</svg><span>' + re.escape(active) + r"</span>)",
                   r'<div class="si on">\1', h, count=1, flags=re.S)
    if active == "Today":
        h = h.replace('<div class="today">', '<div class="today on">')
    for k in ("Google", "Programmatic", "Websites"):
        if active == k:
            h = h.replace(f'<span class="chip"><i style="background:', f'<span class="chip"><i style="background:', 1)
            h = re.sub(r'<span class="chip">(<i style="background:[^"]+"></i>' + k + ")", r'<span class="chip on">\1', h, count=1)
    for k, i in (("Ad accounts", 0), ("Companies", 1), ("Team", 2), ("Settings", 3)):
        if active == k:
            parts = h.split('<span class="sb2">')
            parts[i + 1] = parts[i + 1]
            h = '<span class="sb2">'.join(parts[: i + 1]) + '<span class="sb2 on">' + '<span class="sb2">'.join(parts[i + 1:])
    return h


KIT_CSS = '''
.today.on{box-shadow:0 0 0 3px #C6F36B}
.chip.on{background:#0B2A1F;color:#fff;border-color:#0B2A1F}
.sb2.on{background:#0B2A1F;color:#C6F36B;border-color:#0B2A1F}
.crumb{font-size:12.5px;color:#9AA49E;margin-bottom:8px}.crumb span{color:#66736C}.crumb b{color:var(--ink);font-weight:500}
.tline{display:flex;align-items:center;gap:10px;flex-wrap:wrap}
.pill2{font-size:12px;font-weight:600;border-radius:99px;padding:3px 10px;white-space:nowrap;display:inline-flex;align-items:center;gap:6px}
.g{display:grid;gap:14px;margin-top:14px}.g2{grid-template-columns:1fr 1fr}.g3{grid-template-columns:repeat(3,1fr)}.g4{grid-template-columns:repeat(4,1fr)}
.g21{grid-template-columns:2fr 1fr}.g12{grid-template-columns:1fr 2fr}.g32{grid-template-columns:1.5fr 1fr}
.card h3{font-size:14.5px;font-weight:600}.card .cs{font-size:12.5px;color:var(--muted);margin-top:3px;line-height:1.45}
.kpis.k4{grid-template-columns:repeat(4,1fr)}.kpis.k5{grid-template-columns:repeat(5,1fr)}
.seg{display:inline-flex;background:#F1F3EF;border-radius:10px;padding:3px;font-size:12.5px}.seg span{padding:5px 11px;border-radius:8px;color:var(--muted)}.seg .on{background:#fff;color:var(--ink);font-weight:600;box-shadow:0 1px 2px rgba(0,0,0,.06)}
.pills{display:flex;flex-wrap:wrap;gap:6px}.pills span{font-size:12.5px;border:1px solid var(--line);border-radius:99px;padding:5px 11px;color:#33413A;background:#fff}.pills span.on{background:#0B2A1F;color:#fff;border-color:#0B2A1F}
.t2{width:100%;border-collapse:collapse;font-size:13px;margin-top:8px}.t2 th{text-align:left;font-size:11px;font-weight:600;letter-spacing:.06em;text-transform:uppercase;color:#8A958F;padding:9px 10px;border-bottom:1px solid var(--line);white-space:nowrap}
.t2 td{padding:10px 10px;border-bottom:1px solid #F0F2EE;vertical-align:middle}.t2 tr:last-child td{border-bottom:0}.t2 .num{text-align:right;font-variant-numeric:tabular-nums}.t2 th.num{text-align:right}
.t2 td b.n{display:block;font-weight:600}.t2 td small{display:block;color:var(--muted);font-size:12px;margin-top:2px}
.dot{display:inline-block;width:9px;height:9px;border-radius:3px;margin-right:8px;vertical-align:0}
.bar{height:7px;border-radius:99px;background:#EEF1EC;overflow:hidden}.bar i{display:block;height:100%;border-radius:99px}
.hb{display:grid;gap:10px;margin-top:12px}.hb .r{display:grid;grid-template-columns:130px 1fr auto;gap:12px;align-items:center;font-size:13px}.hb .r .bar{height:12px}.hb .r b{text-align:right;white-space:nowrap;min-width:60px;font-variant-numeric:tabular-nums}
.note3{font-family:Caveat,cursive;font-size:21px;line-height:1.15;color:#0B2A1F;background:#FFF7D6;border-radius:4px;padding:12px 16px;transform:rotate(-1.5deg);box-shadow:0 10px 22px -14px rgba(0,0,0,.4);display:inline-block}.note3 span{display:block;font-size:16px;color:#9A6A0C;margin-top:4px}
.story2{margin-top:18px;display:grid;grid-template-columns:1fr auto;gap:18px;align-items:center;background:linear-gradient(120deg,#FBF8EF,#F2F7EC);border:1px solid #E7E4D6;border-radius:18px;padding:18px 22px}
.kick{font-family:Caveat,cursive;font-size:20px;color:#0E8A50}
.story2 h2{font-family:"Instrument Serif",serif;font-weight:400;font-size:29px;line-height:1.08;margin-top:2px}.story2 h2 em{color:#0E8A50}
.story2 ul{list-style:none;margin-top:10px;display:grid;gap:6px}.story2 li{display:flex;gap:10px;align-items:baseline;font-size:13.5px;color:#33413A}.story2 li i{flex:none;width:8px;height:8px;border-radius:50%}
.btns{display:flex;gap:8px;align-items:center;margin-top:12px;flex-wrap:wrap}.bt{font-size:12.5px;font-weight:600;color:#fff;background:#12B76A;border-radius:9px;padding:7px 12px}.bt.gh{background:#fff;color:#0B2A1F;border:1px solid var(--line)}.bt.dk{background:#0B2A1F}.btl{font-size:12.5px;color:var(--muted)}
.empty{border:1.5px dashed #CFE3D6;border-radius:14px;padding:18px;text-align:center;color:var(--muted);font-size:13px}
.field{display:grid;gap:5px}.field label{font-size:12px;font-weight:600;color:#33413A}.inp{border:1px solid var(--line);border-radius:10px;padding:9px 11px;font-size:13px;background:#fff;color:#33413A}.inp.ph{color:#9AA49E}
.tabs4{display:flex;flex-direction:row;gap:2px;border-bottom:1px solid var(--line);margin-top:16px}.tabs4 span{font-size:13.5px;color:var(--muted);padding:10px 12px;border-bottom:2px solid transparent;display:flex;gap:6px;align-items:center}.tabs4 span.on{color:#0B2A1F;font-weight:600;border-color:#12B76A}.tabs4 em{font-style:normal;font-size:11px;background:#F1F3EF;border-radius:99px;padding:0 7px}
.lgd2{display:flex;flex-wrap:wrap;gap:4px 14px;font-size:12px;color:var(--muted)}.lgd2 span{display:flex;align-items:center;gap:6px}.lgd2 i{width:9px;height:9px;border-radius:3px}
.mini2{display:flex;gap:12px;background:#fff;border:1px solid var(--line);border-radius:16px;padding:14px}.mini2 .mk{flex:none;width:30px;height:30px;border-radius:10px;display:grid;place-items:center;font-weight:800}
.mini2 b{font-size:13.5px;display:block}.mini2 p{font-size:12.5px;color:var(--muted);margin-top:3px;line-height:1.45}.lk{display:inline-block;font-size:12.5px;font-weight:600;color:#0E8A50;margin-top:6px}
.av{display:inline-grid;place-items:center;width:30px;height:30px;border-radius:50%;font-size:12px;font-weight:700;color:#0B2A1F}
.ck{display:flex;align-items:center;gap:10px;font-size:13px;padding:9px 0;border-bottom:1px solid #F0F2EE}.ck:last-child{border:0}.ck .y{width:20px;height:20px;border-radius:50%;display:grid;place-items:center;font-size:11px;font-weight:800;flex:none}
.tog{margin-left:auto;width:34px;height:20px;border-radius:99px;background:#12B76A;position:relative;flex:none}.tog:after{content:"";position:absolute;right:3px;top:3px;width:14px;height:14px;border-radius:50%;background:#fff}.tog.off{background:#D6DCD7}.tog.off:after{right:auto;left:3px}
.live{display:inline-block;width:7px;height:7px;border-radius:50%;background:#12B76A;box-shadow:0 0 0 3px rgba(18,183,106,.2)}
.ex{text-align:right;font-size:11px;color:#9AA49E;margin-top:14px}
'''

GOOD, BAD, WARN, INFO, NEUT = ("#E3F7EC", "#0E8A50"), ("#FDECE8", "#B4432F"), ("#FDF2DC", "#9A6A0C"), ("#E4F1FC", "#1F6FB0"), ("#EEF1EE", "#55625B")


def pill(text, tone=GOOD):
    return f'<span class="pill2" style="background:{tone[0]};color:{tone[1]}">{text}</span>'


def page(name, active, main, css="", title=None):
    """Write pages/<name>.html with the shell, the active sidebar item and this page's main area."""
    head = _sidebar(active).replace("</style>", KIT_CSS + css + "</style>", 1)
    head = re.sub(r"<title>.*?</title>", f"<title>Signalytics — {title or name} (design concept)</title>", head)
    html = head + "<main>" + main + '<div class="ex">Design concept · example data</div></main>' + _tail
    path = os.path.join(PAGES, name + ".html")
    open(path, "w").write(html)
    return path


def header(title, sub, actions="", crumb="", badges=""):
    cr = f'<div class="crumb">{crumb}</div>' if crumb else ""
    return f'''{cr}<div class="top"><div><div class="tline"><h1>{title}</h1>{badges}</div><div class="sub">{sub}</div></div><div class="acts">{actions}</div></div>'''


def fresh():
    return '<span class="fresh"><i></i>Updated 12 min ago</span>'


def b1(t):
    return f'<span class="b1">{t}</span>'


def b2(t):
    return f'<span class="b2">{t}</span>'


def filters(extra="", date="Last 30 days", platform=True, company=True, accounts=True, tags=True):
    parts = [f'<span class="f on"><b>{date}</b> ⌄</span>']
    if platform:
        parts.append('<span class="f">All platforms ⌄</span>')
    if company:
        parts.append('<span class="f">All companies ⌄</span>')
    if accounts:
        parts.append('<span class="f">8 ad accounts ⌄</span>')
    if tags:
        parts.append('<span class="f">Tag: any ⌄</span>')
    return f'<div class="filters">{"".join(parts)}{extra}</div>'


def spark(vals, color, w=120, h=30, fill=True):
    lo, hi = min(vals), max(vals)
    pts = [(i * w / (len(vals) - 1), h - 3 - (v - lo) / (hi - lo or 1) * (h - 8)) for i, v in enumerate(vals)]
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    area = f'<path d="{d} L{w} {h} L0 {h}Z" fill="{color}" opacity=".12"/>' if fill else ""
    return f'<svg viewBox="0 0 {w} {h}" width="100%" height="{h}" preserveAspectRatio="none">{area}<path d="{d}" fill="none" stroke="{color}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round" vector-effect="non-scaling-stroke"/></svg>'


def kpis(items, cols=6):
    """items: (label, value, unit, delta, tone up/down/flat, color, series)"""
    out = ""
    for n, v, u, d, t, c, s in items:
        out += f'<div class="kpi"><div class="kt"><span>{n}</span><em class="{t}">{d}</em></div><div class="kv">{v}<small>{u}</small></div>{spark(s, c, 120, 28)}</div>'
    cls = {6: "", 4: " k4", 5: " k5"}[cols]
    return f'<div class="kpis{cls}">{out}</div>'


def card(title, body, right="", sub="", cls="", style=""):
    s = f'<p class="cs">{sub}</p>' if sub else ""
    head = f'<div class="ch"><h3>{title}</h3>{right}</div>{s}' if title else ""
    return f'<div class="card {cls}" style="{style}">{head}{body}</div>'


def grid(cls, *items):
    return f'<div class="g {cls}">{"".join(items)}</div>'


def table(cols, rows):
    """cols: list of (label, 'num'|'' ). rows: list of lists of html."""
    th = "".join(f'<th class="{k}">{c}</th>' for c, k in cols)
    tr = "".join("<tr>" + "".join(f'<td class="{cols[i][1]}">{v}</td>' for i, v in enumerate(r)) + "</tr>" for r in rows)
    return f'<table class="t2"><tr>{th}</tr>{tr}</table>'


def name_cell(name, sub="", color=None):
    d = f'<span class="dot" style="background:{color}"></span>' if color else ""
    s = f"<small>{sub}</small>" if sub else ""
    return f'<b class="n">{d}{name}</b>{s}'


def bar(pct, color, w=110):
    return f'<div class="bar" style="width:{w}px;display:inline-block;vertical-align:middle"><i style="width:{pct}%;background:{color}"></i></div>'


def hbars(rows, maxv=None):
    """rows: (label, value, color, text)"""
    mx = maxv or max(r[1] for r in rows)
    out = "".join(f'<div class="r"><span>{lab}</span><div class="bar"><i style="width:{v / mx * 100:.1f}%;background:{c}"></i></div><b>{t}</b></div>' for lab, v, c, t in rows)
    return f'<div class="hb">{out}</div>'


def legend(items):
    return '<div class="lgd2">' + "".join(f'<span><i style="background:{c}"></i>{n}</span>' for n, c in items) + "</div>"


def stacked(days, series, height=230, labels=("1 May", "8 May", "15 May", "22 May", "30 May"), line=None, marks=None):
    """series: list of (color, [values per day]). line: (color, [values]) drawn on top."""
    W = 1000
    tot = [sum(s[1][d] for s in series) for d in range(days)]
    mx = max(tot) * 1.08
    bw = W / days
    bars = ""
    for d in range(days):
        y = height
        for c, vals in series:
            h = vals[d] / mx * height
            y -= h
            bars += f'<rect x="{d * bw + 3:.1f}" y="{y:.1f}" width="{bw - 6:.1f}" height="{h:.1f}" fill="{c}"/>'
    ln = ""
    if line:
        c, vals = line
        lo, hi = min(vals), max(vals)
        pts = " L".join(f"{d * bw + bw / 2:.1f} {20 + (1 - (v - lo) / (hi - lo or 1)) * (height * .55):.1f}" for d, v in enumerate(vals))
        ln = f'<path d="M{pts}" fill="none" stroke="{c}" stroke-width="2.4" vector-effect="non-scaling-stroke" stroke-linejoin="round"/>'
    mk = ""
    for d, txt in (marks or []):
        mk += f'<line x1="{d * bw + bw / 2:.1f}" x2="{d * bw + bw / 2:.1f}" y1="0" y2="{height}" stroke="#10201A" stroke-opacity=".3" stroke-dasharray="3 4" vector-effect="non-scaling-stroke"/>'
    grid_ = "".join(f'<line x1="0" x2="{W}" y1="{y}" y2="{y}" stroke="#EEF1EC" vector-effect="non-scaling-stroke"/>' for y in (height * .25, height * .5, height * .75))
    xl = "".join(f"<span>{x}</span>" for x in labels)
    return f'<svg viewBox="0 0 {W} {height}" preserveAspectRatio="none" width="100%" height="{height}" style="display:block;margin-top:12px">{grid_}{bars}{mk}{ln}</svg><div class="xl">{xl}</div>'


def lines(days, series, height=220, labels=("1 May", "8 May", "15 May", "22 May", "30 May"), area=True):
    """series: (color, values, dashed)"""
    W = 1000
    allv = [v for _, vals, _ in series for v in vals]
    lo, hi = min(allv) * .9, max(allv) * 1.05
    out = ""
    for i, (c, vals, dash) in enumerate(series):
        pts = [(d * W / (days - 1), 10 + (1 - (v - lo) / (hi - lo)) * (height - 20)) for d, v in enumerate(vals)]
        p = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
        if area and i == 0:
            out += f'<path d="{p} L{W} {height} L0 {height}Z" fill="{c}" opacity=".10"/>'
        out += f'<path d="{p}" fill="none" stroke="{c}" stroke-width="{2.6 if not dash else 2}" {"stroke-dasharray=\"6 5\"" if dash else ""} vector-effect="non-scaling-stroke" stroke-linejoin="round"/>'
    grid_ = "".join(f'<line x1="0" x2="{W}" y1="{y}" y2="{y}" stroke="#EEF1EC" vector-effect="non-scaling-stroke"/>' for y in (height * .25, height * .5, height * .75))
    xl = "".join(f"<span>{x}</span>" for x in labels)
    return f'<svg viewBox="0 0 {W} {height}" preserveAspectRatio="none" width="100%" height="{height}" style="display:block;margin-top:12px">{grid_}{out}</svg><div class="xl">{xl}</div>'


def donut(segs, center, sub, size=160, hole=28):
    acc, stops = 0, []
    tot = sum(v for _, v in segs)
    for c, v in segs:
        p = v / tot * 100
        stops.append(f"{c} {acc:.2f}% {acc + p:.2f}%")
        acc += p
    return f'''<div style="width:{size}px;height:{size}px;border-radius:50%;position:relative;margin:12px auto;background:conic-gradient({",".join(stops)})">
      <div style="position:absolute;inset:{hole}px;border-radius:50%;background:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center"><b style="font-size:21px;letter-spacing:-.02em">{center}</b><small style="font-size:11px;color:#66736C">{sub}</small></div></div>'''


def story(kick, h2, bullets, buttons="", note=""):
    li = "".join(f'<li><i style="background:{c}"></i>{t}</li>' for c, t in bullets)
    n = f'<div class="note3">{note[0]}<span>{note[1]}</span></div>' if note else ""
    return f'<section class="story2"><div><span class="kick">{kick}</span><h2>{h2}</h2><ul>{li}</ul>{f"<div class=btns>{buttons}</div>" if buttons else ""}</div>{n}</section>'


def mini(icon, tone, title, text, link=""):
    lk = f'<span class="lk">{link} →</span>' if link else ""
    return f'<div class="mini2"><span class="mk" style="background:{tone[0]};color:{tone[1]}">{icon}</span><div><b>{title}</b><p>{text}</p>{lk}</div></div>'


def wave(n, base, amp, trend=0.0, phase=0.0, period=4.2):
    return [max(0.1, base + amp * math.sin(d / period + phase) + trend * d) for d in range(n)]
