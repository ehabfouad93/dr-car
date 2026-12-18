"""Websites and their subpages: list, setup, analytics, heatmaps, sessions, session player, SEO, GEO."""
from kit import *

N = 30
SITE = ("Nile Homes", "nilehomes.com")


def site_head(active, actions=""):
    tabs = [("Setup", ""), ("Analytics", ""), ("Heatmaps", ""), ("Sessions", "1,284"), ("SEO", ""), ("GEO · AI search", "")]
    t = "".join(f'<span class="{"on" if n == active else ""}">{n}{f"<em>{c}</em>" if c else ""}</span>' for n, c in tabs)
    return (f'''<div class="crumb"><span>Websites</span> / <b>{SITE[0]}</b></div>
<div class="top"><div><div class="tline"><span class="fav">N</span><h1>{SITE[0]}</h1><span class="dom">{SITE[1]}</span>{pill('<i class="live"></i>Tracking live', GOOD)}</div></div><div class="acts">{actions}</div></div>
<nav class="tabs4">{t}</nav>''')


SITE_CSS = '''
.fav{width:34px;height:34px;border-radius:10px;background:#0B2A1F;color:#C6F36B;display:grid;place-items:center;font-family:"Instrument Serif",serif;font-size:21px}
.dom{font-size:14px;color:var(--muted)}
.live{width:7px;height:7px;border-radius:50%;background:#12B76A;box-shadow:0 0 0 3px rgba(18,183,106,.2)}
.code{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:12px;line-height:1.6;background:#0B2A1F;color:#CFE8DA;border-radius:12px;padding:14px 16px;margin-top:10px;white-space:pre}
.code b{color:#C6F36B;font-weight:500}.code i{color:#6CE9A6;font-style:normal}
.wf{position:relative;background:#fff;border:1px solid var(--line);border-radius:14px;overflow:hidden}
.wf .bar0{height:30px;background:#F1F3EF;display:flex;align-items:center;gap:6px;padding:0 12px}.wf .bar0 i{width:9px;height:9px;border-radius:50%;background:#D6DCD7}
.wf .bar0 span{margin-left:10px;font-size:11px;color:#9AA49E;background:#fff;border-radius:6px;padding:2px 10px;flex:1;max-width:340px}
.wf .nav0{display:flex;justify-content:space-between;align-items:center;padding:14px 22px}.wf .nav0 b{font-family:"Instrument Serif",serif;font-size:20px;font-weight:400}
.wf .nav0 span{display:flex;gap:14px;font-size:11px;color:#66736C}.wf .nav0 em{font-style:normal;font-size:11px;background:#0B2A1F;color:#fff;border-radius:8px;padding:5px 10px}
.wf .hero0{margin:0 22px;height:230px;border-radius:12px;background:linear-gradient(180deg,#BFE7F5,#8FD1EA 55%,#1E8FB5 56%,#0E6A8C);position:relative}
.wf .hero0 h4{position:absolute;left:24px;bottom:58px;font-family:"Instrument Serif",serif;font-weight:400;font-size:30px;color:#fff;line-height:1}
.wf .hero0 .cta{position:absolute;left:24px;bottom:18px;font-size:12px;font-weight:600;background:#C6F36B;color:#0B2A1F;border-radius:9px;padding:7px 14px}
.wf .row0{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin:16px 22px}.wf .row0 div{height:120px;border-radius:10px;background:#F4F1E8}
.wf .form0{margin:6px 22px 22px;border:1px solid var(--line);border-radius:12px;padding:16px;display:grid;grid-template-columns:1fr 1fr 1fr auto;gap:10px}
.wf .form0 i{height:34px;border-radius:8px;background:#F1F3EF}.wf .form0 b{font-size:12px;background:#12B76A;color:#fff;border-radius:8px;padding:9px 16px}
.wf .txt0{margin:16px 22px;display:grid;gap:8px}.wf .txt0 i{height:9px;border-radius:9px;background:#EEF1EC}
.heat{position:absolute;border-radius:50%;filter:blur(6px);z-index:2;opacity:.9}
.sitec{background:#fff;border:1px solid var(--line);border-radius:18px;padding:16px;display:flex;flex-direction:column;gap:12px}
.sitec .h{display:flex;align-items:center;gap:10px}.sitec .h b{display:block;font-size:15px}.sitec .h small{font-size:12px;color:var(--muted)}
.sitec .m{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}.sitec .m div{background:#F5F6F2;border-radius:10px;padding:8px 10px}.sitec .m span{display:block;font-size:11px;color:var(--muted)}.sitec .m b{font-size:15px}
.sitec .lnk{display:flex;gap:6px;flex-wrap:wrap}.sitec .lnk span{font-size:11.5px;border:1px solid var(--line);border-radius:99px;padding:3px 9px;color:#33413A}
.addc{border:1.5px dashed #BFE5CE;border-radius:18px;display:grid;place-items:center;text-align:center;color:#0E8A50;font-weight:600;font-size:14px;min-height:280px}
.addc small{display:block;font-weight:400;color:var(--muted);font-size:12.5px;margin-top:4px}
.ck{display:flex;align-items:center;gap:10px;font-size:13px;padding:9px 0;border-bottom:1px solid #F0F2EE}.ck:last-child{border:0}.ck .y{width:20px;height:20px;border-radius:50%;display:grid;place-items:center;font-size:11px;font-weight:800;flex:none}
.tog{margin-left:auto;width:34px;height:20px;border-radius:99px;background:#12B76A;position:relative;flex:none}.tog:after{content:"";position:absolute;right:3px;top:3px;width:14px;height:14px;border-radius:50%;background:#fff}.tog.off{background:#D6DCD7}.tog.off:after{right:auto;left:3px}
.player{position:relative}.scrub{position:relative;height:8px;border-radius:99px;background:#E4E8E2;margin:18px 0 8px}.scrub i{position:absolute;left:0;top:0;bottom:0;width:58%;border-radius:99px;background:#12B76A}
.scrub b{position:absolute;top:-5px;width:18px;height:18px;border-radius:50%;background:#fff;border:3px solid #12B76A;left:calc(58% - 9px)}
.scrub em{position:absolute;top:-16px;transform:translateX(-50%);font-style:normal;font-size:11px}
.ctrl{display:flex;align-items:center;gap:10px;font-size:12.5px;color:var(--muted)}.ctrl .pl{width:36px;height:36px;border-radius:50%;background:#0B2A1F;color:#C6F36B;display:grid;place-items:center}
.jr{display:grid;grid-template-columns:52px 14px 1fr;gap:10px;font-size:13px;position:relative}.jr .t{color:#9AA49E;font-size:12px;text-align:right;padding-top:1px}
.jr .d{width:12px;height:12px;border-radius:50%;margin-top:3px;box-shadow:0 0 0 3px #fff}.jr .c{padding-bottom:14px}.jr .c small{display:block;color:var(--muted);font-size:12px}
.jl{position:relative}.jl:before{content:"";position:absolute;left:68px;top:6px;bottom:10px;width:2px;background:#EEF1EC}
.score{display:flex;align-items:center;gap:14px}
.qa td .y{display:inline-grid;place-items:center;width:22px;height:22px;border-radius:50%;font-size:11px;font-weight:800}
.fix{background:#F5F6F2;border-radius:12px;padding:12px 14px;margin-top:10px;font-size:12.5px}.fix code{display:block;font-family:ui-monospace,Menlo,monospace;font-size:11.5px;background:#fff;border:1px solid var(--line);border-radius:8px;padding:8px 10px;margin-top:6px;color:#0B2A1F}
'''


def wireframe(url="nilehomes.com/sea-view", tall=False, heat=None, cursor=None):
    hb = ""
    for x, y, r, c, o in (heat or []):
        hb += f'<i class="heat" style="left:{x - r}px;top:{y - r}px;width:{2 * r}px;height:{2 * r}px;background:radial-gradient(circle,{c} 0%,{c}00 70%);opacity:{o}"></i>'
    extra = '<div class="txt0"><i style="width:92%"></i><i style="width:84%"></i><i style="width:88%"></i><i style="width:60%"></i></div><div class="row0"><div></div><div></div><div></div></div>' if tall else ""
    return f'''<div class="wf"><div class="bar0"><i></i><i></i><i></i><span>{url}</span></div>
      <div class="nav0"><b>Nile Homes</b><span><u>Projects</u><u>Sea View</u><u>Payment plans</u><u>About</u></span><em>Book a visit</em></div>
      <div class="hero0"><h4>Wake up to the sea.</h4><span class="cta">See units & prices</span></div>
      <div class="row0"><div></div><div></div><div></div></div>{extra}
      <div class="form0"><i></i><i></i><i></i><b>Send</b></div>{hb}{cursor or ""}</div>'''


# ---------------- Websites list ----------------
sites = [("N", "Nile Homes", "nilehomes.com", "48.2K", "2.6%", 81, 64, [4, 5, 5, 6, 6, 7, 7, 8], E),
         ("C", "Nile Homes Coast", "coast.nilehomes.com", "31.7K", "3.4%", 74, 58, [3, 4, 5, 5, 6, 7, 8, 8], T),
         ("P", "Nile Business Parks", "nileparks.com", "6.1K", "1.1%", 63, 31, [5, 5, 4, 5, 4, 4, 5, 4], S)]
cards = ""
for ini, n, dom, ses, cr, seo, geo, tr, c in sites:
    cards += f'''<div class="sitec"><div class="h"><span class="fav">{ini}</span><div><b>{n}</b><small>{dom}</small></div><span style="margin-left:auto">{pill('<i class="live"></i>Live', GOOD)}</span></div>
      {spark(tr, c, 300, 46)}
      <div class="m"><div><span>Sessions · 30d</span><b>{ses}</b></div><div><span>Conv. rate</span><b>{cr}</b></div><div><span>Recordings</span><b>{int(float(ses[:-1]) * 26.6):,}</b></div></div>
      <div class="m"><div><span>SEO health</span><b style="color:{"#0E8A50" if seo > 70 else "#9A6A0C"}">{seo}</b><small style="color:#9AA49E"> /100</small></div><div><span>AI search</span><b style="color:{"#0E8A50" if geo > 50 else "#B4432F"}">{geo}%</b><small style="color:#9AA49E"> named</small></div><div><span>Goals</span><b>3</b></div></div>
      <div class="lnk"><span>Analytics</span><span>Heatmaps</span><span>Sessions</span><span>SEO</span><span>GEO</span></div></div>'''
cards += '<div class="addc"><div>+ Add a website<small>Paste one line of code, and we start counting.</small></div></div>'
sites_main = (header("Websites", "Analytics, heatmaps, session recordings, SEO and AI-search (GEO) audits for each company’s site", b1("+ Add website"))
              + story("Across your 3 sites", "Visitors from <em>Meta ads</em> convert twice as often as everyone else.",
                      [(E, "86K sessions this month, 2.7% became leads."), (SA, "Nile Business Parks is slow on mobile (4.8s to load) and converts at 1.1%."), (CO, "ChatGPT and Gemini don’t name Nile Business Parks when asked about office space.")])
              + f'<div class="g g4" style="margin-top:16px">{cards}</div>')
page("websites", "Websites", sites_main, SITE_CSS, "Websites")

# ---------------- Setup ----------------
code = '''<span>&lt;!-- Signalytics --&gt;</span>
&lt;script async src="<b>https://insights.gildana.net/t.js</b>"
        data-site="<i>nh_7f3k2q</i>"&gt;&lt;/script&gt;'''
setup_main = (site_head("Setup", b2("Copy install link for your developer"))
    + grid("g21",
        card("1 · Install the tracking code", f'<div class="code">{code}</div><div class="ck" style="margin-top:10px"><span class="y" style="background:#E3F7EC;color:#0E8A50">✓</span><b>Installed and working</b><span style="margin-left:auto;color:#66736C;font-size:12.5px">last visit seen 2 min ago · 14 pages tracked</span></div>',
             b2("Copy code"), "Paste it before &lt;/head&gt; on every page, or add it once in Google Tag Manager. Nothing else to set up."),
        card("Settings", "".join(f'<div class="ck"><span>{n}</span><small style="color:#9AA49E;margin-left:6px">{s}</small><span class="tog{"" if on else " off"}"></span></div>' for n, s, on in [
            ("Record sessions", "1 in 2 visits", True), ("Hide what people type", "always on for forms", True), ("Heatmaps", "", True), ("Ask for cookie consent first", "EU visitors", True), ("Ignore our office", "2 IP addresses", False)])))
    + grid("g2",
        card("2 · Goals (conversions)", table([("Goal", ""), ("How it’s counted", ""), ("Last 30 days", "num")], [
            [name_cell("Lead form sent", "", E), "Form on any page with “Send”", "<b>1,180</b>"], [name_cell("WhatsApp click", "", T), "Click on wa.me links", "<b>842</b>"],
            [name_cell("Call click", "", S), "Click on tel: links", "<b>214</b>"]]) + '<div class="btns"><span class="bt gh">+ Add goal</span></div>'),
        card("Demo data", '<p class="cs">Fill this site with sample visits to show the team how it works. You can remove it any time.</p><div class="btns"><span class="bt gh">Add demo data</span></div>'
             + '<div style="height:18px"></div><h3 style="color:#B4432F">Remove website</h3><p class="cs">Stops tracking and deletes its visits, heatmaps and recordings. This can’t be undone.</p><div class="btns"><span class="bt" style="background:#fff;color:#B4432F;border:1px solid #F3C6BC">Remove nilehomes.com</span></div>')))
page("website-setup", "Websites", setup_main, SITE_CSS, "Website setup")

# ---------------- Analytics ----------------
AK = [("Users", "41.3K", "", "+14%", "up", E), ("Sessions", "48.2K", "", "+12%", "up", T), ("Engaged", "61%", "", "+3", "up", A), ("Bounce", "39%", "", "−3", "up", S),
      ("Pages / session", "2.8", "", "+0.2", "up", T), ("Avg. time", "1m 52s", "", "+9s", "up", A), ("Conversions", "1,254", "", "+21%", "up", E), ("Conv. rate", "2.6%", "", "+0.2", "up", E)]
ak = kpis([(n, v, u, d, t, c, wave(8, 5, 1, .3, i)) for i, (n, v, u, d, t, c) in enumerate(AK)], cols=4)
users = wave(N, 1300, 220, 8, 0, 3.2)
sess = [u * 1.17 for u in users]
conv = [u * .026 * 12 for u in wave(N, 1300, 260, 10, 1, 3.0)]
ch = [("Meta ads", 17.9, E, "17.9K · 3.9% conv."), ("Google search · paid", 9.8, T, "9.8K · 3.1%"), ("Google search · free", 8.4, A, "8.4K · 1.6%"),
      ("Direct", 6.1, S, "6.1K · 1.9%"), ("TikTok ads", 3.9, L, "3.9K · 0.7%"), ("Referral", 2.1, SA, "2.1K · 1.2%")]
tp = [[f'<b class="n">{p}</b>', v, f"{t}", f'{bar(sc, E if sc > 50 else SA, 70)} <small style="display:inline">{sc}%</small>', f"{x}%"] for p, v, t, sc, x in [
    ("/sea-view", "21,480", "1m 58s", 64, 31), ("/", "14,210", "0m 41s", 38, 46), ("/sea-view/units", "9,872", "2m 40s", 72, 22),
    ("/payment-plans", "6,904", "1m 22s", 58, 35), ("/book-a-visit", "4,118", "1m 05s", 81, 12)]]
camp = [[name_cell(c, a, PLAT[p]), s, f"{e}%", f"{b}%", f"<b>{cv}</b>"] for c, a, p, s, e, b, cv in [
    ("Sea View Residences · Leads", "landed on /sea-view", "Meta", "9,812", 68, 31, 402), ("Brand search · Arabic + English", "landed on /", "Google Ads", "6,140", 72, 26, 238),
    ("Short video · Launch teaser", "landed on /sea-view", "TikTok", "3,402", 34, 61, 22), ("Ramadan offer · Retargeting", "landed on /payment-plans", "Meta", "2,980", 70, 24, 141)]]
now = "".join(f'<div class="ck"><span class="live"></span><span>{p}</span><b style="margin-left:auto">{n}</b></div>' for p, n in [("/sea-view", 14), ("/sea-view/units", 6), ("/", 5), ("/book-a-visit", 2)])
an_main = (site_head("Analytics", fresh() + b2("Download CSV"))
    + filters(extra='<span class="f">Channel: any ⌄</span><span class="f">+ Add condition</span>', platform=False, company=False, accounts=False, tags=False)
    + '<div style="margin-top:16px"></div>' + ak
    + grid("g21", card("Users, sessions and conversions", lines(N, [(E, users, False), (T, sess, False), (SA, conv, True)], 220), legend([("Users", E), ("Sessions", T), ("Conversions ×12", SA)])),
           card("Sessions by channel", hbars(ch), "", "Joined to your ads, so paid visits show their campaign."))
    + card("Campaigns in this traffic", table([("Campaign · where they landed", ""), ("Sessions", "num"), ("Engaged", "num"), ("Bounce", "num"), ("Conversions", "num")], camp), pill("Ads + website, joined", INFO), "Which ads bring visitors who stay, and which bring visitors who leave.", style="margin-top:14px")
    + grid("g21", card("Top pages", table([("Page", ""), ("Views", "num"), ("Avg. time", "num"), ("Avg. scroll", ""), ("Exit rate", "num")], tp)),
           card("Being viewed now", now + '<div style="margin-top:14px"></div>' + donut([(E, 71), (T, 24), (A, 5)], "71%", "on phones", 130, 24) + legend([("Phone", E), ("Desktop", T), ("Tablet", A)]), pill("27 people", GOOD))))
page("website-analytics", "Websites", an_main, SITE_CSS + ".card{margin-top:0}", "Website analytics")

# ---------------- Heatmaps ----------------
heat = [(100, 250, 52, "#F0705A", .9), (640, 55, 34, "#F0705A", .9), (350, 190, 78, "#F0705A", .85), (420, 150, 40, "#F3B547", .8), (127, 388, 42, "#F3B547", .85),
        (350, 388, 38, "#2ED3B7", .75), (572, 388, 42, "#F3B547", .7), (631, 712, 42, "#F0705A", .95), (127, 620, 30, "#2ED3B7", .6), (572, 620, 30, "#2ED3B7", .55), (480, 55, 24, "#2ED3B7", .7)]
scroll = hbars([("Top of page", 100, E, "100%"), ("Hero and price button", 92, E, "92%"), ("Unit photos", 71, T, "71%"), ("Payment plan", 54, A, "54%"),
                ("Lead form", 38, SA, "38%"), ("Footer", 19, CO, "19%")], 100)
els = [[f'<b class="n">{e}</b><small>{s}</small>', f"<b>{c}</b>", r, d] for e, s, c, r, d in [
    ("See units & prices", "button · hero", "4,812", "12", "0"), ("Book a visit", "button · menu", "1,940", "3", "0"), ("Hero photo", "image", "1,322", pill("86 rage", BAD), pill("1,322 dead", WARN)),
    ("Send", "lead form", "1,180", "0", "0"), ("Payment plans", "menu", "906", "0", "0")]]
hm_main = (site_head("Heatmaps", b2("Capture page snapshot"))
    + '<div class="filters" style="margin-top:16px"><span class="f on"><b>/sea-view</b> ⌄</span><span class="seg"><span class="on">Clicks</span><span>Moves</span><span>Scroll</span></span><span class="seg"><span class="on">Phone</span><span>Desktop</span></span><span class="f">Last 30 days ⌄</span><span class="f">From Meta ads ⌄</span></div>'
    + grid("g32", card("", wireframe("nilehomes.com/sea-view", True, heat) + '<div class="lgd2" style="margin-top:10px"><span><i style="background:#2ED3B7"></i>A few clicks</span><span><i style="background:#F3B547"></i>Many</span><span><i style="background:#F0705A"></i>Most</span><span style="margin-left:auto">based on 21,480 views</span></div>'),
           '<div style="display:grid;gap:14px;align-content:start">'
           + card("Scroll reach", scroll, "", "Visitors reaching each part of the page.")
           + mini("!", BAD, "People keep tapping the hero photo", "1,322 taps on a photo that does nothing, 86 of them angry repeat taps. Make it open the unit gallery.", "Add a link")
           + '<div class="note3" style="justify-self:start;margin-left:8px">“Only 38% reach the form. Let’s move it up.”<span>your Gildana analyst</span></div></div>')
    + card("Most clicked elements", table([("Element", ""), ("Clicks", "num"), ("Rage", "num"), ("Dead", "num")], els), style="margin-top:14px"))
page("website-heatmaps", "Websites", hm_main, SITE_CSS + ".card{margin-top:0}", "Heatmaps")

# ---------------- Sessions ----------------
srows = []
for st, chn, col, land, pg, sec, scr, dev, cty, cust in [
    ("Today 09:12", "Meta · Sea View", E, "/sea-view", 5, "4m 12s", 100, "Phone", "Egypt", pill("Became a lead", GOOD)),
    ("Today 09:05", "Google · Brand search", T, "/", 3, "2m 40s", 84, "Desktop", "Egypt", '<small style="color:#9AA49E">Not identified yet</small>'),
    ("Today 08:58", "TikTok · Launch teaser", A, "/sea-view", 1, "0m 09s", 12, "Phone", "Egypt", '<small style="color:#9AA49E">Not identified yet</small>'),
    ("Today 08:41", "Meta · Ramadan offer", E, "/payment-plans", 4, "3m 05s", 92, "Phone", "Saudi Arabia", "<b>Known customer</b>"),
    ("Today 08:22", "Direct", S, "/sea-view/units", 7, "6m 31s", 100, "Desktop", "Egypt", pill("Became a lead", GOOD)),
    ("Today 08:03", "Google · free search", T, "/blog/north-coast-guide", 2, "1m 18s", 66, "Phone", "UAE", '<small style="color:#9AA49E">Not identified yet</small>')]:
    srows.append(['<span class="pl" style="display:inline-grid;place-items:center;width:28px;height:28px;border-radius:50%;background:#0B2A1F;color:#C6F36B;font-size:11px">▶</span>', st,
                  f'<span class="dot" style="background:{col}"></span>{chn}', f'<b class="n">{land}</b>', pg, sec, f'{bar(scr, E if scr > 60 else SA, 60)} <small style="display:inline">{scr}%</small>', dev, cty, cust])
ses_main = (site_head("Sessions", fresh())
    + '<div class="filters" style="margin-top:16px"><span class="f on"><b>Last 7 days</b> ⌄</span><span class="f">Channel: any ⌄</span><span class="pills"><span class="on">All 1,284</span><span>Became a lead 118</span><span>Rage clicks 41</span><span>Left in 10s 302</span></span><span class="f">+ Add condition</span></div>'
    + grid("g3", mini("▶", GOOD, "Watch the 118 visits that became leads", "See what convinced them, page by page.", "Play first"), mini("!", BAD, "41 visits with angry repeat taps", "Most on the hero photo of /sea-view on phones.", "Watch them"),
           mini("⏱", WARN, "302 left within 10 seconds", "Mostly from the TikTok teaser. The page takes 3.9s to show on phones.", "See why"))
    + card("", table([("", ""), ("Started", ""), ("Channel", ""), ("Landing", ""), ("Pages", "num"), ("Time", "num"), ("Max scroll", ""), ("Device", ""), ("Country", ""), ("Customer", "")], srows), style="margin-top:14px"))
page("website-sessions", "Websites", ses_main, SITE_CSS + ".g .mini2{margin:0}", "Sessions")

# ---------------- Session player ----------------
cur_svg = '''<svg style="position:absolute;inset:0;width:100%;height:100%;pointer-events:none" viewBox="0 0 760 560" preserveAspectRatio="none"><path d="M120 120 C 200 160, 140 260, 170 300 S 300 340, 330 420 S 600 470, 660 520" fill="none" stroke="#0E8A50" stroke-width="2.5" stroke-dasharray="5 6" opacity=".8"/>
<circle cx="170" cy="300" r="11" fill="#12B76A" opacity=".25"/><circle cx="170" cy="300" r="5" fill="#12B76A"/><circle cx="330" cy="420" r="5" fill="#12B76A"/></svg>
<div style="position:absolute;left:640px;top:500px;font-size:22px">➤</div>'''
jr = [("0:00", E, "Landed on /sea-view", "from Meta ad “Sunset tour”"), ("0:14", T, "Tapped “See units & prices”", ""), ("0:20", A, "/sea-view/units", "looked at 2-bed units for 1m 40s"),
      ("2:05", S, "/payment-plans", "scrolled to the 8-year plan"), ("3:31", SA, "Back to /sea-view", "scrolled to the form"), ("4:02", E, "Sent the lead form", "name and phone hidden in the recording"), ("4:12", "#9AA49E", "Left", "")]
jl = "".join(f'<div class="jr"><span class="t">{t}</span><span class="d" style="background:{c}"></span><div class="c"><b>{a}</b><small>{b}</small></div></div>' for t, c, a, b in jr)
pl_main = ('<div class="crumb"><span>Websites</span> / <span>Nile Homes</span> / <span>Sessions</span> / <b>Today 09:12</b></div>'
    + header("Visit from Meta · Sea View", "Today 09:12 · 4m 12s · 5 pages · Phone · Egypt", b2("‹ Previous") + b2("Next ›") + b1("Share clip"), badges=pill("Became a lead", GOOD))
    + grid("g21",
        card("", '<div class="player">' + wireframe("nilehomes.com/sea-view", False, [(170, 300, 30, "#12B76A", .5)], cur_svg)
             + '<div class="scrub"><i></i><b></b>' + "".join(f'<em style="left:{x}%">{e}</em>' for x, e in [(6, "👆"), (8, "📄"), (50, "📄"), (84, "📝"), (96, "✓")]) + '</div>'
             + '<div class="ctrl"><span class="pl">▶</span><b style="color:#10201A">2:26</b> / 4:12<span class="seg" style="margin-left:12px"><span>1×</span><span class="on">2×</span><span>4×</span></span><span style="margin-left:auto">Skip quiet parts</span><span class="tog"></span></div></div>'),
        '<div style="display:grid;gap:14px;align-content:start">'
        + card("Journey", f'<div class="jl" style="margin-top:12px">{jl}</div>')
        + card("Who was this", '<div class="ck"><span class="av" style="background:#C6F36B">L</span><div><b>Lead #2914</b><small style="display:block;color:#66736C">sent the form at 4:02 · now in your CRM as “New”</small></div></div>'
               + '<div class="ck"><span>Campaign</span><b style="margin-left:auto">Sea View Residences · Leads</b></div><div class="ck"><span>Ad</span><b style="margin-left:auto">Sunset tour</b></div><div class="ck"><span>Earlier visits</span><b style="margin-left:auto">2 · from Google</b></div>')
        + "</div>"))
page("website-session-player", "Websites", pl_main, SITE_CSS + ".card{margin-top:0}", "Session player")

# ---------------- SEO ----------------
SK = [("SEO health", "81", "/100", "+6", "up", E), ("Pages crawled", "214", "", "+12", "up", T), ("Errors / warnings", "3 / 27", "", "−5", "up", SA),
      ("Mobile speed", "62", "/100", "+9", "up", S), ("Avg. words", "640", "", "+80", "up", A), ("Clicks from Google", "8.4K", "", "+11%", "up", E)]
sk = kpis([(n, v, u, d, t, c, wave(8, 5, 1, .3, i)) for i, (n, v, u, d, t, c) in enumerate(SK)])
fixes = "".join(f'''<div class="ck" style="align-items:flex-start"><span class="y" style="background:{t[0]};color:{t[1]}">{i}</span><div style="flex:1"><b>{p}</b><small style="display:block;color:#66736C">{issue}</small>{f'<div class="fix">✦ Ready-to-paste fix<code>{fx}</code></div>' if fx else ""}</div><span class="b2" style="padding:5px 10px;font-size:12px">{btn}</span></div>''' for i, t, p, issue, fx, btn in [
    ("!", BAD, "/sea-view/units", "No meta description · title is 78 characters, Google cuts it at 60", '&lt;meta name="description" content="2 and 3-bed sea-view units in Nile Homes Coast. Prices from 3.2M EGP, 8-year payment plans. Book a visit."&gt;', "Copy fix"),
    ("!", BAD, "/payment-plans", "Takes 4.1s to show on phones · 3 images over 900 KB", "", "See images"),
    ("·", WARN, "/blog/north-coast-guide", "No structured data · questions are in the text but not marked as FAQ", "", "Suggest fixes with AI")])
near = [[f'<b class="n">{q}</b><small>{p}</small>', f"<b>{pos}</b>", im, f"{ctr}%", pill(a, GOOD if "Push" in a else WARN)] for q, p, pos, im, ctr, a in [
    ("north coast apartments for sale", "/sea-view", "6.2", "14,800", "2.1", "Push to top 3"), ("شقق الساحل الشمالي", "/sea-view", "8.9", "22,400", "0.9", "Push to top 3"),
    ("sea view chalets installments", "/payment-plans", "11.4", "6,200", "0.4", "Add a section"), ("nile homes coast prices", "/sea-view/units", "4.1", "3,100", "7.8", "Push to top 3")]]
seo_main = (site_head("SEO", '<span class="fresh"><i></i>Last audit: today 06:00</span>' + b1("Run audit now"))
    + '<div style="margin-top:16px"></div>' + sk
    + grid("g21", card("Pages to fix first", fixes, b2("All 214 crawled pages"), "Sorted by how many visitors each fix would help."),
           '<div style="display:grid;gap:14px;align-content:start">' + card("Checks", "".join(f'<div class="ck"><span class="y" style="background:{t[0]};color:{t[1]}">{m}</span>{n}</div>' for n, m, t in [
               ("Sitemap found · 214 pages", "✓", GOOD), ("robots.txt allows Google", "✓", GOOD), ("llms.txt for AI assistants", "✗", BAD), ("Website structured data", "✓", GOOD), ("Pages with structured data · 38%", "·", WARN)]))
           + card("AI review", '<p class="cs" style="font-size:13px;color:#33413A">The Sea View pages are strong. The blog brings 31% of free Google visits but has no links to the units, so readers leave. Add one “See units” box to each article.</p>') + "</div>")
    + grid("g2", card("Close to the top · positions 4 to 20", table([("Search", ""), ("Position", "num"), ("Seen", "num"), ("Clicked", "num"), ("", "")], near), "", "Small changes here move you onto the first screen."),
           card("Ranking but not clicked", hbars([("nile homes", 41, CO, "41K seen · 0.6%"), ("sea view egypt", 18, SA, "18K · 0.8%"), ("north coast 2026", 12, SA, "12K · 1.0%")]) + '<div style="height:14px"></div><h3>Losing clicks</h3>'
                + hbars([("/blog/north-coast-guide", 34, CO, "−34%"), ("/about", 12, SA, "−12%")], 40), "", "People see you in Google but choose someone else. Better titles fix this.")))
page("website-seo", "Websites", seo_main, SITE_CSS + ".card{margin-top:0}", "SEO")

# ---------------- GEO ----------------
AIS = [("ChatGPT", 72, E), ("Gemini", 48, T), ("Perplexity", 66, A), ("Claude", 58, S), ("Copilot", 41, SA)]
sov = hbars([(n, v, c, f"{v}% of answers") for n, v, c in AIS], 100)
wk = lines(8, [(E, [31, 36, 38, 44, 49, 55, 58, 64], False), ("#B6C2BB", [42, 41, 43, 44, 43, 45, 44, 46], True)], 160, ("Apr 6", "Apr 20", "May 4", "May 18", "May 25"))
qrow = []
for q, marks in [("Best compounds in the North Coast for families", "✓✓✓✓·"), ("Sea view apartments with installments in Egypt", "✓·✓✓✗"), ("Is Nile Homes a reliable developer?", "✓✓✓✓✓"),
                 ("Where to buy a chalet under 4M EGP", "✗✗✓·✗"), ("Office space for rent in New Cairo", "✗✗✗✗✗")]:
    cells = []
    for m in marks:
        t = GOOD if m == "✓" else (BAD if m == "✗" else WARN)
        cells.append(f'<span class="y" style="background:{t[0]};color:{t[1]}">{m if m != "·" else "~"}</span>')
    qrow.append([f'<b class="n">{q}</b>'] + cells)
inst = hbars([("Competitor A", 61, "#9AA49E", "61%"), ("Competitor B", 44, "#B6C2BB", "44%"), ("Competitor C", 29, "#CFD6D1", "29%")], 100)
bots = hbars([("GPTBot", 1840, E, "1,840 visits"), ("Google-Extended", 1210, T, "1,210"), ("PerplexityBot", 640, A, "640"), ("ClaudeBot", 420, S, "420"), ("Bytespider", 160, SA, "160")])
geo_main = (site_head("GEO · AI search", '<span class="fresh"><i></i>Asked 5 assistants this morning</span>' + b1("Ask again now"))
    + story("When people ask AI assistants", "You’re named in <em>58% of answers</em>, up from 31% six weeks ago.",
            [(E, "ChatGPT names you most. Copilot least."), (CO, "No assistant names Nile Business Parks for office space."), (SA, "You have no llms.txt yet. It helps assistants read your site correctly.")],
            '<span class="bt">Write llms.txt for me</span><span class="bt gh">See the answers</span>')
    + grid("g2", card("Share of voice", sov, "", "How often each assistant names you when asked our 24 questions."),
           card("Brand named, by week", wk + legend([("Nile Homes", E), ("Average competitor", "#B6C2BB")])))
    + card("Questions we track", '<table class="t2 qa"><tr><th>Question</th>' + "".join(f'<th>{n}</th>' for n, _, _ in AIS) + "</tr>" + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in qrow) + "</table>"
           + '<div class="lgd2" style="margin-top:10px"><span><i style="background:#12B76A"></i>Named you</span><span><i style="background:#F3B547"></i>Mentioned, not recommended</span><span><i style="background:#F0705A"></i>Not named</span></div>', b2("+ Add question"), style="margin-top:14px")
    + grid("g3", card("Who the assistants name instead", inst, "", "Share of answers where they appear."),
           card("AI bots reading your site", bots, "", "Last 30 days, by bot."),
           card("Suggested questions", '<div class="pills" style="margin-top:12px;display:grid;gap:8px">' + "".join(f"<span>+ {q}</span>" for q in ["Payment plans for sea view homes in Egypt", "North Coast vs Ain Sokhna for a summer home", "Developers delivering on time in Egypt"]) + "</div>", "", "From what people search on Google and ask on your site.")))
page("website-geo", "Websites", geo_main, SITE_CSS + ".card{margin-top:0}.story2+.g{margin-top:14px}", "GEO · AI search")
print("ok")
