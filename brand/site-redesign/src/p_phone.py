"""Phone views of the dashboard: four screens side by side. Design mockup only, example data."""
from kit import E, T, A, S, L, SA, CO, PAGES, spark, wave
import os

MK = '''<svg width="0" height="0" style="position:absolute"><defs><symbol id="mk" viewBox="0 0 64 64"><rect width="64" height="64" rx="16" fill="#0B2A1F"/>
<g fill="none" stroke-linecap="round" stroke-width="4"><path d="M18.6 18.6 A19 19 0 0 0 18.6 45.4" stroke="#6CE9A6" opacity=".75"/><path d="M45.4 18.6 A19 19 0 0 1 45.4 45.4" stroke="#6CE9A6" opacity=".75"/><path d="M24.2 24.2 A11 11 0 0 0 24.2 39.8" stroke="#C6F36B"/><path d="M39.8 24.2 A11 11 0 0 1 39.8 39.8" stroke="#C6F36B"/></g>
<rect x="26.4" y="32.5" width="3.4" height="5.5" rx="1.7" fill="#fff"/><rect x="30.3" y="28.8" width="3.4" height="9.2" rx="1.7" fill="#fff"/><rect x="34.2" y="25" width="3.4" height="13" rx="1.7" fill="#C6F36B"/></symbol></defs></svg>'''

I = {
    "home": '<path d="M4 11l8-7 8 7v9H4z"/>',
    "camp": '<path d="M4 10v4h3l6 4V6L7 10H4z"/><path d="M17 9a4 4 0 0 1 0 6"/>',
    "today": '<path d="M9 11l3 3 8-8"/><path d="M20 12v7a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h9"/>',
    "ask": '<path d="M12 3l1.8 4.7L18.5 9.5l-4.7 1.8L12 16l-1.8-4.7L5.5 9.5l4.7-1.8z"/>',
    "more": '<circle cx="5" cy="12" r="1.6"/><circle cx="12" cy="12" r="1.6"/><circle cx="19" cy="12" r="1.6"/>',
}


def ic(k, s=22):
    return f'<svg viewBox="0 0 24 24" width="{s}" height="{s}" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">{I[k]}</svg>'


def tabbar(on):
    items = [("home", "Home"), ("camp", "Campaigns"), ("today", "Today"), ("ask", "Ask"), ("more", "More")]
    out = ""
    for k, n in items:
        badge = '<em>2</em>' if k == "today" else ""
        out += f'<span class="{"on" if k == on else ""}">{ic(k)}{badge}<small>{n}</small></span>'
    return f'<nav class="tb">{out}</nav>'


def status(dark=False):
    return f'<div class="sbar{" dk" if dark else ""}"><b>9:41</b><span>●●● ◔ ▮</span></div>'


def phone(label, body, on, cls=""):
    return f'<figure><div class="ph {cls}">{status(cls == "dark")}<div class="scr">{body}</div>{tabbar(on)}<i class="home-ind"></i></div><figcaption>{label}</figcaption></figure>'


def kpi(n, v, u, d, tone, c, s):
    return f'<div class="k"><div class="kt"><span>{n}</span><em class="{tone}">{d}</em></div><b>{v}<small>{u}</small></b>{spark(s, c, 140, 26)}</div>'


# 1. Home
bars = "".join(f'<i style="height:{h:.0f}%;background:linear-gradient(180deg,{T} 0 30%,{E} 30%)"></i>' for h in [40 + 20 * __import__("math").sin(d / 2.3) + d * 2.2 for d in range(14)])
home = f'''
<div class="hd"><svg width="30" height="30"><use href="#mk"/></svg><div><small>Nile Homes ⌄</small><b>Good morning</b></div><span class="avt">M</span></div>
<div class="segm"><span class="on">30 days</span><span>7 days</span><span>Today</span></div>
<div class="today-c"><div class="ring"><svg viewBox="0 0 36 36" width="44" height="44"><circle cx="18" cy="18" r="15" fill="none" stroke="rgba(255,255,255,.15)" stroke-width="4"/><circle cx="18" cy="18" r="15" fill="none" stroke="#12B76A" stroke-width="4" stroke-linecap="round" stroke-dasharray="31.4 94.2" transform="rotate(-90 18 18)"/></svg><b>1/3</b></div>
  <div><b>2 things need you</b><small>Lookalike waste · Brand search pacing</small></div><span class="go">→</span></div>
<div class="ks">{kpi("Spend", "2.41M", "EGP", "+12%", "flat", E, wave(8, 5, 1, .3))}{kpi("Leads", "2,914", "", "+18%", "up", E, wave(8, 5, 1, .35, 1))}
{kpi("Cost / lead", "827", "EGP", "−5%", "up", T, wave(8, 6, .7, -.25, 2))}{kpi("ROAS", "4.1×", "", "+0.6", "up", E, wave(8, 5, .8, .3, 3))}</div>
<div class="cd"><div class="ct"><b>Spend · last 14 days</b><small>EGP</small></div><div class="mbars">{bars}</div>
<div class="lg"><span><i style="background:{E}"></i>Meta</span><span><i style="background:{T}"></i>Google</span><span><i style="background:{A}"></i>Others</span></div></div>
<div class="cd"><div class="ct"><b>By platform</b><small>leads</small></div>
{"".join(f'<div class="pr"><i style="background:{c}"></i><span>{n}</span><div class="pb"><b style="width:{w}%;background:{c}"></b></div><em>{v}</em></div>' for n, c, w, v in [("Meta", E, 100, "1,612"), ("Google Ads", T, 52, "842"), ("TikTok", A, 19, "301"), ("LinkedIn", S, 6, "96")])}</div>
'''

# 2. Today
def todo(tag, tone, title, body, btn):
    return f'''<div class="td"><span class="tg" style="background:{tone[0]};color:{tone[1]}"><i style="background:{tone[2]}"></i>{tag}</span><b>{title}</b><p>{body}</p>
    <div class="tdb"><span class="bt">{btn}</span><span class="bl">Not now</span></div></div>'''


today = f'''
<div class="hd2"><b>Today</b><small>Monday, 25 May</small></div>
<div class="prog"><div><b>1 of 3 done</b><small>about 10 minutes left</small></div><div class="pbar"><i style="width:33%"></i></div></div>
{todo("Waste", ("#FDECE8", "#B4432F", CO), "“Lookalike 3%” costs twice your average per lead", "It took 22% of Meta spend for 9% of leads.", "Review change")}
{todo("Pacing", ("#E4F1FC", "#1F6FB0", S), "Brand search will run out on 26 May", "At today’s pace the budget ends 5 days early.", "Adjust budget")}
<div class="done"><span>✓</span><div><b>Swapped the tired “Sea view” video</b><small>done by Marketing team · 8:12</small></div></div>
<div class="hand">nice work, the rest can wait ✿</div>
'''

# 3. Campaign
camp = f'''
<div class="bk">‹ Campaigns</div>
<div class="ch2"><span class="pb2"><i></i>Meta</span><span class="pill" style="background:#E3F7EC;color:#0E8A50">Active</span><span class="pill" style="background:#C6F36B;color:#0B2A1F">↑ Scale</span></div>
<h2>Sea View Residences · Leads</h2><p class="sm">14,000 EGP a day · Nile Homes Coast</p>
<div class="plain"><span class="kick">in plain words</span><b>Your best lead source this month.</b><p>684 leads at 602 EGP, 27% below your average. 7 units sold so far.</p></div>
<div class="ks">{kpi("Leads", "684", "", "+27%", "up", E, wave(8, 5, 1, .4))}{kpi("Cost / lead", "602", "EGP", "−7%", "up", T, wave(8, 6, .7, -.3, 1))}</div>
<div class="cd"><div class="ct"><b>Ads</b><small>sorted by leads</small></div>
{"".join(f'<div class="adr"><span class="th" style="background:{bg}"></span><div><b>{n}</b><small>{l} leads · {c} EGP</small></div><span class="pill" style="background:{t[0]};color:{t[1]}">{w}</span></div>' for n, l, c, w, t, bg in [
    ("Sunset tour", 318, 443, "Best", ("#E3F7EC", "#0E8A50"), "linear-gradient(180deg,#FFB86B,#F7826A 50%,#1E4E6C 51%)"),
    ("Sea view · 15s", 176, 727, "Tired", ("#FDF2DC", "#9A6A0C"), "linear-gradient(180deg,#BFE7F5,#8FD1EA 50%,#1E8FB5 51%)"),
    ("Floor plans", 122, 705, "Steady", ("#EEF1EE", "#55625B"), "#F4F1E8")])}</div>
'''

# 4. Ask AI
ask = f'''
<div class="hd2"><b>Ask</b><small>about Nile Homes · last 30 days</small></div>
<div class="msg me">Why did cost per lead go up last week?</div>
<div class="msg ai"><span class="who">✦ Signalytics</span>Two Meta ad sets got tired on Tuesday. People had seen them more than 4 times, and clicks fell by a third.
<div class="mini-ch">{spark([6, 6, 6.2, 6.1, 7.5, 8.4, 8.8, 8.9], CO, 260, 50, False)}{spark([6, 5.9, 6, 6.1, 6, 5.8, 5.9, 5.8], A, 260, 50, False).replace('<svg', '<svg style="margin-top:-50px"')}</div>
<div class="lg"><span><i style="background:{CO}"></i>Tired ad sets</span><span><i style="background:{A}"></i>Others</span></div>
<b class="sug">Want me to swap in “Sunset tour” for both?</b></div>
<div class="chips"><span>Yes, show the change</span><span>Which ads?</span><span>Compare to April</span></div>
<div class="inpt">Ask anything about your marketing…<span>↑</span></div>
'''

css = '''
*{box-sizing:border-box;margin:0;padding:0}body{font-family:Inter,system-ui,sans-serif;-webkit-font-smoothing:antialiased;color:#10201A;background:radial-gradient(90% 70% at 10% 0%,#EAF7EE,#F5F2EA 60%);padding:56px 60px 50px}
.intro{display:flex;justify-content:space-between;align-items:flex-end;margin-bottom:34px}.intro h1{font-family:"Inter Display",Inter;font-size:34px;font-weight:600;letter-spacing:-.02em}.intro h1 em{font-family:"Instrument Serif",serif;font-weight:400;color:#0E8A50}
.intro p{font-size:15px;color:#66736C;margin-top:6px}.intro .hn{font-family:Caveat,cursive;font-size:24px;color:#0E8A50;transform:rotate(-2deg)}
.row{display:flex;gap:34px;justify-content:center}
figure{display:flex;flex-direction:column;align-items:center;gap:14px}figcaption{font-size:14px;font-weight:600;color:#33413A}
.ph{position:relative;width:375px;height:800px;border-radius:52px;background:#F5F6F2;border:10px solid #0B1A14;box-shadow:0 40px 80px -40px rgba(11,42,31,.55);overflow:hidden;display:flex;flex-direction:column}
.ph:before{content:"";position:absolute;left:50%;top:9px;transform:translateX(-50%);width:110px;height:32px;border-radius:20px;background:#0B1A14;z-index:3}
.sbar{height:48px;display:flex;justify-content:space-between;align-items:center;padding:6px 28px 0;font-size:14px;flex:none}.sbar span{font-size:10px;letter-spacing:2px}
.scr{flex:1;overflow:hidden;padding:6px 16px 0;display:flex;flex-direction:column;gap:12px}
.tb{flex:none;display:flex;justify-content:space-around;background:rgba(255,255,255,.92);border-top:1px solid #E4E8E2;padding:9px 6px 30px}
.tb span{position:relative;display:flex;flex-direction:column;align-items:center;gap:3px;color:#8A958F;width:62px}.tb small{font-size:10.5px}.tb span.on{color:#0B2A1F}.tb span.on svg{color:#0E8A50}
.tb em{position:absolute;top:-4px;right:12px;font-style:normal;font-size:10px;font-weight:700;color:#fff;background:#F0705A;border-radius:99px;padding:0 5px}
.home-ind{position:absolute;bottom:8px;left:50%;transform:translateX(-50%);width:120px;height:5px;border-radius:9px;background:#0B1A14}
.hd{display:flex;align-items:center;gap:10px}.hd small{display:block;font-size:11.5px;color:#66736C}.hd b{font-family:"Instrument Serif",serif;font-weight:400;font-size:24px;line-height:1}
.avt{margin-left:auto;width:34px;height:34px;border-radius:50%;background:linear-gradient(135deg,#C6F36B,#12B76A);display:grid;place-items:center;font-weight:700;font-size:13px}
.segm{display:flex;background:#E9EDE7;border-radius:12px;padding:3px}.segm span{flex:1;text-align:center;font-size:12.5px;padding:6px;border-radius:9px;color:#66736C}.segm .on{background:#fff;color:#10201A;font-weight:600}
.today-c{display:flex;align-items:center;gap:12px;background:#0B2A1F;color:#fff;border-radius:18px;padding:12px 14px}.today-c b{display:block;font-size:14px}.today-c small{font-size:11.5px;color:#A3BDB0}
.ring{position:relative;width:44px;height:44px;flex:none}.ring>b{position:absolute;inset:0;display:grid;place-items:center;font-size:11px!important}
.go{margin-left:auto;width:30px;height:30px;border-radius:50%;background:#C6F36B;color:#0B2A1F;display:grid;place-items:center;font-weight:700;flex:none}
.ks{display:grid;grid-template-columns:1fr 1fr;gap:10px}.k{background:#fff;border:1px solid #E4E8E2;border-radius:16px;padding:10px 12px 6px}
.kt{display:flex;justify-content:space-between;font-size:11.5px;color:#66736C}.kt em{font-style:normal;font-size:10.5px;font-weight:700;border-radius:99px;padding:1px 6px}
.up{background:#E3F7EC;color:#0E8A50}.flat{background:#EEF1EE;color:#55625B}.k>b{display:block;font-size:21px;letter-spacing:-.02em;margin:3px 0 2px}.k small{font-size:10.5px;color:#66736C;margin-left:3px;font-weight:500}
.cd{background:#fff;border:1px solid #E4E8E2;border-radius:18px;padding:12px 14px}.ct{display:flex;justify-content:space-between;align-items:baseline}.ct b{font-size:13.5px}.ct small{font-size:11px;color:#9AA49E}
.mbars{display:flex;align-items:flex-end;gap:5px;height:90px;margin-top:10px}.mbars i{flex:1;border-radius:4px 4px 0 0}
.lg{display:flex;gap:12px;font-size:11px;color:#66736C;margin-top:8px}.lg span{display:flex;align-items:center;gap:5px}.lg i{width:8px;height:8px;border-radius:3px}
.pr{display:grid;grid-template-columns:8px 72px 1fr 40px;gap:8px;align-items:center;font-size:12.5px;margin-top:9px}.pr>i{width:8px;height:8px;border-radius:3px}.pb{height:8px;background:#EEF1EC;border-radius:99px;overflow:hidden}.pb b{display:block;height:100%;border-radius:99px}.pr em{font-style:normal;font-weight:600;text-align:right}
.hd2 b{display:block;font-family:"Instrument Serif",serif;font-weight:400;font-size:32px;line-height:1}.hd2 small{font-size:12.5px;color:#66736C}
.prog{background:#fff;border:1px solid #E4E8E2;border-radius:16px;padding:12px 14px;display:grid;gap:8px}.prog b{font-size:14px;display:block}.prog small{font-size:11.5px;color:#66736C}
.pbar{height:8px;background:#EEF1EC;border-radius:99px;overflow:hidden}.pbar i{display:block;height:100%;background:linear-gradient(90deg,#12B76A,#2ED3B7);border-radius:99px}
.td{background:#fff;border:1px solid #E4E8E2;border-radius:18px;padding:14px}.tg{display:inline-flex;align-items:center;gap:6px;font-size:11px;font-weight:700;border-radius:99px;padding:3px 9px}.tg i{width:7px;height:7px;border-radius:50%}
.td>b{display:block;font-size:15px;line-height:1.3;margin-top:10px}.td p{font-size:12.5px;color:#66736C;margin-top:4px}
.tdb{display:flex;align-items:center;gap:10px;margin-top:12px}.bt{flex:1;text-align:center;font-size:13px;font-weight:600;color:#fff;background:#12B76A;border-radius:12px;padding:10px}.bl{font-size:13px;color:#66736C;padding:0 6px}
.done{display:flex;gap:10px;align-items:center;background:#EAF6EE;border-radius:16px;padding:12px 14px}.done>span{width:26px;height:26px;border-radius:50%;background:#12B76A;color:#fff;display:grid;place-items:center;font-weight:800;flex:none}
.done b{display:block;font-size:13px;text-decoration:line-through;color:#55625B}.done small{font-size:11px;color:#66736C}
.hand{font-family:Caveat,cursive;font-size:21px;color:#0E8A50;text-align:center;transform:rotate(-2deg);margin-top:4px}
.bk{font-size:14px;color:#0E8A50;font-weight:600}.ch2{display:flex;gap:6px;align-items:center}.pb2{display:flex;align-items:center;gap:5px;font-size:11.5px;font-weight:600;border:1px solid #E4E8E2;background:#fff;border-radius:99px;padding:3px 9px}.pb2 i{width:8px;height:8px;border-radius:50%;background:#12B76A}
.pill{font-size:11px;font-weight:700;border-radius:99px;padding:3px 9px;white-space:nowrap}
.scr h2{font-family:"Inter Display",Inter;font-size:22px;font-weight:600;letter-spacing:-.02em;line-height:1.15;margin-top:-4px}.sm{font-size:12px;color:#66736C;margin-top:-8px}
.plain{background:linear-gradient(120deg,#FBF8EF,#F2F7EC);border:1px solid #E7E4D6;border-radius:18px;padding:12px 14px}.kick{font-family:Caveat,cursive;font-size:18px;color:#0E8A50}.plain b{display:block;font-family:"Instrument Serif",serif;font-weight:400;font-size:21px;line-height:1.1}.plain p{font-size:12.5px;color:#33413A;margin-top:4px}
.adr{display:flex;align-items:center;gap:10px;margin-top:10px}.adr .th{width:44px;height:44px;border-radius:10px;flex:none;border:1px solid #E4E8E2}.adr b{display:block;font-size:13px}.adr small{font-size:11.5px;color:#66736C}.adr .pill{margin-left:auto}
.msg{max-width:88%;font-size:13.5px;line-height:1.45;border-radius:18px;padding:11px 13px}.msg.me{align-self:flex-end;background:#0B2A1F;color:#fff;border-bottom-right-radius:6px}
.msg.ai{background:#fff;border:1px solid #E4E8E2;border-bottom-left-radius:6px;max-width:100%}.who{display:block;font-size:11px;font-weight:700;color:#0E8A50;margin-bottom:4px}
.mini-ch{margin-top:10px;background:#F5F6F2;border-radius:10px;padding:6px 8px;height:62px}.sug{display:block;margin-top:10px;font-size:13.5px}
.chips{display:flex;flex-wrap:wrap;gap:6px}.chips span{font-size:12.5px;border:1px solid #BFE5CE;background:#F3FAF5;color:#0E8A50;border-radius:99px;padding:7px 11px;font-weight:500}
.inpt{margin-top:auto;margin-bottom:10px;display:flex;align-items:center;justify-content:space-between;background:#fff;border:1.5px solid #CDEBD9;border-radius:16px;padding:12px 8px 12px 14px;font-size:13px;color:#9AA49E}.inpt span{width:32px;height:32px;border-radius:50%;background:#12B76A;color:#fff;display:grid;place-items:center;font-weight:700}
.foot{text-align:right;font-size:12px;color:#9AA49E;margin-top:26px}
'''

html = f'''<!DOCTYPE html><html><head><meta charset="utf-8"><title>Signalytics — phone views (design concept)</title><link rel="stylesheet" href="../fonts/fonts.css"><style>{css}</style></head><body>{MK}
<div class="intro"><div><h1>Signalytics <em>on your phone</em></h1><p>The same numbers, made for a quick look between meetings. Four main screens.</p></div><span class="hn">check it with your morning coffee ☕</span></div>
<div class="row">{phone("Home", home, "home")}{phone("Today", today, "today")}{phone("Campaign", camp, "camp")}{phone("Ask AI", ask, "ask")}</div>
<div class="foot">Design concept · example data</div></body></html>'''
open(os.path.join(PAGES, "phone-app.html"), "w").write(html)
print("ok")
