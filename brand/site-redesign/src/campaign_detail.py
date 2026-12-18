"""Signalytics single-campaign page concept. Same shell and light sidebar. Design mockup only, example data."""
import math
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "campaign-detail-concept.html")
TMP = "/tmp/claude-0/s/055449407292/scratchpad/tmp-shell2.html"

src = open(os.path.join(HERE, "dash2.py")).read()
src = src.replace('item("Overview", "", True)', 'item("Overview")').replace('item("Campaigns", cnt("42"))', 'item("Campaigns", cnt("42"), True)')
src = src.replace("brand/site-redesign/src/dash.py", os.path.join(HERE, "dash.py"))
src = src.replace("""'OUT = "/home/user/dr-car/brand/site-redesign/dashboard-concept.html"')""", f"""'OUT = "{TMP}"')""")
assert TMP in src
ns = {}
exec(src, ns)
html = open(TMP).read()
spark = ns["ns"]["spark"]

E, T, A, S, L, SA, CO = "#12B76A", "#0E9384", "#2ED3B7", "#3B9EEB", "#8ACB1F", "#F3B547", "#F0705A"

KPI = [
    ("Spend", "412K", "EGP", "+18%", "flat", E, [3, 4, 4, 5, 5, 6, 7, 8]),
    ("Impressions", "3.1M", "", "+12%", "up", T, [4, 4, 5, 5, 6, 6, 7, 7]),
    ("Reach", "1.04M", "", "+6%", "up", A, [4, 5, 5, 5, 6, 6, 6, 7]),
    ("Clicks", "38.4K", "", "+21%", "up", S, [3, 4, 4, 5, 6, 6, 7, 8]),
    ("CTR", "1.24%", "", "+0.09", "up", S, [5, 5, 6, 6, 7, 6, 6, 5]),
    ("CPC", "10.73", "EGP", "−3%", "up", T, [7, 7, 6, 6, 6, 5, 5, 5]),
    ("CPM", "133", "EGP", "+5%", "down", SA, [4, 4, 5, 5, 5, 6, 6, 6]),
    ("Frequency", "2.98", "", "+0.7", "down", SA, [2, 2, 3, 3, 4, 4, 5, 6]),
    ("Conversions", "912", "", "+24%", "up", E, [3, 3, 4, 5, 6, 6, 7, 8]),
    ("Leads", "684", "", "+27%", "up", E, [3, 3, 4, 5, 6, 7, 7, 8]),
    ("Cost / lead", "602", "EGP", "−7%", "up", T, [8, 7, 7, 6, 6, 5, 5, 5]),
    ("ROAS", "5.1×", "", "+0.8", "up", E, [3, 4, 4, 5, 5, 6, 7, 8]),
]
kpis = "".join(f'''<div class="kpi"><div class="kt"><span>{n}</span><em class="{t}">{d}</em></div><div class="kv">{v}<small>{u}</small></div>{spark(s, c, 120, 28)}</div>''' for n, v, u, d, t, c, s in KPI)

# Daily chart: spend bars, cost-per-lead line, CTR line, with change markers.
days = 30
W, H = 1000, 230
bw = W / days
bars, cpl, ctr = "", [], []
for d in range(days):
    sp = 9 + (4 if d >= 2 else 0) + 2.2 * math.sin(d / 3.1) + d * 0.08
    h = sp * 7.2
    bars += f'<rect x="{d * bw + 4:.1f}" y="{H - h:.1f}" width="{bw - 8:.1f}" height="{h:.1f}" rx="3" fill="{E}" fill-opacity="{.35 if d < 10 else .55}"/>'
    c = 720 - (d - 10) * 9 if d >= 10 else 720 + 15 * math.sin(d)
    if d >= 18:
        c += (d - 18) * 13
    cpl.append(c)
    t = 1.05 + (0.35 if 10 <= d < 18 else 0) + (0.3 - (d - 18) * 0.04 if d >= 18 else 0) + 0.03 * math.sin(d * 1.7)
    ctr.append(t)
py = lambda v, lo, hi: 20 + (1 - (v - lo) / (hi - lo)) * (H - 90)
cpl_d = "M" + " L".join(f"{d * bw + bw / 2:.1f} {py(v, 480, 760):.1f}" for d, v in enumerate(cpl))
ctr_d = "M" + " L".join(f"{d * bw + bw / 2:.1f} {py(v, 0.9, 1.75):.1f}" for d, v in enumerate(ctr))
EV = [(2, "1", "Budget 10K → 14K a day"), (10, "2", "New ad “Sunset tour”"), (18, "3", "“Sea view” video tiring")]
marks = "".join(f'<line x1="{d * bw + bw / 2:.1f}" x2="{d * bw + bw / 2:.1f}" y1="6" y2="{H}" stroke="#10201A" stroke-opacity=".25" stroke-dasharray="3 4"/>' for d, _, _ in EV)
pins = "".join(f'<div class="pin" style="left:{(d * bw + bw / 2) / W * 100:.2f}%"><b>{k}</b></div>' for d, k, _ in EV)
evlist = "".join(f'<div class="ev"><b>{k}</b><span>{t}</span><small>{["3 May", "11 May", "19 May"][i]}</small></div>' for i, (_, k, t) in enumerate(EV))

FUN = [("Impressions", "3.1M", 100, E, ""), ("Clicks", "38.4K", 78, T, "1.24% clicked"), ("Leads", "684", 56, A, "1.8% of clicks"),
       ("Qualified", "251", 38, S, "37% of leads · CRM"), ("Sold", "7 units", 22, SA, "22.1M EGP · CRM")]
fun = "".join(f'<div class="fr"><span class="fl">{n}</span><div class="fb"><i style="width:{w}%;background:{c}"><b>{v}</b></i></div><small>{s}</small></div>' for n, v, w, c, s in FUN)


def thumb(kind):
    if kind == "sunset":
        return '<div class="th" style="background:linear-gradient(180deg,#FFB86B 0%,#F7826A 45%,#3B6F8F 46%,#1E4E6C 100%)"><i class="sun" style="background:#FFE7A8;left:58%;top:22%"></i><i class="bld" style="left:10%;height:55%"></i><i class="bld" style="left:28%;height:40%;width:14%"></i><span class="fmt">Video · 0:22</span></div>'
    if kind == "sea":
        return '<div class="th" style="background:linear-gradient(180deg,#BFE7F5 0%,#8FD1EA 50%,#1E8FB5 51%,#0E6A8C 100%)"><i class="sun" style="background:#fff;left:70%;top:14%;width:26px;height:26px"></i><i class="wave"></i><span class="fmt">Video · 0:15</span></div>'
    if kind == "plan":
        return '<div class="th" style="background:#F4F1E8"><i class="room" style="left:12%;top:26%;width:38%;height:32%"></i><i class="room" style="left:52%;top:26%;width:34%;height:56%"></i><i class="room" style="left:12%;top:60%;width:38%;height:22%"></i><span class="fmt dk">Carousel · 5 cards</span></div>'
    return '<div class="th" style="background:linear-gradient(160deg,#0B2A1F,#0E8A50)"><span class="big">From<br>3.2M EGP</span><span class="fmt">Image</span></div>'


ADS = [
    ("sunset", "Sunset tour", "Families 30–45", ("Best performer", "#E3F7EC", "#0E8A50"), "141K", "1.71%", "318", "443", "1.9", [3, 4, 5, 6, 7, 8, 8, 9], E),
    ("sea", "Sea view · 15s", "Families 30–45", ("Getting tired", "#FDF2DC", "#9A6A0C"), "128K", "0.92%", "176", "727", "4.1", [8, 8, 7, 6, 5, 4, 3, 3], SA),
    ("plan", "Floor plans · 2–3 bed", "Investors", ("Steady", "#EEF1EE", "#55625B"), "86K", "1.08%", "122", "705", "2.2", [5, 5, 5, 6, 5, 6, 6, 6], T),
    ("price", "From 3.2M EGP", "Retargeting · site visitors", ("Learning", "#E4F1FC", "#1F6FB0"), "57K", "1.36%", "68", "838", "1.4", [2, 3, 3, 4, 4, 5, 5, 5], S),
]
ads = ""
for k, n, aset, (bt, bbg, bfg), sp, ctr_, ld, cp, fq, tr, col in ADS:
    fqw = min(float(fq) / 5, 1) * 100
    fqc = CO if float(fq) > 3.5 else (SA if float(fq) > 2.5 else E)
    ads += f'''<div class="ad">{thumb(k)}<div class="ab"><div class="an"><b>{n}</b><span class="bd" style="background:{bbg};color:{bfg}">{bt}</span></div><small>{aset}</small>
      <div class="am"><div><span>Spend</span><b>{sp}</b></div><div><span>CTR</span><b>{ctr_}</b></div><div><span>Leads</span><b>{ld}</b></div><div><span>Cost / lead</span><b>{cp}</b></div></div>
      <div class="fq"><span>Frequency {fq}</span><div><i style="width:{fqw:.0f}%;background:{fqc}"></i></div></div>{spark(tr, col, 200, 26, False)}</div></div>'''

main = f'''<main>
  <div class="crumb"><span>Campaigns</span> / <span>Meta</span> / <b>Sea View Residences · Leads</b></div>
  <div class="top">
    <div>
      <div class="tline"><span class="pb"><i></i>Meta</span><h1>Sea View Residences · Leads</h1><span class="st2" style="background:#E3F7EC;color:#0E8A50">Active</span><span class="vd2">↑ Scale</span></div>
      <div class="sub">Nile Homes Coast · Nile Homes · Leads objective · 14,000 EGP a day · running since 12 Mar</div>
    </div>
    <div class="acts"><span class="b2">Copy as new campaign</span><span class="b1">Share report</span></div>
  </div>
  <div class="filters">
    <span class="f on"><b>Last 30 days</b> ⌄</span>
    <span class="seg"><span class="on">EGP</span><span>USD · account</span></span>
    <span class="tagsel"><span class="lbl">Tags</span><span class="tc on">✓ Sea View</span><span class="tc">Launch</span><span class="tc">Brand</span><span class="tc add">+</span></span>
  </div>

  <section class="story">
    <div class="sl">
      <span class="kick">In plain words</span>
      <h2>Your <em>best lead source</em> this month, and it still has room to grow.</h2>
      <ul>
        <li><i style="background:{E}"></i>684 leads at 602 EGP each, 27% below your average.</li>
        <li><i style="background:{SA}"></i>The “Sea view” video is getting tired: people saw it 4 times and clicks fell 32%.</li>
        <li><i style="background:{S}"></i>7 units sold from these leads so far, worth 22.1M EGP (from your CRM).</li>
      </ul>
      <div class="sa"><span class="tb">Swap the tired video</span><span class="tb gh">Add 3K a day</span><span class="tl">Not now</span></div>
    </div>
    <div class="sr">
      <div class="note2">“Sunset tour is doing the heavy lifting. Let’s give it the video’s budget.”<span>your Gildana analyst</span></div>
    </div>
  </section>

  <div class="kpis">{kpis}</div>

  <div class="row2">
    <div class="card">
      <div class="ch"><h3>Day by day</h3><div class="lgd" style="margin:0"><span><i style="background:{E}"></i>Spend</span><span><i style="background:{SA};height:3px;border-radius:2px"></i>Cost / lead</span><span><i style="background:{S};height:3px;border-radius:2px"></i>CTR</span><span><i style="background:#10201A;border-radius:50%"></i>Changes</span></div></div>
      <div class="dchart">
        <div class="pins">{pins}</div>
        <svg viewBox="0 0 {W} {H}" preserveAspectRatio="none" width="100%" height="{H}">
          <g stroke="#EEF1EC">{"".join(f'<line x1="0" x2="{W}" y1="{y}" y2="{y}"/>' for y in (60, 120, 180))}</g>
          {bars}{marks}
          <path d="{cpl_d}" fill="none" stroke="{SA}" stroke-width="2.6" vector-effect="non-scaling-stroke" stroke-linejoin="round"/>
          <path d="{ctr_d}" fill="none" stroke="{S}" stroke-width="2.2" vector-effect="non-scaling-stroke" stroke-linejoin="round"/>
        </svg>
      </div>
      <div class="xl"><span>1 May</span><span>8 May</span><span>15 May</span><span>22 May</span><span>30 May</span></div>
      <div class="evs">{evlist}</div>
    </div>
    <div class="card">
      <div class="ch"><h3>From view to sale</h3><span class="sub" style="margin:0">ads + CRM</span></div>
      <div class="fun">{fun}</div>
      <p class="fn">Qualified and sold come from your CRM, matched to this campaign’s leads.</p>
    </div>
  </div>

  <div class="card tabc">
    <nav class="tabs3"><span>Ad sets <em>3</em></span><span class="on">Ads <em>4</em></span><span>Breakdowns</span><span>Targeting</span><span>Leads <em>684</em></span></nav>
    <div class="setf"><span class="lbl">Show</span><span class="sc on">All ad sets</span><span class="sc">Families 30–45</span><span class="sc">Investors</span><span class="sc">Retargeting · site visitors</span><span class="sp"></span><span class="f">Sort: leads ⌄</span><span class="f">Cards ▦ · Table ☰</span></div>
    <div class="ads">{ads}</div>
  </div>
  <div class="ex">Design concept · example data</div>
</main>'''

css = '''
.crumb{font-size:12.5px;color:#9AA49E;margin-bottom:10px}.crumb span{color:#66736C}.crumb b{color:var(--ink);font-weight:500}
.tline{display:flex;align-items:center;gap:10px;flex-wrap:wrap}
.pb{display:flex;align-items:center;gap:6px;font-size:12px;font-weight:600;border:1px solid var(--line);background:#fff;border-radius:99px;padding:4px 10px}.pb i{width:9px;height:9px;border-radius:50%;background:#12B76A}
.st2{font-size:12px;font-weight:600;border-radius:99px;padding:4px 10px}
.vd2{font-size:12px;font-weight:700;color:#0B2A1F;background:#C6F36B;border-radius:99px;padding:4px 10px}
.seg{display:flex;background:#fff;border:1px solid var(--line);border-radius:99px;padding:3px;font-size:12.5px}.seg span{padding:4px 11px;border-radius:99px;color:var(--muted)}.seg .on{background:#EAF6EE;color:#0B2A1F;font-weight:600}
.tagsel{display:flex;align-items:center;gap:6px;margin-left:8px}.lbl{font-size:12px;color:#9AA49E;margin-right:2px}
.tc{font-size:12px;border:1px solid var(--line);background:#fff;border-radius:8px;padding:5px 9px;color:var(--muted)}.tc.on{background:#E3F7EC;border-color:#BFE5CE;color:#0E8A50;font-weight:600}.tc.add{border-style:dashed;color:#0E8A50}
.story{margin-top:18px;display:grid;grid-template-columns:1fr 330px;gap:18px;background:linear-gradient(120deg,#FBF8EF,#F2F7EC);border:1px solid #E7E4D6;border-radius:18px;padding:20px 22px}
.kick{font-family:Caveat,cursive;font-size:20px;color:#0E8A50}
.story h2{font-family:"Instrument Serif",serif;font-weight:400;font-size:31px;line-height:1.08;margin-top:2px}.story h2 em{color:#0E8A50}
.story ul{list-style:none;margin-top:12px;display:grid;gap:7px}.story li{display:flex;gap:10px;align-items:baseline;font-size:13.5px;color:#33413A}.story li i{flex:none;width:8px;height:8px;border-radius:50%;transform:translateY(-1px)}
.sa{display:flex;gap:8px;align-items:center;margin-top:14px}.sa .tb{font-size:12.5px;font-weight:600;color:#fff;background:#12B76A;border-radius:9px;padding:7px 12px}.sa .tb.gh{background:#fff;color:#0B2A1F;border:1px solid var(--line)}.sa .tl{font-size:12.5px;color:var(--muted);margin-left:4px}
.sr{display:flex;align-items:center;justify-content:center}
.note2{font-family:Caveat,cursive;font-size:23px;line-height:1.15;color:#0B2A1F;background:#FFF7D6;border-radius:4px;padding:16px 18px;transform:rotate(2deg);box-shadow:0 10px 22px -14px rgba(0,0,0,.4)}.note2 span{display:block;font-size:17px;color:#9A6A0C;margin-top:6px}
.row2{display:grid;grid-template-columns:1.7fr 1fr;gap:14px;margin-top:14px}
.dchart{position:relative;margin-top:22px}
.pins{position:absolute;left:0;right:0;top:-14px;height:0}
.pin{position:absolute;transform:translateX(-50%)}.pin b{display:grid;place-items:center;width:22px;height:22px;border-radius:50%;background:#10201A;color:#fff;font-size:11px;box-shadow:0 0 0 3px #fff}
.evs{display:flex;gap:10px;margin-top:12px}.ev{flex:1;display:flex;align-items:center;gap:8px;background:#F5F6F2;border-radius:10px;padding:8px 10px;font-size:12.5px}
.ev b{flex:none;width:20px;height:20px;border-radius:50%;background:#10201A;color:#fff;display:grid;place-items:center;font-size:10.5px}.ev small{margin-left:auto;color:#9AA49E;white-space:nowrap}
.fun{display:grid;gap:12px;margin-top:16px}
.fr{display:grid;grid-template-columns:78px 1fr;gap:4px 10px;align-items:center}.fl{font-size:12.5px;color:#33413A}
.fb{height:28px;background:#F5F6F2;border-radius:8px;overflow:hidden}.fb i{display:flex;align-items:center;height:100%;border-radius:8px;padding-left:10px}.fb b{font-size:12.5px;color:#fff;white-space:nowrap}
.fr small{grid-column:2;font-size:11.5px;color:var(--muted)}
.fn{font-size:11.5px;color:#9AA49E;margin-top:14px}
.tabc{margin-top:14px;padding:0}
.tabs3{display:flex;flex-direction:row;gap:4px;margin:0;padding:0 16px;border-bottom:1px solid var(--line)}.tabs3 span{font-size:13.5px;color:var(--muted);padding:14px 12px 12px;border-bottom:2px solid transparent;display:flex;gap:6px;align-items:center}
.tabs3 span.on{color:#0B2A1F;font-weight:600;border-color:#12B76A}.tabs3 em{font-style:normal;font-size:11px;background:#F1F3EF;border-radius:99px;padding:0 7px;color:#55625B}
.setf{display:flex;align-items:center;gap:6px;padding:12px 16px}.sc{font-size:12.5px;border:1px solid var(--line);border-radius:99px;padding:5px 11px;color:#33413A}.sc.on{background:#0B2A1F;color:#fff;border-color:#0B2A1F}.setf .sp{flex:1}.setf .f{font-size:12px;padding:6px 11px}
.ads{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;padding:4px 16px 18px}
.ad{border:1px solid var(--line);border-radius:16px;overflow:hidden;background:#fff}
.th{position:relative;height:150px;overflow:hidden}.th i{position:absolute;display:block}
.sun{width:34px;height:34px;border-radius:50%}
.bld{bottom:0;width:16%;background:#16324A;border-radius:3px 3px 0 0}
.wave{left:-10%;right:-10%;bottom:28%;height:10px;border-radius:50%;border-top:3px solid rgba(255,255,255,.55)}
.room{border:2.5px solid #0B2A1F;border-radius:2px;background:#fff}
.big{position:absolute;left:16px;bottom:30px;font-family:"Instrument Serif",serif;font-size:30px;line-height:1;color:#fff}
.fmt{position:absolute;left:10px;top:10px;font-size:11px;font-weight:600;color:#fff;background:rgba(0,0,0,.35);border-radius:6px;padding:2px 7px}.fmt.dk{background:rgba(11,42,31,.8)}
.ab{padding:12px 14px}.an{display:flex;justify-content:space-between;align-items:center;gap:8px}.an b{font-size:14px}.bd{font-size:10.5px;font-weight:700;border-radius:99px;padding:2px 8px;white-space:nowrap}
.ab>small{font-size:12px;color:var(--muted)}
.am{display:grid;grid-template-columns:repeat(4,1fr);gap:4px;margin:12px 0 10px}.am span{display:block;font-size:10.5px;color:#9AA49E}.am b{font-size:13.5px;font-variant-numeric:tabular-nums}
.fq{display:flex;align-items:center;gap:8px;font-size:11.5px;color:var(--muted);margin-bottom:6px}.fq div{flex:1;height:5px;background:#EEF1EC;border-radius:99px;overflow:hidden}.fq i{display:block;height:100%;border-radius:99px}
'''

html = re.sub(r"<main>.*?</main>", lambda m: main, html, flags=re.S)
html = html.replace("</style>", css + "</style>", 1).replace("<title>Signalytics — dashboard concept", "<title>Signalytics — campaign concept")
open(OUT, "w").write(html)
os.remove(TMP)
print("ok")
