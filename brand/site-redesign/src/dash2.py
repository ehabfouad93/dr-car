"""Sidebar redesign: build the dashboard from dash.py, then swap the sidebar for the new design."""
import re

src = open("brand/site-redesign/src/dash.py").read()
src = src.replace('OUT = "/home/user/dr-car/brand/site-redesign/dashboard-concept.html"',
                  'OUT = "/home/user/dr-car/brand/site-redesign/dashboard-sidebar-v2.html"')
ns = {}
exec(src, ns)
OUT = ns["OUT"]
ICON = ns["ICON"]
html = open(OUT).read()


def ic(name, size=18):
    return f'<svg viewBox="0 0 24 24" width="{size}" height="{size}" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{ICON[name]}</svg>'


def item(name, meta="", on=False):
    return f'<div class="si{" on" if on else ""}">{ic(name)}<span>{name}</span>{meta}</div>'


cnt = lambda n: f'<span class="ct">{n}</span>'
dot = lambda c, t: f'<span class="sig"><i style="background:{c}"></i>{t}</span>'
up = lambda t: f'<span class="sg up2">{t}</span>'

PL = [("Meta", "#12B76A"), ("Google", "#0E9384"), ("TikTok", "#2ED3B7"), ("LinkedIn", "#3B9EEB"), ("Snap", "#8ACB1F"), ("DV360", "#F3B547")]

sidebar = f'''<aside class="side2">
  <div class="brand"><svg width="30" height="30"><use href="#mk2"/></svg><span><b>Signalytics</b><small>by Gildana</small></span>
    <span class="col"><svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.8"><rect x="3" y="4" width="18" height="16" rx="3"/><path d="M9 4v16"/></svg></span></div>

  <div class="client">
    <span class="cl">N</span>
    <span class="cm"><b>Nile Homes</b><small>{"".join(f'<i style="background:{c}" title="{n}"></i>' for n, c in PL)} 8 accounts</small></span>
    <span class="sw2"><svg viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="currentColor" stroke-width="2"><path d="M8 9l4-4 4 4M8 15l4 4 4-4"/></svg></span>
  </div>

  <div class="ask"><svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="#0E8A50" stroke-width="1.9" stroke-linecap="round"><path d="M12 3l1.8 4.7L18.5 9.5l-4.7 1.8L12 16l-1.8-4.7L5.5 9.5l4.7-1.8z"/></svg>
    <span>Search or ask anything…</span><kbd>⌘K</kbd></div>

  <div class="today">
    <div class="ring"><svg viewBox="0 0 36 36" width="40" height="40"><circle cx="18" cy="18" r="15" fill="none" stroke="#E2EADF" stroke-width="4"/>
      <circle cx="18" cy="18" r="15" fill="none" stroke="#12B76A" stroke-width="4" stroke-linecap="round" stroke-dasharray="31.4 94.2" transform="rotate(-90 18 18)"/></svg><b>1/3</b></div>
    <div><b>Today</b><small>2 things left · ~10 min</small></div>
    <span class="go">→</span>
  </div>

  <nav>
    <div class="grp">Analyse</div>
    {item("Overview", "", True)}
    {item("Performance", up("+16%"))}
    {item("Campaigns", cnt("42"))}
    {item("Creatives", dot("#F3B547", "2 tired"))}
    {item("Spend", '<span class="pace"><i style="width:68%"></i></span>')}

    <div class="grp">Customers</div>
    {item("Audiences", cnt("12"))}
    {item("Customers", dot("#3B9EEB", "+38 new"))}
    {item("Revenue")}

    <div class="grp">Channels</div>
    <div class="chips">{"".join(f'<span class="chip"><i style="background:{c}"></i>{n}</span>' for n, c in [("Google", "#0E9384"), ("Programmatic", "#F3B547"), ("Websites", "#3B9EEB")])}</div>

    <div class="grp">Share</div>
    {item("Reports", dot("#12B76A", "1 approved"))}
  </nav>

  <div class="foot">
    <div class="sync"><span class="pulse"></span><span><b>All 8 accounts synced</b><small>12 min ago · next at 10:00</small></span></div>
    <div class="setrow">
      <span class="sb2">{ic("Ad accounts", 16)}</span><span class="sb2">{ic("Companies", 16)}</span><span class="sb2">{ic("Team", 16)}</span><span class="sb2">{ic("Settings", 16)}</span>
      <span class="lang2">ع</span>
    </div>
    <div class="me2"><span class="av2">M</span><span><b>Marketing team</b><small>Owner · Nile Homes</small></span>
</div>
  </div>
</aside>'''

mark = '''<svg width="0" height="0" style="position:absolute"><defs><symbol id="mk2" viewBox="0 0 64 64">
  <rect width="64" height="64" rx="16" fill="#0B2A1F"/>
  <g fill="none" stroke-linecap="round" stroke-width="4"><path d="M18.6 18.6 A19 19 0 0 0 18.6 45.4" stroke="#6CE9A6" opacity=".75"/><path d="M45.4 18.6 A19 19 0 0 1 45.4 45.4" stroke="#6CE9A6" opacity=".75"/><path d="M24.2 24.2 A11 11 0 0 0 24.2 39.8" stroke="#C6F36B"/><path d="M39.8 24.2 A11 11 0 0 1 39.8 39.8" stroke="#C6F36B"/></g>
  <rect x="26.4" y="32.5" width="3.4" height="5.5" rx="1.7" fill="#fff"/><rect x="30.3" y="28.8" width="3.4" height="9.2" rx="1.7" fill="#fff"/><rect x="34.2" y="25" width="3.4" height="13" rx="1.7" fill="#C6F36B"/></symbol></defs></svg>'''

css = '''
body{grid-template-columns:288px 1fr!important}
.side2{margin:14px 0 14px 14px;background:#FFFFFF;border:1px solid #E4E8E2;border-radius:22px;padding:16px 14px;display:flex;flex-direction:column;gap:10px;box-shadow:0 1px 2px rgba(16,32,26,.04),0 12px 32px -18px rgba(16,32,26,.18);position:sticky;top:14px;align-self:start;height:calc(100vh - 28px);overflow:hidden}
.side2:before{content:"";position:absolute;inset:0 0 auto 0;height:150px;background:radial-gradient(120% 90% at 0% 0%,#EAF7EE 0%,rgba(255,255,255,0) 70%);pointer-events:none}
.side2>*{position:relative}
.brand{display:flex;align-items:center;gap:10px;padding:2px 4px 6px}
.brand b{display:block;font-family:"Inter Display",Inter;font-size:18px;font-weight:600;letter-spacing:-.02em;line-height:1}
.brand small{display:block;font-family:Caveat,cursive;font-size:15px;color:#0E8A50;line-height:1;margin-top:2px}
.col{margin-left:auto;color:#8A958F;width:30px;height:30px;border-radius:9px;display:grid;place-items:center;border:1px solid #E9EDE7}
.client{display:flex;align-items:center;gap:10px;background:#F5F6F2;border-radius:14px;padding:9px 10px}
.cl{width:34px;height:34px;border-radius:10px;background:#0B2A1F;color:#C6F36B;display:grid;place-items:center;font-family:"Instrument Serif",serif;font-size:21px}
.cm b{display:block;font-size:14px}.cm small{display:flex;align-items:center;gap:3px;font-size:11px;color:#66736C;margin-top:3px}
.cm small i{width:8px;height:8px;border-radius:50%;margin-right:0}
.cm small i:last-of-type{margin-right:5px}
.sw2{margin-left:auto;color:#8A958F}
.ask{display:flex;align-items:center;gap:9px;border:1.5px solid #CDEBD9;background:linear-gradient(180deg,#F6FCF8,#FFFFFF);border-radius:12px;padding:10px 11px;font-size:13px;color:#66736C}
.ask kbd{margin-left:auto;font-family:Inter;font-size:10.5px;border:1px solid #E1E6DF;border-bottom-width:2px;border-radius:6px;padding:1px 6px;color:#66736C;background:#fff}
.today{display:flex;align-items:center;gap:11px;background:#0B2A1F;color:#fff;border-radius:16px;padding:10px 12px}
.ring{position:relative;width:40px;height:40px}.today .ring b{position:absolute;inset:0;display:grid;place-items:center;font-size:11px}
.ring circle:first-child{stroke:rgba(255,255,255,.14)}
.today>div b{display:block;font-size:14px}.today small{font-size:11.5px;color:#A3BDB0}
.go{margin-left:auto;width:28px;height:28px;border-radius:50%;background:#C6F36B;color:#0B2A1F;display:grid;place-items:center;font-weight:700}
nav{display:flex;flex-direction:column;gap:1px;margin-top:2px}
.grp{font-size:10.5px;font-weight:600;letter-spacing:.12em;text-transform:uppercase;color:#9AA49E;padding:12px 8px 5px}
.si{display:flex;align-items:center;gap:10px;font-size:13.5px;color:#33413A;padding:7px 8px;border-radius:10px}
.si svg{color:#7D8A83;flex:none}
.si.on{background:#EAF6EE;color:#0B2A1F;font-weight:600;box-shadow:inset 0 0 0 1px #D3ECDD}
.si.on svg{color:#0E8A50}
.si.on:after{content:"";margin-left:auto;width:7px;height:7px;border-radius:50%;background:#12B76A;box-shadow:0 0 0 3px rgba(18,183,106,.18)}
.ct{margin-left:auto;font-size:11px;color:#66736C;background:#F1F3EF;border-radius:99px;padding:1px 7px;font-variant-numeric:tabular-nums}
.sig{margin-left:auto;display:flex;align-items:center;gap:5px;font-size:11px;color:#66736C}.sig i{width:7px;height:7px;border-radius:50%}
.sg{margin-left:auto;font-size:11px;font-weight:700;border-radius:99px;padding:1px 7px}.up2{background:#E3F7EC;color:#0E8A50}
.pace{margin-left:auto;width:44px;height:5px;border-radius:99px;background:#EEF1EC;overflow:hidden}.pace i{display:block;height:100%;background:linear-gradient(90deg,#12B76A,#2ED3B7);border-radius:99px}
.chips{display:flex;flex-wrap:wrap;gap:6px;padding:2px 6px}
.chip{display:flex;align-items:center;gap:6px;font-size:12.5px;color:#33413A;border:1px solid #E4E8E2;border-radius:99px;padding:5px 10px}.chip i{width:8px;height:8px;border-radius:3px}
.foot{margin-top:auto;display:flex;flex-direction:column;gap:10px;padding-top:12px}
.sync{display:flex;align-items:center;gap:10px;background:#F5F6F2;border-radius:12px;padding:9px 11px}
.sync b{display:block;font-size:12.5px}.sync small{font-size:11px;color:#66736C}
.pulse{width:9px;height:9px;border-radius:50%;background:#12B76A;box-shadow:0 0 0 4px rgba(18,183,106,.16),0 0 0 8px rgba(18,183,106,.07)}
.setrow{display:flex;gap:6px}
.sb2{width:36px;height:34px;border-radius:10px;border:1px solid #E4E8E2;display:grid;place-items:center;color:#66736C}
.lang2{margin-left:auto;height:34px;padding:0 12px;border-radius:10px;background:#0B2A1F;color:#fff;display:grid;place-items:center;font-size:14px}
.me2{display:flex;align-items:center;gap:10px;border-top:1px solid #EEF1EC;padding-top:12px;position:relative}
.av2{width:34px;height:34px;border-radius:50%;background:linear-gradient(135deg,#C6F36B,#12B76A);color:#0B2A1F;display:grid;place-items:center;font-weight:700}
.me2 b{display:block;font-size:13px}.me2 small{font-size:11px;color:#66736C}
.hand2{position:absolute;right:-2px;top:-12px;font-family:Caveat,cursive;font-size:15px;color:#0E8A50;transform:rotate(-4deg)}
'''

html = re.sub(r'<aside class="side">.*?</aside>', lambda m: sidebar, html, flags=re.S)
html = html.replace("</style>", css + "</style>", 1).replace("<body>", "<body>" + mark, 1)
open(OUT, "w").write(html)
print("ok")
