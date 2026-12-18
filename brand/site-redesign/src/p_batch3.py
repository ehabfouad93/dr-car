"""Creatives, Audiences, Google and Programmatic page concepts."""
from kit import *

N = 30
CSS3 = '''
.th{position:relative;height:150px;overflow:hidden;border-radius:12px 12px 0 0}.th i{position:absolute;display:block}
.sun{width:32px;height:32px;border-radius:50%}.bld{bottom:0;width:16%;background:#16324A;border-radius:3px 3px 0 0}
.wave{left:-10%;right:-10%;bottom:28%;height:10px;border-radius:50%;border-top:3px solid rgba(255,255,255,.55)}
.room{border:2.5px solid #0B2A1F;border-radius:2px;background:#fff}
.big{position:absolute;left:14px;bottom:26px;font-family:"Instrument Serif",serif;font-size:27px;line-height:1;color:#fff}
.fmt{position:absolute;left:10px;top:10px;font-size:11px;font-weight:600;color:#fff;background:rgba(0,0,0,.35);border-radius:6px;padding:2px 7px}
.cr{border:1px solid var(--line);border-radius:14px;background:#fff;overflow:hidden}.cr .ab{padding:12px 14px}
.cr .an{display:flex;justify-content:space-between;align-items:center;gap:8px}.cr .an b{font-size:14px}
.cr .am{display:grid;grid-template-columns:repeat(3,1fr);gap:6px;margin:10px 0 8px}.cr .am span{display:block;font-size:10.5px;color:#9AA49E}.cr .am b{font-size:13.5px}
.fq{display:flex;align-items:center;gap:8px;font-size:11.5px;color:var(--muted)}.fq div{flex:1;height:5px;background:#EEF1EC;border-radius:99px;overflow:hidden}.fq i{display:block;height:100%;border-radius:99px}
.cg{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin-top:14px}
.mx{display:grid;grid-template-columns:150px repeat(3,1fr);gap:8px;margin-top:12px;align-items:stretch}
.mx .hd{font-size:12px;font-weight:600;color:#33413A;background:#F5F6F2;border-radius:10px;padding:10px}
.mx .cell{border:1.5px solid #CDEBD9;background:#F3FAF5;border-radius:10px;padding:10px;font-size:12px;color:#0E8A50;display:flex;align-items:center;gap:6px}.mx .cell.off{border-style:dashed;border-color:#E4E8E2;background:#fff;color:#9AA49E}
.lane{border:1px solid var(--line);border-radius:14px;padding:14px;background:#fff}.lane h4{font-size:12px;text-transform:uppercase;letter-spacing:.1em;color:#8A958F;margin-bottom:10px}
.chips2{display:flex;flex-wrap:wrap;gap:6px}.chips2 span{font-size:12.5px;border-radius:10px;padding:6px 10px;display:inline-flex;gap:6px;align-items:center}
.inc span{background:#E3F7EC;color:#0E8A50}.exc span{background:#FDECE8;color:#B4432F}.nar span{background:#E4F1FC;color:#1F6FB0}
.or{font-size:11px;font-weight:700;color:#9AA49E;align-self:center}
.gauge{position:relative;height:14px;border-radius:99px;background:linear-gradient(90deg,#F3B547 0 22%,#12B76A 22% 70%,#F3B547 70%);margin-top:16px}
.gauge b{position:absolute;top:-6px;left:48%;width:4px;height:26px;border-radius:4px;background:#0B2A1F}
.gl{display:flex;justify-content:space-between;font-size:11px;color:#9AA49E;margin-top:6px}
.qs{display:inline-flex;gap:2px;vertical-align:middle}.qs i{width:6px;height:14px;border-radius:2px;background:#E4E8E2}.qs i.on{background:#12B76A}
.tc2{border:1px solid var(--line);border-radius:14px;padding:12px;display:grid;gap:6px;background:#fff}.tc2 b{font-size:13.5px}.tc2 small{font-size:12px;color:var(--muted)}
.win{box-shadow:0 0 0 2px #12B76A}
.formc{display:grid;gap:14px}.f2{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.opt{border:1.5px solid var(--line);border-radius:12px;padding:12px;font-size:13px;display:grid;gap:3px}.opt small{color:var(--muted);font-size:12px}.opt.on{border-color:#12B76A;background:#F3FAF5}
.sumr{display:flex;justify-content:space-between;font-size:13px;padding:8px 0;border-bottom:1px solid #F0F2EE}.sumr:last-child{border:0}
'''


def thumb(kind, label=""):
    lab = f'<span class="fmt">{label}</span>' if label else ""
    if kind == "sunset":
        return f'<div class="th" style="background:linear-gradient(180deg,#FFB86B 0%,#F7826A 45%,#3B6F8F 46%,#1E4E6C 100%)"><i class="sun" style="background:#FFE7A8;left:58%;top:22%"></i><i class="bld" style="left:10%;height:55%"></i><i class="bld" style="left:28%;height:40%;width:14%"></i>{lab}</div>'
    if kind == "sea":
        return f'<div class="th" style="background:linear-gradient(180deg,#BFE7F5 0%,#8FD1EA 50%,#1E8FB5 51%,#0E6A8C 100%)"><i class="sun" style="background:#fff;left:70%;top:14%;width:26px;height:26px"></i><i class="wave"></i>{lab}</div>'
    if kind == "plan":
        return f'<div class="th" style="background:#F4F1E8"><i class="room" style="left:12%;top:26%;width:38%;height:32%"></i><i class="room" style="left:52%;top:26%;width:34%;height:56%"></i><i class="room" style="left:12%;top:60%;width:38%;height:22%"></i>{lab}</div>'
    if kind == "price":
        return f'<div class="th" style="background:linear-gradient(160deg,#0B2A1F,#0E8A50)"><span class="big">From<br>3.2M EGP</span>{lab}</div>'
    if kind == "pool":
        return f'<div class="th" style="background:linear-gradient(180deg,#F4F1E8 0 45%,#5CC8D9 45% 80%,#E9E2D0 80%)"><i class="sun" style="background:#FFE7A8;left:20%;top:12%"></i><i class="wave" style="bottom:40%"></i>{lab}</div>'
    if kind == "office":
        return f'<div class="th" style="background:linear-gradient(180deg,#DDE8F3,#B9CDE0)"><i class="bld" style="left:18%;height:78%;width:22%;background:#3B5B7A"></i><i class="bld" style="left:46%;height:60%;width:18%;background:#2E4A66"></i><i class="bld" style="left:68%;height:70%;width:16%;background:#4A6B8C"></i>{lab}</div>'
    if kind == "family":
        return f'<div class="th" style="background:linear-gradient(180deg,#FFE3C2,#F7B989)"><i class="sun" style="background:#fff;left:30%;top:40%;width:44px;height:44px"></i><i class="sun" style="background:#fff;left:52%;top:46%;width:36px;height:36px"></i><i class="sun" style="background:#fff;left:66%;top:56%;width:24px;height:24px"></i>{lab}</div>'
    return f'<div class="th" style="background:#0B2A1F"><span class="big" style="font-size:22px">Ramadan offer<br>0% down</span>{lab}</div>'


def crcard(kind, fmt, name, where, badge, spend, res, cost, ctr, fq):
    fqc = CO if fq > 3.5 else (SA if fq > 2.5 else E)
    return f'''<div class="cr">{thumb(kind, fmt)}<div class="ab"><div class="an"><b>{name}</b>{badge}</div><small style="font-size:12px;color:#66736C">{where}</small>
      <div class="am"><div><span>Results</span><b>{res}</b></div><div><span>Cost each</span><b>{cost}</b></div><div><span>CTR</span><b>{ctr}</b></div></div>
      <div class="fq"><span>Seen {fq}× each · {spend}</span><div><i style="width:{min(fq / 5, 1) * 100:.0f}%;background:{fqc}"></i></div></div></div></div>'''


# ---------------- Creatives ----------------
CR = [("sunset", "Video · 0:22", "Sunset tour", "3 ad sets · 2 campaigns", pill("Best", GOOD), "141K", "318 leads", "443", "1.71%", 1.9),
      ("pool", "Video · 0:30", "Pool deck walk", "Sea View · Families", pill("Rising", GOOD), "64K", "131 leads", "489", "1.52%", 1.6),
      ("family", "Image", "Summer with the kids", "Ramadan · Retargeting", pill("Steady", NEUT), "52K", "98 leads", "531", "1.38%", 2.4),
      ("sea", "Video · 0:15", "Sea view · 15s", "Families 30–45", pill("Tired", WARN), "128K", "176 leads", "727", "0.92%", 4.1),
      ("plan", "Carousel · 5", "Floor plans · 2–3 bed", "Investors", pill("Steady", NEUT), "86K", "122 leads", "705", "1.08%", 2.2),
      ("price", "Image", "From 3.2M EGP", "Retargeting", pill("Learning", INFO), "57K", "68 leads", "838", "1.36%", 1.4),
      ("office", "Image", "Offices from 120 m²", "LinkedIn · Decision makers", pill("Costly", BAD), "92K", "41 leads", "2,244", "0.44%", 3.1),
      ("ramadan", "Image", "Ramadan · 0% down", "Retargeting", pill("Tired", WARN), "38K", "44 leads", "864", "0.61%", 4.6)]
copy = [[f'<b class="n">{t}</b><small>{k}</small>', u, f"<b>{c}</b>", f"{r}", pill(v, tone)] for t, k, u, c, r, v, tone in [
    ("Wake up to the sea.", "Headline", "6 ads", "1.62%", "512", "Best headline", GOOD), ("Own a sea view home from 3.2M EGP", "Headline", "4 ads", "1.21%", "661", "Good", NEUT),
    ("8-year payment plans. No interest.", "Primary text", "5 ads", "1.44%", "548", "Best text", GOOD), ("Limited units left!", "Headline", "3 ads", "0.58%", "1,190", "Drop it", BAD),
    ("Book a visit", "Button", "9 ads", "1.31%", "602", "Best button", GOOD), ("Learn more", "Button", "7 ads", "0.81%", "940", "Weaker", WARN)]]
cr_main = (header("Creatives", "38 ads with delivery · 1 May → 30 May 2026", fresh() + b2("Creative library") + b1("+ Test new creatives"))
    + filters(extra='<span class="seg" style="margin-left:6px"><span class="on">All 38</span><span>Tired 2</span><span>Video 14</span><span>Image 18</span><span>Carousel 6</span></span>')
    + story("What’s working", "Short <em>sunset and lifestyle videos</em> bring leads for 40% less than price images.",
            [(E, "“Sunset tour” is your best ad: 318 leads at 443 EGP each."), (SA, "2 ads are tired: people saw them over 4 times and clicks fell."), (CO, "“Limited units left!” headlines get half the clicks of calm ones.")],
            '<span class="bt">Replace the 2 tired ads</span><span class="bt gh">Make 3 versions of Sunset tour</span>', ("“Calm beats urgent. Keep the tone soft.”", "your Gildana analyst"))
    + '<p class="cs" style="margin-top:14px">A creative used in several ad sets or campaigns is one card, with its results added up.</p>'
    + '<div class="cg">' + "".join(crcard(*c) for c in CR) + "</div>"
    + card("Headlines, texts & buttons", table([("Words", ""), ("Used in", ""), ("CTR", "num"), ("Cost per lead", "num"), ("", "")], copy), "", "The same words across different ads, compared fairly.", style="margin-top:14px"))
page("creatives", "Creatives", cr_main, CSS3, "Creatives")

# ---------------- Creative split-test grid ----------------
vis = [("sunset", "Sunset tour"), ("pool", "Pool deck walk"), ("family", "Summer with the kids")]
heads = ["Wake up to the sea.", "Your summer starts here.", "8-year plans. No interest."]
mx = '<div class="mx"><div></div>' + "".join(f'<div class="hd">“{h}”</div>' for h in heads)
for i, (k, n) in enumerate(vis):
    mx += f'<div class="hd" style="padding:0;overflow:hidden">{thumb(k).replace("height:150px", "height:70px").replace("class=\"th\"", "class=\"th\" style2")}<div style="padding:6px 10px">{n}</div></div>'
    for j in range(3):
        off = (i, j) in [(2, 2)]
        mx += f'<div class="cell{" off" if off else ""}">{"✓ Ad " + str(i * 3 + j + 1) if not off else "+ skip"}</div>'
mx += "</div>"
grid_main = (header("Creative split-test grid", "Try every picture with every headline. We create the ads, paused, and tell you the winner.", b2("Cancel") + b1("Create 8 ads, paused"), crumb="<span>Creatives</span> / <b>Split-test grid</b>")
    + grid("g21", card("1 · Pick pictures and headlines", mx, b2("+ Add picture") , "Untick any mix you don’t want."),
           '<div style="display:grid;gap:14px;align-content:start">'
           + card("2 · Where it runs", '<div class="formc" style="margin-top:10px"><div class="field"><label>Ad set</label><div class="inp">Sea View Residences · Families 30–45 ⌄</div></div><div class="field"><label>Button</label><div class="inp">Book a visit ⌄</div></div><div class="field"><label>Text under the picture</label><div class="inp">8-year payment plans. No interest. Visit the show villa this week.</div></div></div>')
           + card("3 · How we judge", '<div class="formc" style="margin-top:10px"><div class="opt on"><b>Lowest cost per lead</b><small>after at least 30 leads per ad</small></div><div class="opt"><b>Highest click rate</b><small>faster, but less sure</small></div><div class="sumr"><span>Ads to create</span><b>8</b></div><div class="sumr"><span>Each gets about</span><b>1,750 EGP a day</b></div><div class="sumr"><span>Winner known in about</span><b>6 days</b></div></div>')
           + "</div>"))
page("creatives-grid", "Creatives", grid_main, CSS3 + ".card{margin-top:0}", "Creative split-test grid")

# ---------------- Creative library ----------------
LIB = [("sunset", "Sunset tour", ["Sea View", "2-bed", "Arabic"], pill("Approved", GOOD), "Running in 3 ad sets"), ("pool", "Pool deck walk", ["Sea View", "English"], pill("Approved", GOOD), "Running in 1 ad set"),
       ("sea", "Sea view · 15s", ["Sea View", "Arabic"], pill("Approved", GOOD), "Tired · seen 4.1×"), ("plan", "Floor plans · 2–3 bed", ["Sea View", "3-bed", "English"], pill("Approved", GOOD), "Running in 1 ad set"),
       ("family", "Summer with the kids", ["Ramadan", "Arabic"], pill("Waiting for client", WARN), "Not running yet"), ("office", "Offices from 120 m²", ["Business Parks", "English"], pill("Approved", GOOD), "Costly · 2,244 EGP a lead"),
       ("price", "From 3.2M EGP", ["Sea View", "Arabic"], pill("Approved", GOOD), "Learning"), ("ramadan", "Ramadan · 0% down", ["Ramadan", "Arabic"], pill("Approved", NEUT), "No delivery in the last 90 days")]
lib = "".join(f'''<div class="cr">{thumb(k)}<div class="ab"><div class="an"><b>{n}</b>{st}</div><div class="chips2" style="margin-top:8px">{"".join(f'<span style="background:#F1F3EF;color:#33413A;padding:3px 8px;font-size:11.5px">{t}</span>' for t in tags)}</div>
   <small style="display:block;font-size:12px;color:#66736C;margin-top:8px">{note}</small><div class="btns" style="margin-top:8px"><span class="bt gh" style="padding:5px 9px;font-size:12px">Use in a test</span>{'<span class="bt" style="padding:5px 9px;font-size:12px">Approve</span>' if "Waiting" in st else ""}</div></div></div>''' for k, n, tags, st, note in LIB)
lib_main = (header("Creative library", "Every picture and video, tagged once, ready to reuse", b2("Import from running ads") + b1("+ Upload"), crumb="<span>Creatives</span> / <b>Library</b>")
    + '<div class="filters"><span class="f on"><b>Any project</b> ⌄</span><span class="f">Unit type (e.g. 2-bed) ⌄</span><span class="f">Language: any ⌄</span><span class="f">Status: any ⌄</span><span class="srch" style="font-size:12.5px;color:#9AA49E;border:1px solid var(--line);border-radius:99px;padding:7px 14px;width:220px;background:#fff">⌕ Search the library</span></div>'
    + '<div class="cg">' + lib + "</div>")
page("creatives-library", "Creatives", lib_main, CSS3, "Creative library")

# ---------------- Audiences ----------------
rec = grid("g3", mini("↑", GOOD, "Scale · “Beach houses” interest", "Cost per lead 512 EGP across 6 ad sets, 38% below average. Seen in 4 campaigns, so the result is solid.", "Add to more ad sets"),
           mini("■", BAD, "Stop · “Luxury goods”", "1,940 EGP a lead over 9 ad sets. It brings clicks, not buyers.", "Remove from 3 ad sets"),
           mini("?", INFO, "Test · Lookalike of buyers 1%", "Never tried. Your buyer list has 412 people, enough for a strong lookalike.", "Build it in the mixer"))
types = '<div class="pills" style="margin-top:12px">' + "".join(f'<span class="{"on" if i == 0 else ""}">{t}</span>' for i, t in enumerate(["Interests & behaviours", "Age, gender & location", "Custom & lookalike audiences", "Placements & devices", "Job titles & industries (LinkedIn)", "Keywords (Google)"])) + "</div>"
au = [[f'<b class="n">{o}</b><small>{t}</small>', s, a, f"{sp}K", f"<b>{l}</b>", f'<span style="display:inline-flex;gap:8px;align-items:center">{cpl}{bar(min(int(cpl.replace(",", "")) / 2000 * 100, 100), CO if int(cpl.replace(",", "")) > 1200 else (SA if int(cpl.replace(",", "")) > 800 else E), 70)}</span>', ct] for o, t, s, a, sp, l, cpl, ct in [
    ("Beach houses", "Interest", pill("Tested", GOOD), 6, 214, 418, "512", "1.41%"), ("Real estate investing", "Interest", pill("Measured", INFO), 9, 302, 401, "753", "1.02%"),
    ("Frequent travellers", "Behaviour", pill("Measured", INFO), 4, 118, 152, "776", "1.18%"), ("Interior design", "Interest", pill("Estimated", WARN), 3, 66, 61, "1,082", "0.88%"),
    ("Luxury goods", "Interest", pill("Measured", INFO), 9, 248, 128, "1,940", "0.71%"), ("Parents (kids 6–12)", "Demographic", pill("Reported", NEUT), 2, 42, 63, "667", "1.24%")]]
au_main = (header("Audiences", "What to scale, stop and test next, read from all your campaigns", b2("Audience mixer") + b2("Ready-made audiences") + b1("+ Split test"))
    + filters(extra='<span class="seg" style="margin-left:6px"><span class="on">What to do next</span><span>Exact results</span></span>')
    + '<h3 style="font-size:15px;margin-top:18px">From your history</h3>' + rec
    + card("Every targeting choice, and what it brought", types + table([("Option", ""), ("Source", ""), ("Ad sets", "num"), ("Spend", "num"), ("Leads", "num"), ("Cost per lead", "num"), ("CTR", "num")], au), "",
           "Tested means a real split test. Measured means it ran alone in its ad set. Estimated means it shared an ad set with others.", style="margin-top:14px"))
page("audiences", "Audiences", au_main, CSS3 + ".g .mini2{margin:0}", "Audiences")

# ---------------- Ready-made audiences ----------------
ready = "".join(f'<div class="opt{" on" if on else ""}"><b>{"✓ " if on else ""}{n}</b><small>{d}</small></div>' for n, d, on in [
    ("Site visitors · last 30 days", "about 38,000 people", True), ("Watched 75% of a video", "about 22,000 people", True), ("Opened the lead form but didn’t send", "about 2,900 people", True),
    ("Page and Instagram engagers · 90 days", "about 64,000 people", False), ("Your buyers (from CRM)", "412 people · used to exclude", True), ("Visited /payment-plans", "about 6,100 people", False)])
mine = [[f'<b class="n">{n}</b><small>{t}</small>', sz, f'<span class="inp" style="padding:4px 8px;font-size:12px">{st} ⌄</span>', u] for n, t, sz, st, u in [
    ("Site visitors · 30 days", "Website", "38.2K", "Warm", "3 ad sets"), ("Video 75% viewers", "Engagement", "21.9K", "Warm", "2 ad sets"),
    ("Buyers · CRM", "Customer list", "412", "Customers", "Excluded in 9"), ("Lookalike 3% · Leads", "Lookalike", "2.1M", "New people", "1 ad set")]]
rd_main = (header("Ready-made audiences", "Build the audiences every campaign needs in one click, then use them anywhere", b2("Read audiences from Meta"), crumb="<span>Audiences</span> / <b>Ready-made</b>")
    + grid("g2", card("Create ready-made audiences", f'<div class="g g2" style="margin-top:12px">{ready}</div><div class="btns"><span class="bt">Create 4 audiences</span><span class="btl">on Nile Homes Coast · Meta</span></div>'),
           '<div style="display:grid;gap:14px">' + card("Audience from a customer list", '<div class="empty" style="margin-top:10px">Drop a CSV of phones or emails here<br><small>They’re scrambled on your computer before upload. Meta never sees the raw list.</small></div>')
           + card("Create lookalikes", '<div class="f2" style="margin-top:10px"><div class="field"><label>From</label><div class="inp">Buyers · CRM (412) ⌄</div></div><div class="field"><label>Country</label><div class="inp">Egypt ⌄</div></div></div><div class="pills" style="margin-top:10px"><span class="on">1%</span><span class="on">3%</span><span>5%</span><span>10%</span></div><div class="btns"><span class="bt">Create 2 lookalikes</span></div>') + "</div>")
    + card("This account’s audiences (14)", table([("Audience", ""), ("Size", "num"), ("Stage · exclude by default from", ""), ("Used in", "")], mine), b2("Save stages"), "Set each audience’s funnel stage, so new campaigns exclude the right people.", style="margin-top:14px"))
page("audiences-launcher", "Audiences", rd_main, CSS3 + ".card{margin-top:0}", "Ready-made audiences")

# ---------------- Mixer ----------------
mix_main = (header("Audience mixer", "Mix interests, behaviours and audiences, check the reach, and launch the result as an ad set", b2("Save as draft") + b1("Launch as ad set"), crumb="<span>Audiences</span> / <b>Mixer</b>")
    + grid("g21",
           '<div style="display:grid;gap:12px">'
           + '<div class="lane"><h4>Include people who match any of</h4><div class="chips2 inc"><span>Beach houses · 512 EGP</span><span class="or">OR</span><span>Frequent travellers · 776</span><span class="or">OR</span><span>Real estate investing · 753</span><span style="background:#fff;border:1.5px dashed #BFE5CE">+ add</span></div></div>'
           + '<div class="lane"><h4>And also match</h4><div class="chips2 nar"><span>Age 28–50</span><span>Egypt · Cairo, Giza, Alexandria</span><span>Parents</span></div></div>'
           + '<div class="lane"><h4>Leave out</h4><div class="chips2 exc"><span>Buyers · CRM (412)</span><span>Leads · last 60 days</span><span>Employees</span></div></div>'
           + card("Suggestions", '<div class="pills" style="margin-top:10px"><span>+ Luxury travel · 690 EGP</span><span>+ Engaged shoppers · 812</span><span>+ Video 75% viewers · 455</span></div>', "", "Options that did well for you before, with their cost per lead.")
           + "</div>",
           card("Estimated reach", '<div style="font-size:30px;font-weight:600;letter-spacing:-.02em;margin-top:10px">1.4M – 1.7M</div><p class="cs">people on Facebook and Instagram</p><div class="gauge"><b></b></div><div class="gl"><span>Too narrow</span><span>Good</span><span>Too broad</span></div>'
                + '<div style="height:16px"></div><div class="sumr"><span>Expected cost per lead</span><b>560 – 690 EGP</b></div><div class="sumr"><span>Based on</span><b>19 ad sets you ran</b></div><div class="sumr"><span>Will run in</span><b>Sea View Residences · Leads</b></div><div class="sumr"><span>Daily budget</span><b>3,000 EGP</b></div>'
                + '<div class="note3" style="margin-top:16px">“Good size. Exclusions are set, so we won’t pay for buyers.”<span>your Gildana analyst</span></div>')))
page("audiences-mixer", "Audiences", mix_main, CSS3 + ".card{margin-top:0}", "Audience mixer")

# ---------------- Split test ----------------
cells = "".join(f'<div class="tc2{" win" if w else ""}"><div style="display:flex;justify-content:space-between"><b>{n}</b>{pill("Leading", GOOD) if w else ""}</div><small>{d}</small><div class="sumr"><span>Leads so far</span><b>{l}</b></div><div class="sumr"><span>Cost per lead</span><b>{c}</b></div>{bar(p, E if w else "#B6C2BB", 200)}</div>' for n, d, l, c, p, w in [
    ("A · Beach houses", "Interest", 64, "498 EGP", 92, True), ("B · Lookalike buyers 1%", "Lookalike", 51, "611 EGP", 74, False), ("C · Broad, no interests", "Age 28–50 only", 39, "804 EGP", 56, False)])
st_main = (header("Split tests", "Same ads, same budget, different audiences. A fair answer to “who should we target?”", b1("+ Create a split-test campaign"), crumb="<span>Audiences</span> / <b>Split tests</b>")
    + card("Running · Who buys sea view homes?", f'<div class="g g3" style="margin-top:12px">{cells}</div><div class="btns"><span class="btl">Day 5 of 7 · 92% sure A wins · ends Sunday</span></div>', pill("Running", INFO), "Meta split test · 3 audiences · 3,000 EGP a day each")
    + grid("g21", card("Create a split-test campaign", '<div class="formc" style="margin-top:12px"><div class="f2"><div class="field"><label>Name</label><div class="inp">Who wants offices in New Cairo?</div></div><div class="field"><label>Ad account</label><div class="inp">Nile Business Parks · LinkedIn ⌄</div></div></div>'
                  + '<div class="field"><label>Audiences to compare (2–4)</label><div class="chips2 inc"><span>Job title: CFO, COO</span><span>Industry: Tech</span><span>Company size 50–500</span><span style="background:#fff;border:1.5px dashed #BFE5CE">+ add</span></div></div>'
                  + '<div class="f2"><div class="field"><label>Ads</label><div class="inp">Offices from 120 m² · 2 ads ⌄</div></div><div class="field"><label>Judge by</label><div class="inp">Cost per lead ⌄</div></div></div>'
                  + '<div class="f2"><div class="field"><label>Budget per audience</label><div class="inp">2,000 EGP a day</div></div><div class="field"><label>Length</label><div class="inp">7 days</div></div></div><div class="btns"><span class="bt">Create, paused</span><span class="btl">You’ll approve before it spends</span></div></div>'),
           card("Finished tests", "".join(f'<div class="ck"><span class="y" style="background:#E3F7EC;color:#0E8A50">✓</span><div><b>{n}</b><small style="display:block;color:#66736C">{r}</small></div></div>' for n, r in [
               ("Families vs investors", "Families won · 41% cheaper leads"), ("Video vs carousel", "Video won · 28% cheaper"), ("Arabic vs English text", "No clear winner · run longer")]))))
page("audiences-split-test", "Audiences", st_main, CSS3 + ".card{margin-top:14px}.g .card{margin-top:0}", "Split tests")

# ---------------- Google ----------------
GK = [("Spend", "747K", "EGP", "+8%", "flat", T), ("Clicks", "92.4K", "", "+11%", "up", T), ("CTR", "3.21%", "", "+0.2", "up", A), ("CPC", "8.08", "EGP", "−3%", "up", E), ("Conversions", "1,102", "", "+14%", "up", E), ("Conv. rate", "1.19%", "", "+0.04", "up", E)]
gk = kpis([(n, v, u, d, t, c, wave(8, 5, 1, .3, i)) for i, (n, v, u, d, t, c) in enumerate(GK)])


def qs(n):
    return '<span class="qs">' + "".join(f'<i class="{"on" if i < n else ""}"></i>' for i in range(10)) + f"</span> <small style='display:inline'>{n}</small>"


kw = [[f'<b class="n">{k}</b><small>{c}</small>', pill(m, NEUT), qs(q), f"{i}", f"{ct}%", f"{cpc}", f"<b>{cv}</b>", f"{cpa}"] for k, c, m, q, i, ct, cpc, cv, cpa in [
    ("nile homes", "Brand search", "Exact", 9, "41,200", "9.8", "3.10", 312, "98"), ("north coast apartments", "Sea View · Search", "Phrase", 7, "88,400", "2.4", "11.40", 141, "1,712"),
    ("sea view chalets", "Sea View · Search", "Phrase", 6, "52,100", "2.1", "12.80", 96, "1,456"), ("شقق الساحل الشمالي", "Sea View · Arabic", "Broad", 5, "120,800", "1.2", "9.70", 118, "1,193"),
    ("buy apartment installments", "Generic", "Broad", 3, "64,300", "0.9", "14.20", 22, "3,712")]]
stm = [[f'<b class="n">{s}</b><small>matched “{k}”</small>', f"{c}", f"{sp}", f"<b>{cv}</b>", pill(a, BAD if "negative" in a else GOOD)] for s, k, c, sp, cv, a in [
    ("nile homes coast prices", "nile homes", "1,840", "5.7K", 61, "Add as keyword"), ("north coast rent daily", "north coast apartments", "1,120", "12.8K", 0, "Add as negative"),
    ("sea view jobs", "sea view chalets", "410", "5.2K", 0, "Add as negative"), ("chalets ain sokhna installments", "buy apartment installments", "620", "8.8K", 3, "Add as negative")]]
g_main = (header("Google", "Keyword, search-term and placement performance across every Google Ads account", fresh() + b1("Share report"))
    + filters(platform=False)
    + story("This month on Google", "Your brand name brings leads for <em>98 EGP</em>. Wide keywords cost 15× more.",
            [(E, "Brand search: 312 conversions at 98 EGP each."), (CO, "18K EGP went to searches like “north coast rent daily”. Nobody bought."), (SA, "Quality score 3 on “buy apartment installments”: the ad and page don’t match.")],
            '<span class="bt">Add 3 negatives</span><span class="bt gh">Pause weak keyword</span>')
    + '<div style="margin-top:14px"></div>' + gk
    + '<nav class="tabs4"><span class="on">Keywords <em>148</em></span><span>Search terms <em>2,310</em></span><span>Display & YouTube placements <em>412</em></span></nav>'
    + card("", table([("Keyword", ""), ("Match", ""), ("Quality score", ""), ("Impr.", "num"), ("CTR", "num"), ("CPC", "num"), ("Conv.", "num"), ("CPA", "num")], kw), style="border-top-left-radius:0;border-top-right-radius:0;border-top:0")
    + card("Search terms people typed", table([("Search term", ""), ("Clicks", "num"), ("Spend", "num"), ("Conv.", "num"), ("", "")], stm), b2("Download CSV"), "What people actually typed before clicking your ad.", style="margin-top:14px"))
page("google", "Google", g_main, CSS3 + ".tabs4{margin-top:18px;background:#fff;border:1px solid var(--line);border-bottom:1px solid var(--line);border-radius:16px 16px 0 0;padding:0 12px}", "Google")

# ---------------- Programmatic ----------------
PK = [("Spend", "72K", "EGP", "+4%", "flat", SA), ("Impressions", "3.4M", "", "+9%", "up", SA), ("Viewable", "71%", "", "+3", "up", E), ("Video completes", "62%", "", "+5", "up", T), ("CTR", "0.21%", "", "+0.02", "up", S), ("CPM", "21.2", "EGP", "−6%", "up", A)]
pk = kpis([(n, v, u, d, t, c, wave(8, 5, 1, .3, i)) for i, (n, v, u, d, t, c) in enumerate(PK)])
prc = [[name_cell(n, p, c), pill(f, NEUT), f"{s}K", im, f"{v}%", vc, (f"{ct}%" if ct != "—" else "—"), pill(st, GOOD if st == "Active" else INFO)] for n, p, c, f, s, im, v, vc, ct, st in [
    ("Sea View · CTV evenings", "Display & Video 360", SA, "CTV", 28, "610K", 96, "88%", "—", "Active"), ("Sea View · Premium news sites", "Display & Video 360", SA, "Display", 19, "1.4M", 68, "—", "0.24", "Active"),
    ("Launch · YouTube 15s", "Display & Video 360", SA, "Video", 14, "820K", 74, "61%", "0.18", "Active"), ("Lifestyle · Native articles", "StackAdapt", S, "Native", 11, "540K", 63, "—", "0.31", "Learning")]]
fm = hbars([("CTV", 28, A, "28K · 96% viewable"), ("Display", 19, E, "19K · 68%"), ("Video", 14, T, "14K · 74%"), ("Native", 11, S, "11K · 63%")])
pr_main = (header("Programmatic", "Display & Video 360 and StackAdapt: display, video, native and CTV through DSP partners", fresh() + b1("+ New programmatic campaign"))
    + filters(platform=False)
    + '<div style="margin-top:16px"></div>' + pk
    + grid("g21", card("Impressions and site visits after seeing an ad", stacked(N, [(SA, wave(N, 60, 14, .6)), (A, wave(N, 30, 8, .3, 1)), (S, wave(N, 22, 5, .2, 2))], 210, line=(E, wave(N, 40, 9, .8, .5))),
                       legend([("Display", SA), ("CTV", A), ("Native", S), ("Site visits", E)])),
           card("By format", fm, "", "CTV is seen fully almost every time."))
    + card("Campaigns", table([("Campaign", ""), ("Format", ""), ("Spend", "num"), ("Impr.", "num"), ("Viewable", "num"), ("Completes", "num"), ("CTR", "num"), ("", "")], prc), style="margin-top:14px"))
page("programmatic", "Programmatic", pr_main, CSS3 + ".g .card{margin-top:0}", "Programmatic")

# ---------------- New programmatic campaign ----------------
pn_main = (header("New programmatic campaign", "We create it paused. Nothing spends until you approve.", b2("Cancel") + b1("Create, paused"), crumb="<span>Programmatic</span> / <b>New</b>")
    + grid("g21",
           '<div style="display:grid;gap:14px">'
           + card("1 · Partner", '<div class="g g2" style="margin-top:10px"><div class="opt on"><b>✓ Display & Video 360</b><small>Google’s DSP · display, YouTube, CTV</small></div><div class="opt"><b>StackAdapt</b><small>native, display, CTV</small></div></div>')
           + card("2 · Format", '<div class="g g4" style="margin-top:10px"><div class="opt"><b>Display</b><small>banners</small></div><div class="opt on"><b>✓ CTV</b><small>smart TVs</small></div><div class="opt"><b>Video</b><small>YouTube & web</small></div><div class="opt"><b>Native</b><small>inside articles</small></div></div>')
           + card("3 · Budget and dates", '<div class="f2" style="margin-top:10px"><div class="field"><label>Total budget</label><div class="inp">60,000 EGP</div></div><div class="field"><label>Dates</label><div class="inp">1 Jun → 30 Jun 2026</div></div><div class="field"><label>Advertiser</label><div class="inp">Nile Homes · DV360 ⌄</div></div><div class="field"><label>Frequency cap</label><div class="inp">3 a week per household</div></div></div>')
           + card("4 · Audience and creatives", '<div class="f2" style="margin-top:10px"><div class="field"><label>Audience</label><div class="inp">Site visitors 30d + Lookalike 3% ⌄</div></div><div class="field"><label>Creative</label><div class="inp">Sunset tour · 0:22 (from library) ⌄</div></div></div>')
           + "</div>",
           card("Summary", '<div class="sumr"><span>Partner</span><b>Display & Video 360</b></div><div class="sumr"><span>Format</span><b>CTV</b></div><div class="sumr"><span>Budget</span><b>60,000 EGP</b></div><div class="sumr"><span>About a day</span><b>2,000 EGP</b></div><div class="sumr"><span>Expected households</span><b>180K – 240K</b></div><div class="sumr"><span>Status after create</span><b>Paused</b></div>'
                + '<div class="note3" style="margin-top:16px">“CTV is great for the launch, people watch on the big screen.”<span>your Gildana analyst</span></div>')))
page("programmatic-new", "Programmatic", pn_main, CSS3 + ".card{margin-top:0}", "New programmatic campaign")
print("ok")
