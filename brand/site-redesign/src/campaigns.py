"""Signalytics Campaigns page concept: same shell and light sidebar as the dashboard. Design mockup only, example data."""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "campaigns-concept.html")

# Build the dashboard shell with Campaigns active, then swap the main area.
src = open(os.path.join(HERE, "dash2.py")).read()
src = src.replace('item("Overview", "", True)', 'item("Overview")').replace('item("Campaigns", cnt("42"))', 'item("Campaigns", cnt("42"), True)')
src = src.replace("brand/site-redesign/src/dash.py", os.path.join(HERE, "dash.py"))
TMP = "/tmp/claude-0/s/055449407292/scratchpad/tmp-shell.html"
src = src.replace("""'OUT = "/home/user/dr-car/brand/site-redesign/dashboard-concept.html"')""", f"""'OUT = "{TMP}"')""")
assert TMP in src
cwd = os.getcwd()
os.chdir(os.path.join(HERE, "..", "..", ".."))
ns = {"__file__": os.path.join(HERE, "dash2.py")}
exec(src, ns)
os.chdir(cwd)
html = open(ns["OUT"]).read()
SPARK = ns["ns"]["spark"]

E, T, A, S, L, SA, CO = "#12B76A", "#0E9384", "#2ED3B7", "#3B9EEB", "#8ACB1F", "#F3B547", "#F0705A"
PLAT = {"Meta": E, "Google Ads": T, "TikTok": A, "LinkedIn": S, "Snapchat": L, "DV360": SA}
TAGS = {"Sea View": E, "Launch": A, "Brand": T, "Ramadan": SA, "Offices": S}
VERD = {"Scale": ("#E3F7EC", "#0E8A50", "↑"), "Keep": ("#EEF1EE", "#55625B", "→"), "Watch": ("#FDF2DC", "#9A6A0C", '<svg viewBox="0 0 24 24" width="12" height="12" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>'), "Fix": ("#FDECE8", "#B4432F", "!")}
STAT = {"Active": ("#E3F7EC", "#0E8A50"), "Learning": ("#E4F1FC", "#1F6FB0"), "Review": ("#FDF2DC", "#9A6A0C"), "Paused": ("#EEF1EE", "#66736C")}

# name, platform, account·company, tags, status, objective, spend K, budget pace %, impr, clicks, ctr, leads, cpl, roas, verdict, trend
C = [
    ("Sea View Residences · Leads", "Meta", "Nile Homes Coast", ["Sea View"], "Active", "Leads", 412, 92, "3.1M", "38.4K", "1.24%", 684, 602, "5.1×", "Scale", [3, 4, 4, 5, 6, 6, 7, 8]),
    ("Brand search · Arabic + English", "Google Ads", "Nile Homes", ["Brand"], "Active", "Sales", 288, 118, "1.2M", "61.0K", "5.08%", 401, 718, "6.3×", "Scale", [4, 4, 5, 5, 6, 6, 6, 7]),
    ("Lookalike 3% · Prospecting", "Meta", "Nile Homes Coast", ["Sea View"], "Review", "Leads", 231, 100, "2.6M", "19.2K", "0.74%", 139, 1662, "1.4×", "Fix", [6, 6, 5, 5, 4, 4, 3, 3]),
    ("Short video · Launch teaser", "TikTok", "Nile Homes City", ["Launch"], "Active", "Awareness", 176, 85, "4.4M", "22.9K", "0.52%", 214, 822, "2.3×", "Keep", [3, 3, 4, 4, 5, 5, 5, 6]),
    ("Decision makers · Offices", "LinkedIn", "Nile Business Parks", ["Offices"], "Active", "Leads", 169, 96, "610K", "4.1K", "0.67%", 96, 1760, "3.2×", "Watch", [4, 4, 4, 5, 5, 5, 5, 6]),
    ("Performance Max · Units", "Google Ads", "Nile Homes City", ["Launch"], "Learning", "Sales", 142, 71, "2.0M", "17.3K", "0.86%", 188, 755, "4.0×", "Keep", [2, 3, 3, 4, 4, 5, 6, 6]),
    ("Ramadan offer · Retargeting", "Meta", "Nile Homes", ["Ramadan"], "Active", "Sales", 121, 88, "940K", "14.8K", "1.57%", 233, 519, "5.8×", "Scale", [3, 3, 4, 5, 5, 6, 7, 7]),
    ("Sea view · Carousel test", "Meta", "Nile Homes Coast", ["Sea View"], "Paused", "Leads", 64, 0, "720K", "5.2K", "0.72%", 58, 1103, "1.9×", "Watch", [5, 5, 5, 4, 4, 4, 3, 3]),
]
AVG_CPL = 827

rows = ""
for i, (n, p, acc, tags, st, obj, sp, pace, im, cl, ctr, ld, cpl, ro, v, tr) in enumerate(C):
    sbg, sfg = STAT[st]
    vbg, vfg, vi = VERD[v]
    sel = i in (2, 7)
    tagh = "".join(f'<span class="tg2" style="--c:{TAGS[t]}">{t}</span>' for t in tags)
    ratio = cpl / AVG_CPL
    barc = CO if ratio > 1.5 else (SA if ratio > 1.1 else E)
    pace_c = CO if pace > 110 else (E if pace >= 80 else "#B6C2BB")
    pace_txt = "paused" if pace == 0 else f"{pace}% of plan"
    rows += f'''<tr class="{"sel" if sel else ""}">
      <td class="cb"><span class="box{" on" if sel else ""}">{"✓" if sel else ""}</span></td>
      <td class="nm"><b>{n}</b><small><i style="background:{PLAT[p]}"></i>{p} · {acc}</small><div class="tgs">{tagh}</div></td>
      <td><span class="st2" style="background:{sbg};color:{sfg}">{st}</span><small class="ob">{obj}</small></td>
      <td class="num"><b>{sp}K</b><div class="pc"><i style="width:{min(pace, 100)}%;background:{pace_c}"></i></div><small class="pt">{pace_txt}</small></td>
      <td class="num">{im}</td><td class="num">{cl}</td><td class="num">{ctr}</td><td class="num"><b>{ld}</b></td>
      <td class="num"><div class="cplc"><span>{cpl:,}</span><div><i style="width:{min(ratio / 2.2, 1) * 100:.0f}%;background:{barc}"></i><em style="left:{1 / 2.2 * 100:.0f}%"></em></div></div></td>
      <td class="num"><b>{ro}</b></td>
      <td style="width:96px">{SPARK(tr, PLAT[p], 90, 26, False)}</td>
      <td><span class="vd" style="background:{vbg};color:{vfg}"><b>{vi}</b>{v}</span></td>
    </tr>'''

# Quadrant: spend vs cost per lead, bubble = leads.
W, H = 760, 340
qx = lambda sp: 40 + sp / 480 * (W - 60)
qy = lambda cpl: 20 + (cpl - 400) / 1500 * (H - 50)
bubbles = ""
for n, p, acc, tags, st, obj, sp, pace, im, cl, ctr, ld, cpl, ro, v, tr in C:
    r = 6 + ld ** 0.5 * 0.55
    x, y = qx(sp), qy(cpl)
    bubbles += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="{PLAT[p]}" fill-opacity=".85" stroke="#fff" stroke-width="2"/>'
ay = qy(AVG_CPL)
lab = lambda x, y, t, anchor="start": f'<text x="{x}" y="{y}" font-size="11.5" fill="#33413A" text-anchor="{anchor}" font-weight="600">{t}</text>'
quad = f'''<svg viewBox="0 0 {W} {H}" width="100%" style="display:block">
  <rect x="{qx(220):.0f}" y="10" width="{W - qx(220) - 10:.0f}" height="{ay - 10:.0f}" rx="10" fill="#EAF7EE"/>
  <rect x="{qx(220):.0f}" y="{ay:.0f}" width="{W - qx(220) - 10:.0f}" height="{H - ay - 30:.0f}" rx="10" fill="#FDF0EC"/>
  <line x1="40" x2="{W - 10}" y1="{ay:.0f}" y2="{ay:.0f}" stroke="#9AA49E" stroke-dasharray="4 4"/>
  <text x="50" y="{ay + 16:.0f}" font-size="10.5" fill="#66736C">average 827 EGP per lead</text>
  <text x="{qx(220) + 12:.0f}" y="30" font-size="11" fill="#0E8A50" font-weight="700">SCALE · cheap leads, big budget</text>
  <text x="{qx(220) + 10:.0f}" y="{H - 40}" font-size="11" fill="#B4432F" font-weight="700">FIX OR CUT · costly leads, big budget</text>
  <line x1="40" x2="40" y1="10" y2="{H - 30}" stroke="#E4E8E2"/><line x1="40" x2="{W - 10}" y1="{H - 30}" y2="{H - 30}" stroke="#E4E8E2"/>
  <text x="40" y="{H - 12}" font-size="10.5" fill="#9AA49E">less spend</text><text x="{W - 10}" y="{H - 12}" font-size="10.5" fill="#9AA49E" text-anchor="end">more spend →</text>
  <text x="30" y="22" font-size="10.5" fill="#9AA49E" text-anchor="end" transform="rotate(-90 30 22)">← cheaper leads</text>
  {bubbles}
  {lab(qx(412), qy(602) + 34, "Sea View", "middle")}{lab(qx(288) - 20, qy(718) + 4, "Brand search", "end")}{lab(qx(231) + 16, qy(1662) + 4, "Lookalike 3%")}{lab(qx(121) - 14, qy(519) + 4, "Ramadan", "end")}
</svg>'''

legend = "".join(f'<span><i style="background:{c}"></i>{n}</span>' for n, c in list(PLAT.items())[:4])

main = f'''<main>
  <div class="top">
    <div><h1>Campaigns</h1><div class="sub">42 campaigns · 1 May → 30 May 2026 · EGP</div></div>
    <div class="acts"><span class="fresh"><i></i>Updated 12 min ago</span><span class="b2">Download CSV</span><span class="b1">+ New campaign</span></div>
  </div>
  <div class="filters">
    <span class="f on"><b>Last 30 days</b> ⌄</span><span class="f">All platforms ⌄</span><span class="f">All companies ⌄</span><span class="f">8 ad accounts ⌄</span><span class="f">Tag: any ⌄</span>
  </div>

  <div class="cgrid">
    <div class="card">
      <div class="ch"><h3>Where your money goes</h3><span class="lgd" style="margin:0">{legend}</span></div>
      <p class="hint">Each circle is a campaign. Bigger means more leads. Above the line, leads cost less than your average.</p>
      {quad}
    </div>
    <div class="side-cards">
      <div class="mini win"><span class="mk">↑</span><div><b>3 campaigns bring 54% of your leads</b><p>Sea View, Brand search and Ramadan. All three have budget room to grow.</p><span class="lk">Show them →</span></div></div>
      <div class="mini bad"><span class="mk">!</span><div><b>Lookalike 3% costs 2× your average lead</b><p>231K EGP this month for 139 leads. Moving half to Sea View would add about 190 leads.</p><span class="lk">Review change →</span></div></div>
      <div class="mini wat"><span class="mk"><svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg></span><div><b>Brand search is 18% ahead of plan</b><p>It will run out on 26 May at this pace.</p><span class="lk">Adjust budget →</span></div></div>
      <div class="note">“We look at this page together every Sunday.”<span>your Gildana analyst</span></div>
    </div>
  </div>

  <div class="card tablecard">
    <div class="tabs">
      <span class="tb2 on">All <em>42</em></span><span class="tb2">Active <em>31</em></span><span class="tb2">Learning <em>4</em></span><span class="tb2">Needs review <em class="r">3</em></span><span class="tb2">Paused <em>4</em></span>
      <span class="sp"></span>
      <span class="srch">⌕ Find a campaign</span><span class="f">Group by: none ⌄</span><span class="f">Columns ⌄</span>
    </div>
    <table class="ct2">
      <tr><th class="cb"><span class="box"></span></th><th>Campaign</th><th>Status</th><th class="num">Spend ↓</th><th class="num">Impr.</th><th class="num">Clicks</th><th class="num">CTR</th><th class="num">Leads</th><th class="num">Cost / lead</th><th class="num">ROAS</th><th>8 weeks</th><th>Verdict</th></tr>
      {rows}
    </table>
    <div class="tfoot"><span>Showing 8 of 42</span><span class="pg"><b>1</b><span>2</span><span>3</span><span>…</span><span>6</span></span></div>
    <div class="bulk"><b>2 selected</b><span class="bb">🏷 Add tag</span><span class="bb">Compare</span><span class="bb">Pause</span><span class="bb ai">✦ Ask AI about these</span><span class="x">×</span></div>
  </div>

  <div class="card tagcard">
    <div class="ch"><h3>Tags</h3><span class="sub" style="margin:0">Group campaigns your own way: a product, a season, a team</span></div>
    <div class="tagrow">
      {"".join(f'<span class="tagbig" style="--c:{c}"><i></i>{n}<small>{k}</small></span>' for (n, c), k in zip(TAGS.items(), ["9 campaigns", "6 campaigns", "4 campaigns", "7 campaigns", "3 campaigns"]))}
      <span class="addtag">+ New tag</span>
    </div>
  </div>
  <div class="ex">Design concept · example data</div>
</main>'''

css = '''
.cgrid{display:grid;grid-template-columns:1.45fr 1fr;gap:14px;margin-top:20px}
.hint{font-size:12.5px;color:var(--muted);margin:4px 0 6px}
.side-cards{display:flex;flex-direction:column;gap:10px}
.mini{display:flex;gap:12px;background:#fff;border:1px solid var(--line);border-radius:16px;padding:14px}
.mini .mk{flex:none;width:30px;height:30px;border-radius:10px;display:grid;place-items:center;font-weight:800}
.mini.win .mk{background:#E3F7EC;color:#0E8A50}.mini.bad .mk{background:#FDECE8;color:#B4432F}.mini.wat .mk{background:#FDF2DC;color:#9A6A0C}
.mini b{font-size:13.5px;display:block}.mini p{font-size:12.5px;color:var(--muted);margin-top:3px;line-height:1.45}
.lk{display:inline-block;font-size:12.5px;font-weight:600;color:#0E8A50;margin-top:6px}
.note{font-family:Caveat,cursive;font-size:21px;color:#0B2A1F;background:#FFF7D6;border-radius:4px;padding:10px 14px;transform:rotate(-1.2deg);box-shadow:0 8px 18px -12px rgba(0,0,0,.35);align-self:flex-start;margin:2px 0 0 10px}
.note span{display:block;font-size:16px;color:#9A6A0C}
.tablecard{margin-top:14px;padding:0;overflow:hidden;position:relative}
.tabs{display:flex;align-items:center;gap:4px;padding:12px 14px;border-bottom:1px solid var(--line)}
.tb2{font-size:13px;color:var(--muted);padding:7px 11px;border-radius:9px;display:flex;gap:7px;align-items:center}
.tb2 em{font-style:normal;font-size:11px;background:#F1F3EF;border-radius:99px;padding:0 7px;color:#55625B}.tb2 em.r{background:#FDECE8;color:#B4432F;font-weight:700}
.tb2.on{background:#0B2A1F;color:#fff;font-weight:600}.tb2.on em{background:rgba(255,255,255,.15);color:#fff}
.tabs .sp{flex:1}.srch{font-size:12.5px;color:#9AA49E;border:1px solid var(--line);border-radius:99px;padding:7px 14px;width:200px;margin-right:4px}
.tabs .f{font-size:12px;padding:6px 11px}
.ct2{margin:0;font-size:13px}.ct2 th{background:#FAFBF9;padding:10px 10px}.ct2 td{padding:11px 10px;border-bottom:1px solid #F0F2EE}
.ct2 tr.sel td{background:#F3FAF5}
.cb{width:34px;padding-left:16px!important}.box{display:inline-grid;place-items:center;width:17px;height:17px;border-radius:5px;border:1.5px solid #C9D1CB;font-size:11px;color:#fff;font-weight:800}.box.on{background:#12B76A;border-color:#12B76A}
.nm b{display:block;font-size:13.5px}.nm small{display:flex;align-items:center;gap:6px;color:var(--muted);font-size:12px;margin-top:2px}.nm small i{width:8px;height:8px;border-radius:50%}
.tgs{display:flex;gap:5px;margin-top:5px}.tg2{font-size:10.5px;font-weight:600;border-radius:6px;padding:1px 7px;color:var(--c);background:color-mix(in srgb,var(--c) 13%,#fff);border:1px solid color-mix(in srgb,var(--c) 30%,#fff)}
.st2{font-size:11.5px;font-weight:600;border-radius:99px;padding:3px 9px;white-space:nowrap}.ob{display:block;font-size:11.5px;color:var(--muted);margin-top:5px}
.pc{width:70px;height:5px;border-radius:99px;background:#EEF1EC;overflow:hidden;margin:5px 0 3px auto}.pc i{display:block;height:100%;border-radius:99px}
.pt{font-size:11px;color:var(--muted);white-space:nowrap}
.cplc{display:flex;flex-direction:column;align-items:flex-end;gap:5px}.cplc div{position:relative;width:76px;height:6px;border-radius:99px;background:#EEF1EC}.cplc i{display:block;height:100%;border-radius:99px}
.cplc em{position:absolute;top:-3px;width:2px;height:12px;background:#10201A;border-radius:2px}
.vd{display:inline-flex;align-items:center;gap:6px;font-size:12px;font-weight:700;border-radius:99px;padding:4px 10px 4px 5px}
.vd b{width:18px;height:18px;border-radius:50%;background:#fff;display:grid;place-items:center;font-size:11px}
.tfoot{display:flex;justify-content:space-between;align-items:center;padding:12px 16px 70px;font-size:12.5px;color:var(--muted)}
.pg{display:flex;gap:4px}.pg>*{width:28px;height:28px;border-radius:8px;display:grid;place-items:center}.pg b{background:#0B2A1F;color:#fff}
.bulk{position:absolute;left:50%;bottom:14px;transform:translateX(-50%);display:flex;align-items:center;gap:8px;background:#0B2A1F;color:#fff;border-radius:16px;padding:8px 8px 8px 16px;font-size:13px;box-shadow:0 18px 40px -16px rgba(11,42,31,.6)}
.bulk b{margin-right:8px}.bb{border:1px solid rgba(255,255,255,.16);border-radius:10px;padding:6px 11px;color:#DDE8E2}.bb.ai{background:#C6F36B;color:#0B2A1F;font-weight:600;border-color:#C6F36B}
.bulk .x{width:28px;height:28px;display:grid;place-items:center;color:#A3BDB0}
.tagcard{margin-top:14px}.tagrow{display:flex;flex-wrap:wrap;gap:8px;margin-top:12px}
.tagbig{display:flex;align-items:center;gap:8px;font-size:13px;font-weight:600;border-radius:12px;padding:8px 12px;background:color-mix(in srgb,var(--c) 10%,#fff);border:1px solid color-mix(in srgb,var(--c) 28%,#fff)}
.tagbig i{width:10px;height:10px;border-radius:3px;background:var(--c)}.tagbig small{font-weight:400;color:var(--muted);font-size:12px}
.addtag{font-size:13px;color:#0E8A50;font-weight:600;border:1.5px dashed #A8DDBF;border-radius:12px;padding:8px 14px}
'''

html = re.sub(r"<main>.*?</main>", lambda m: main, html, flags=re.S)
html = html.replace("</style>", css + "</style>", 1).replace("<title>Signalytics — dashboard concept", "<title>Signalytics — campaigns concept")
open(OUT, "w").write(html)
os.remove(ns["OUT"]) if os.path.abspath(ns["OUT"]) != os.path.abspath(OUT) and ns["OUT"].endswith("tmp-shell.html") else None
print("ok", OUT)
