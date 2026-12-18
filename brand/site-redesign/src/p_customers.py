"""Customers and its subpages."""
from kit import *

CSS4 = '''.opt{display:block;padding:12px 14px;border:1px solid #E4EBE7;border-radius:12px;background:#fff}.opt b{display:block;font-size:13.5px;font-weight:600}.opt small{display:block;color:#667085;font-size:12px;margin-top:3px}.opt.on{border-color:#12B76A;background:#ECFDF3}

.cnav{display:flex;flex-direction:row;gap:2px;border-bottom:1px solid var(--line);margin-top:14px}.cnav span{font-size:13.5px;color:var(--muted);padding:10px 12px;border-bottom:2px solid transparent;white-space:nowrap}.cnav span.on{color:#0B2A1F;font-weight:600;border-color:#12B76A}
.ppl td .av{margin-right:10px;vertical-align:middle}.nm2{display:inline-block;vertical-align:middle}.nm2 b{display:block;font-size:13.5px}.nm2 small{font-size:12px;color:var(--muted)}
.intent{display:inline-flex;gap:3px;vertical-align:middle}.intent i{width:16px;height:6px;border-radius:99px;background:#E4E8E2}.intent i.on{background:#12B76A}.intent.h i.on{background:#0E8A50}
.stage{font-size:11.5px;font-weight:600;border-radius:99px;padding:3px 9px;white-space:nowrap}
.tl{position:relative;display:grid;gap:0}.tl:before{content:"";position:absolute;left:114px;top:8px;bottom:8px;width:2px;background:#EEF1EC}
.tli{display:grid;grid-template-columns:90px 30px 1fr;gap:10px;padding:6px 0}.tli .t{font-size:12px;color:#9AA49E;text-align:right;padding-top:5px;white-space:nowrap}
.tli .ic{width:28px;height:28px;border-radius:50%;display:grid;place-items:center;font-size:13px;box-shadow:0 0 0 3px #fff;position:relative}
.tli .c b{font-size:13.5px;display:block}.tli .c small{font-size:12px;color:var(--muted)}
.sc{display:grid;grid-template-columns:1fr auto;gap:4px 10px;align-items:center;margin-top:10px;font-size:13px}.sc .bar{grid-column:1/3;height:8px}
.flow{display:flex;align-items:stretch;gap:0;margin-top:14px;overflow:hidden}
.fs{flex:1;position:relative;background:#fff;border:1px solid var(--line);border-radius:14px;padding:14px;margin-right:22px}
.fs:after{content:"→";position:absolute;right:-19px;top:50%;transform:translateY(-50%);color:#9AA49E;font-weight:700}.fs:last-child{margin-right:0}.fs:last-child:after{display:none}
.fs .n{font-size:26px;font-weight:600;letter-spacing:-.02em}.fs h4{font-size:13px}.fs p{font-size:12px;color:var(--muted);margin-top:4px;line-height:1.4}
.fs .msg{margin-top:10px;background:#F5F6F2;border-radius:10px;padding:8px 10px;font-size:12px;color:#33413A}
.chat{display:grid;gap:8px;margin-top:12px}.bub{max-width:80%;font-size:13px;line-height:1.45;border-radius:14px;padding:9px 12px}.bub.in{background:#F1F3EF;border-bottom-left-radius:4px}.bub.out{justify-self:end;background:#DCF7E6;border-bottom-right-radius:4px}
.bub small{display:block;font-size:10.5px;color:#9AA49E;margin-top:3px;text-align:right}
.cv{display:grid;grid-template-columns:36px 1fr auto;gap:10px;align-items:center;padding:10px;border-radius:12px}.cv.on{background:#EAF6EE}.cv b{font-size:13px;display:block}.cv small{font-size:12px;color:var(--muted)}
.pair{display:grid;grid-template-columns:1fr 60px 1fr;gap:10px;align-items:center}.pc2{border:1px solid var(--line);border-radius:14px;padding:14px;background:#fff;display:grid;gap:6px;font-size:13px}
.pc2 .row{display:flex;justify-content:space-between;gap:8px}.pc2 .row span{color:var(--muted)}.pc2 .row b.m{color:#0E8A50}
.vs{width:44px;height:44px;border-radius:50%;background:#0B2A1F;color:#C6F36B;display:grid;place-items:center;font-weight:700;margin:auto}
.drop{border:2px dashed #BFE5CE;border-radius:18px;padding:30px;text-align:center;background:#F7FCF9}.drop b{font-size:16px}.drop p{font-size:13px;color:var(--muted);margin-top:4px}
.map{display:grid;grid-template-columns:1fr 24px 1fr;gap:8px;align-items:center;font-size:13px;margin-top:8px}.map .a{background:#F5F6F2;border-radius:8px;padding:7px 10px;font-family:ui-monospace,Menlo,monospace;font-size:12px}
.map .b{border:1px solid var(--line);border-radius:8px;padding:7px 10px}.map i{text-align:center;color:#9AA49E;font-style:normal}
.int{display:grid;grid-template-columns:44px 1fr auto;gap:12px;align-items:center;border:1px solid var(--line);border-radius:14px;padding:12px;background:#fff}
.int .lg{width:44px;height:44px;border-radius:12px;display:grid;place-items:center;font-weight:800;color:#fff;font-size:15px}
'''

TABS = ["People", "Next actions", "Audiences", "Journeys", "WhatsApp", "CRM & conversions", "Import", "Identity review", "Projects"]


def cnav(active):
    return '<nav class="cnav">' + "".join(f'<span class="{"on" if t == active else ""}">{t}</span>' for t in TABS) + "</nav>"


def av(ini, c):
    return f'<span class="av" style="background:{c}">{ini}</span>'


def intent(n):
    return f'<span class="intent{" h" if n >= 4 else ""}">' + "".join(f'<i class="{"on" if i < n else ""}"></i>' for i in range(5)) + "</span>"


STG = {"New lead": INFO, "Qualified": GOOD, "Visited": ("#E8F7F1", "#0E8A50"), "Reserved": ("#FFF3D6", "#9A6A0C"), "Bought": ("#0B2A1F", "#C6F36B"), "Lost": NEUT}


def stage(s):
    t = STG[s]
    return f'<span class="stage" style="background:{t[0]};color:{t[1]}">{s}</span>'


PEOPLE = [("OK", "Omar K.", "+20 10•• ••• 418", "#C6F36B", "Visited", 5, "Sea View · 3-bed", "Meta · Sunset tour", "2 h ago", "Call today"),
          ("MH", "Mariam H.", "m•••@gmail.com", "#B9E6F5", "Qualified", 4, "Sea View · 2-bed", "Google · Brand search", "Yesterday", "Invite to show villa"),
          ("YA", "Youssef A.", "+20 12•• ••• 902", "#FFE3C2", "Reserved", 5, "Sea View · 2-bed", "Meta · Ramadan offer", "3 days", "Send contract"),
          ("NS", "Nour S.", "+971 5• ••• 331", "#E4DAFB", "New lead", 3, "Coast · chalets", "TikTok · Launch teaser", "Today", "WhatsApp in 1 hour"),
          ("KM", "Karim M.", "k•••@outlook.com", "#D7F0E0", "Bought", 5, "Sea View · 3-bed", "Meta → Google → Direct", "12 days", "Ask for a referral"),
          ("SF", "Salma F.", "+20 11•• ••• 207", "#FCE1DA", "Lost", 1, "Business Parks", "LinkedIn · Offices", "40 days", "Leave alone")]
prow = [[f'{av(i, c)}<span class="nm2"><b>{n}</b><small>{ph}</small></span>', stage(s), intent(it), p, src, last, f'<b style="font-size:12.5px;color:#0E8A50">{nx}</b>'] for i, n, ph, c, s, it, p, src, last, nx in PEOPLE]
people_main = (header("Customers", "18,420 people across ads, website and CRM, joined only on CRM ID, phone, email or account. Never on IP or behaviour.", fresh() + b2("Process now") + b1("+ Import"))
    + cnav("People")
    + '<div style="margin-top:16px"></div>' + kpis([("People", "18.4K", "", "+1,204", "up", E, wave(8, 5, 1, .3)), ("Leads this month", "2,914", "", "+18%", "up", T, wave(8, 5, 1, .3, 1)),
                                                     ("Qualified", "1,078", "", "37%", "up", A, wave(8, 5, 1, .3, 2)), ("Visited a show unit", "312", "", "+24%", "up", S, wave(8, 5, 1, .3, 3)),
                                                     ("Reserved", "41", "", "+9", "up", SA, wave(8, 5, 1, .3, 4)), ("Bought", "19", "", "+6", "up", E, wave(8, 5, 1, .3, 5))])
    + '<div class="filters" style="margin-top:16px"><span class="f on"><b>Purchase intent: high</b> ⌄</span><span class="f">Stage: any ⌄</span><span class="f">Project: any ⌄</span><span class="f">Source: any ⌄</span><span class="f">Most likely to buy (model) ⌄</span><span class="srch" style="font-size:12.5px;color:#9AA49E;border:1px solid var(--line);border-radius:99px;padding:7px 14px;width:220px;background:#fff">⌕ Name, phone or email</span></div>'
    + card("", table([("Person", ""), ("Stage", ""), ("Intent", ""), ("Interested in", ""), ("First came from", ""), ("Last seen", ""), ("Next step", "")], prow) + '<div class="btns" style="justify-content:space-between"><span class="btl">Showing 6 of 214 with high intent</span><span class="bt gh">Next 50 →</span></div>', style="margin-top:12px", cls="ppl"))
page("customers", "Customers", people_main, CSS4, "Customers")

# ---------------- Profile ----------------
TL = [("Today 09:30", E, "▶", "Visited /sea-view/units for 6 min", "from Meta · Sunset tour · watched 3-bed floor plans"),
      ("Today 09:12", "#25D366", "✆", "WhatsApp: “Is the 3-bed still available with sea view?”", "answered by Hana in 4 min"),
      ("Yesterday", S, "☏", "Call with sales · 12 min", "CRM: stage → Visited · wants ground floor"),
      ("22 May", SA, "⌂", "Visited the show villa", "with family · CRM meeting logged"),
      ("18 May", T, "✎", "Sent the lead form", "Meta lead ad · Sea View Residences · Leads"),
      ("11 May", A, "◉", "First seen", "Clicked Google ad · Brand search")]
tl = "".join(f'<div class="tli"><span class="t">{t}</span><span class="ic" style="background:{c}22;color:{c}">{i}</span><div class="c"><b>{a}</b><small>{b}</small></div></div>' for t, c, i, a, b in TL)
prof_main = ('<div class="crumb"><span>Customers</span> / <b>Omar K.</b></div>'
    + header(f'{av("OK", "#C6F36B").replace("width:30px", "")}Omar K.', "Cairo · first seen 11 May · 9 touchpoints", b2("Add to audience") + b1("Log a call"), badges=stage("Visited") + pill("High intent", GOOD))
    + story("Next best action", "Call Omar <em>today</em>. He’s back on the 3-bed page twice since the visit.",
            [(E, "Chance to buy in 30 days: 64%, up from 31% last week."), (SA, "He asked about ground floor units on WhatsApp."), (S, "Best time to call: after 6 pm (he answered 3 of 3 calls then).")],
            '<span class="bt">Call now</span><span class="bt gh">Send 3-bed ground floor list</span>')
    + grid("g21", card("Timeline", f'<div class="tl" style="margin-top:12px">{tl}</div>', pill("9 events", NEUT)),
           '<div style="display:grid;gap:14px;align-content:start">'
           + card("Scores", '<div class="sc"><span>Chance to buy · 30 days</span><b>64%</b><div class="bar"><i style="width:64%;background:#12B76A"></i></div></div><div class="sc"><span>Purchase intent</span><b>5 / 5</b><div class="bar"><i style="width:100%;background:#0E8A50"></i></div></div><div class="sc"><span>Budget fit · 3-bed</span><b>Good</b><div class="bar"><i style="width:78%;background:#2ED3B7"></i></div></div><p class="cs" style="margin-top:10px">Model trained on your history →</p>')
           + card("Profile", "".join(f'<div class="ck"><span style="color:#66736C">{k}</span><b style="margin-left:auto">{v}</b></div>' for k, v in [("Interested in", "Sea View · 3-bed"), ("First touch", "Google · Brand search"), ("Lead from", "Meta · Sunset tour"), ("Owner", "Hana (sales)"), ("Consent", "Ads ✓ · WhatsApp ✓")]))
           + card("Identifiers", "".join(f'<div class="ck"><span style="color:#66736C">{k}</span><b style="margin-left:auto">{v}</b></div>' for k, v in [("CRM ID", "NH-20931"), ("Phone", "+20 10•• ••• 418"), ("Email", "o•••@gmail.com"), ("Website visitor", "2 devices")]) + '<p class="cs" style="margin-top:8px">No merges. Every record matched this profile directly.</p>')
           + card("Audiences and journeys", '<div class="pills" style="margin-top:10px"><span>Hot leads · Sea View</span><span>Journey: Visited → Reserve</span><span>Excluded from prospecting</span></div>')
           + "</div>"))
page("customer-profile", "Customers", prof_main, CSS4 + ".card{margin-top:0}.story2+.g{margin-top:14px}", "Customer profile")

# ---------------- Next actions ----------------
NA = [("OK", "Omar K.", "#C6F36B", "Visited", "64%", "Call today", "Back on the 3-bed page twice since the visit", "Hana"),
      ("YA", "Youssef A.", "#FFE3C2", "Reserved", "81%", "Send the contract", "Reserved 3 days ago, no reply to email", "Hana"),
      ("MH", "Mariam H.", "#B9E6F5", "Qualified", "38%", "Invite to the show villa", "Asked about payment plans twice", "Ahmed"),
      ("NS", "Nour S.", "#E4DAFB", "New lead", "22%", "WhatsApp within 1 hour", "Leads answered within 1 hour buy 3× more", "Ahmed"),
      ("TR", "Tarek R.", "#D7F0E0", "Qualified", "17%", "Show in ads only", "No answer to 3 calls. Let the ads do the work.", "—")]
nrow = [[f'{av(i, c)}<span class="nm2"><b>{n}</b></span>', stage(s), f"<b>{ch}</b>", f'<b class="n">{a}</b><small>{why}</small>', w, '<span class="bt gh" style="padding:5px 9px;font-size:12px">Add to the team’s to-do</span>'] for i, n, c, s, ch, a, why, w in NA]
stages_ = [("New lead", "1,204", "Who we are and the 3 projects", "Video · Sunset tour"), ("Qualified", "612", "Payment plans and unit prices", "Carousel · Floor plans"),
           ("Visited", "214", "Sea view at sunset, what neighbours say", "Video · Pool deck walk"), ("Reserved", "41", "Nothing. Excluded from ads.", "—")]
flow = '<div class="flow">' + "".join(f'<div class="fs"><h4>{s}</h4><div class="n">{n}</div><p>people</p><div class="msg"><b>Message:</b> {m}<br><span style="color:#66736C">{cr}</span></div></div>' for s, n, m, cr in stages_) + "</div>"
na_main = (header("Customers", "What to do next with each person, from their stage, signals, model scores, consent and when they were last contacted", fresh())
    + cnav("Next actions")
    + card("Today’s calls and messages", table([("Person", ""), ("Stage", ""), ("Chance to buy", "num"), ("Do this", ""), ("Who", ""), ("", "")], nrow), pill("5 people", GOOD), "Sorted by chance to buy and how long since we last talked.", style="margin-top:16px")
    + card("Ad messages by where people are", flow + '<div class="btns"><span class="bt">Create the 3 audiences →</span><span class="btl">They update every 15 minutes</span></div>', "", "Each stage sees the ad that moves it one step, using approved creatives.", style="margin-top:14px"))
page("customer-next-actions", "Customers", na_main, CSS4, "Next actions")

# ---------------- Customer audiences ----------------
CA = [("Hot leads · Sea View", "Intent 4+ and looked at Sea View in 14 days", "1,240", "+86", ["Meta ✓", "Google ✓"], E),
      ("Visited, not reserved", "Stage = Visited for more than 7 days", "214", "+12", ["Meta ✓", "TikTok ✓"], T),
      ("Buyers · exclude", "Stage = Bought", "412", "+6", ["Meta ✓", "Google ✓", "TikTok ✓", "DV360 ✓"], CO),
      ("Webinar sign-ups", "Event = Webinar registered", "620", "+0", ["LinkedIn ✓"], S)]
car = [[name_cell(n, d, c), f"<b>{s}</b>", f'<span style="color:#0E8A50">{ch}</span>', " ".join(pill(p, GOOD) for p in pl), "every 15 min"] for n, d, s, ch, pl, c in CA]
tmpl = grid("g4", *[f'<div class="opt"><b>{n}</b><small>{d}</small></div>' for n, d in [("Hot leads per project", "intent 4+ in 14 days"), ("Stuck after a visit", "visited, not reserved"), ("Buyers to exclude", "everyone who bought"), ("Lookalike seed", "best 1,000 customers")]])
ca_main = (header("Customers", "Audiences update themselves every 15 minutes and keep their ad-platform copies in sync", b1("+ New audience"))
    + cnav("Audiences")
    + card("Your audiences", table([("Audience", ""), ("People", "num"), ("This week", "num"), ("Sent to", ""), ("Updates", "")], car), style="margin-top:16px")
    + grid("g21", card("Start from a template", tmpl, "", "Each one is a normal audience you can edit afterwards."),
           card("Who is sent to ad platforms", '<div class="opt on" style="margin-top:10px"><b>✓ Leads and CRM contacts, unless they said no</b></div><div class="opt" style="margin-top:8px"><b>Only people with recorded ads consent</b></div>')))
page("customer-audiences", "Customers", ca_main, CSS4 + ".g .card{margin-top:0}", "Customer audiences")

mem = [[f'{av(i, c)}<span class="nm2"><b>{n}</b></span>', stage(s), d, nx] for i, n, c, s, d, nx in [
    ("OK", "Omar K.", "#C6F36B", "Visited", "2 days ago", "Reserve · 64%"), ("MH", "Mariam H.", "#B9E6F5", "Qualified", "5 days ago", "Visit · 38%"), ("RA", "Rana A.", "#FFE3C2", "Qualified", "1 week ago", "Visit · 29%")]]
cad_main = ('<div class="crumb"><span>Customers</span> / <span>Audiences</span> / <b>Hot leads · Sea View</b></div>'
    + header("Hot leads · Sea View", "Intent 4 or more and looked at Sea View in the last 14 days", b2("Edit rules") + b1("Create a campaign for it →"), badges=pill("1,240 people", GOOD))
    + '<div style="margin-top:16px"></div>' + kpis([("People now", "1,240", "", "+86", "up", E, wave(8, 5, 1, .3)), ("Since they entered · visited", "18%", "", "+3", "up", T, wave(8, 5, 1, .3, 1)),
                                                     ("Since they entered · reserved", "4.1%", "", "+0.6", "up", A, wave(8, 5, 1, .3, 2)), ("Revenue so far", "38.4M", "EGP", "+9.6M", "up", SA, wave(8, 5, 1, .3, 3))], cols=4)
    + grid("g21", card("Members (1,240)", table([("Person", ""), ("Stage", ""), ("Entered", ""), ("Likely next", "")], mem)),
           card("Ad platforms", "".join(f'<div class="ck"><span class="dot" style="background:{c}"></span>{n}<small style="color:#66736C;margin-left:6px">{m}</small><span class="tog"></span></div>' for n, c, m in [("Meta · Nile Homes Coast", E, "1,180 matched"), ("Google Ads · Customer Match", T, "910 matched"), ("TikTok", A, "not synced")]).replace('TikTok</span>', 'TikTok</span>').replace('not synced</small><span class="tog">', 'not synced</small><span class="tog off">')
                + '<p class="cs" style="margin-top:8px">Consent needed to send to ads: 1,198 of 1,240 have it.</p>')))
page("customer-audience-detail", "Customers", cad_main, CSS4 + ".card{margin-top:0}", "Customer audience")

# ---------------- Journeys ----------------
JR = [("Sea View · new lead to visit", "Active", "Nile Homes Coast", 1836, "212 moved this week", E), ("Stuck after visit → reserve", "Active", "Nile Homes Coast", 214, "31 moved", T),
      ("Business Parks · nurture", "Draft", "Nile Business Parks", 96, "not started", S)]
jr = [[name_cell(n, c, col), pill(s, GOOD if s == "Active" else NEUT), f"<b>{p:,}</b>", m] for n, s, c, p, m, col in JR]
j_main = (header("Customers", "Each person gets the message for where they are in the funnel, and leaves when they book or buy", b1("Create (as a draft)"))
    + cnav("Journeys")
    + card("Journeys", table([("Journey", ""), ("Status", ""), ("People in it", "num"), ("Last 7 days", "")], jr), '<span class="f">All companies ⌄</span>', style="margin-top:16px")
    + '<div class="note3" style="margin-top:18px">“Journeys are the ads version of a good salesperson: right message, right moment.”<span>your Gildana analyst</span></div>')
page("customer-journeys", "Customers", j_main, CSS4, "Journeys")

steps = [("1 · Just became a lead", "1,204", "Sunset tour video", "3 days", "Meta ad set ✓"), ("2 · Opened payment plans", "418", "8-year plan carousel", "5 days", "Meta ad set ✓"),
         ("3 · Booked a visit", "214", "Show villa reminder · WhatsApp", "until visit", "WhatsApp ✓"), ("Leaves", "212", "Reserved, bought or said no", "", "")]
jf = '<div class="flow">' + "".join(f'<div class="fs"><h4>{s}</h4><div class="n">{n}</div><p>people now</p><div class="msg"><b>{m}</b>{f"<br>shown for {d}" if d else ""}<br><span style="color:#0E8A50">{a}</span></div></div>' for s, n, m, d, a in steps) + "</div>"
jd_main = ('<div class="crumb"><span>Customers</span> / <span>Journeys</span> / <b>Sea View · new lead to visit</b></div>'
    + header("Sea View · new lead to visit", "Active · 212 people moved a step in the last 7 days · 88 left (booked, bought or lost)", b2("Pause the journey") + b1("Create the ad set for step 4 →"), badges=pill("Active", GOOD))
    + card("Steps", jf, "", "People move on their own when the CRM or website shows they did the next thing.", style="margin-top:16px")
    + grid("g2", card("Results", hbars([("Visited a show unit", 312, E, "312 · 17%"), ("Reserved", 41, T, "41 · 2.2%"), ("Bought", 19, SA, "19 · 1.0%")]), "", "Compared with 9% visits for leads outside the journey."),
           card("Audience and members", "".join(f'<div class="ck"><span>{k}</span><b style="margin-left:auto">{v}</b></div>' for k, v in [("Synced to", "Meta · 3 audiences"), ("Updates", "every 15 minutes"), ("Exits when", "Reserved, Bought or Lost in CRM"), ("Needs consent", "Ads ✓")]))))
page("customer-journey-detail", "Customers", jd_main, CSS4 + ".g .card{margin-top:0}", "Journey")

# ---------------- WhatsApp ----------------
conv = "".join(f'<div class="cv{" on" if i == 0 else ""}">{av(a, c)}<div><b>{n}</b><small>{m}</small></div><small>{t}</small></div>' for i, (a, n, c, m, t) in enumerate([
    ("OK", "Omar K.", "#C6F36B", "Is the 3-bed still available with sea…", "09:30"), ("NS", "Nour S.", "#E4DAFB", "Can I see the payment plan?", "09:12"),
    ("YA", "Youssef A.", "#FFE3C2", "Contract received, thank you", "Yesterday"), ("MH", "Mariam H.", "#B9E6F5", "What time is the show villa open?", "Yesterday")]))
chat = '''<div class="chat"><div class="bub in">Hi, I saw the sunset video. Is the 3-bed still available with sea view?<small>09:30</small></div>
<div class="bub out">Hi Omar! Yes, we have 2 left on the ground floor, both facing the sea. Want me to send the floor plans?<small>Hana · 09:34</small></div>
<div class="bub in">Yes please, and the 8-year plan<small>09:36</small></div></div>'''
agents = [[f'{av(a, c)}<span class="nm2"><b>{n}</b></span>', f"<b>{r}</b>", f"{cnt}", bar(p, E if p > 60 else SA, 90)] for a, n, c, r, cnt, p in [("H", "Hana", "#C6F36B", "4 min", 312, 78), ("A", "Ahmed", "#B9E6F5", "11 min", 204, 61), ("S", "Sara", "#FFE3C2", "42 min", 96, 34)]]
wa_main = (header("Customers", "WhatsApp conversations from your CRM, last 30 days", b2("Load demo conversations"))
    + cnav("WhatsApp")
    + story("Reply speed", "Leads answered within <em>5 minutes</em> visit 3× more often.",
            [(E, "Median reply: 9 minutes. Hana replies in 4."), (SA, "62 chats waited more than 1 hour this month.")], note=("“An association, not a test. But a strong hint to answer fast.”", "your Gildana analyst"))
    + grid("g12", card("Conversations (1,204)", conv), card("Omar K. · Sea View · 3-bed", chat, stage("Visited")))
    + card("Agents", table([("Agent", ""), ("Median reply", "num"), ("Chats", "num"), ("Led to a visit", "")], agents), style="margin-top:14px"))
page("customer-whatsapp", "Customers", wa_main, CSS4 + ".g .card{margin-top:0}.story2+.g{margin-top:14px}", "WhatsApp")

# ---------------- CRM ----------------
ints = "".join(f'<div class="int"><span class="lg" style="background:{c}">{l}</span><div><b>{n}</b><small style="display:block;color:#66736C;font-size:12px">{d}</small></div>{s}</div>' for l, n, d, c, s in [
    ("H", "HubSpot", "Stages, meetings and deals · every 5 min", "#FF7A59", pill("Connected", GOOD)), ("Z", "Zoho CRM", "Leads, calls and sales", "#E42527", '<span class="bt gh" style="padding:5px 10px;font-size:12px">Connect</span>'),
    ("S", "Salesforce", "Opportunities and stages", "#00A1E0", '<span class="bt gh" style="padding:5px 10px;font-size:12px">Connect</span>'), ("{ }", "Any CRM · webhook", "One record or a list (JSON)", "#0B2A1F", '<span class="bt gh" style="padding:5px 10px;font-size:12px">Get URL</span>')])
back = "".join(f'<div class="ck"><span class="dot" style="background:{c}"></span><div><b>{n}</b><small style="display:block;color:#66736C">{d}</small></div><span class="tog{"" if on else " off"}"></span></div>' for n, d, c, on in [
    ("Meta · Conversions API", "Qualified, Visited, Bought · 1,078 sent this month", E, True), ("Google Ads · offline conversions", "Visited, Bought · 331 sent", T, True), ("TikTok · Events API", "Bought", A, False)])
crm_main = (header("Customers", "Your CRM sends stages, meetings, reservations, sales and WhatsApp messages in; outcomes go back to the ad platforms", b2("Load demo CRM history"))
    + cnav("CRM & conversions")
    + grid("g2", card("Connect a CRM", f'<div style="display:grid;gap:10px;margin-top:12px">{ints}</div>'),
           '<div style="display:grid;gap:14px;align-content:start">' + card("Send outcomes back to the ad platforms", back, "", "So Meta and Google learn who buys, not just who fills forms.")
           + card("Field and stage mapping", '<div class="map"><span class="a">dealstage = "appointmentscheduled"</span><i>→</i><span class="b">Visited</span></div><div class="map"><span class="a">dealstage = "contractsent"</span><i>→</i><span class="b">Reserved</span></div><div class="map"><span class="a">dealstage = "closedwon"</span><i>→</i><span class="b">Bought</span></div><div class="btns"><span class="bt gh">Save mapping</span></div>') + "</div>")
    + grid("g2", card("Next-step predictions · what they are based on", hbars([("Visited pricing page twice", 34, E, "+34%"), ("Replied on WhatsApp in 1 h", 28, T, "+28%"), ("Came from brand search", 19, A, "+19%"), ("No answer to 3 calls", 22, CO, "−22%")], 40), b2("Recalculate now")),
           card("Recent events", "".join(f'<div class="ck"><span class="dot" style="background:{c}"></span><div><b>{a}</b><small style="display:block;color:#66736C">{b}</small></div><small style="margin-left:auto;color:#9AA49E">{t}</small></div>' for c, a, b, t in [
               (E, "Omar K. → Visited", "HubSpot · deal 20931", "2 min"), (SA, "Youssef A. → Reserved", "HubSpot · 3-bed · 4.1M EGP", "1 h"), ("#0B2A1F", "Karim M. → Bought", "sent to Meta and Google", "Yesterday")]))))
page("customer-crm", "Customers", crm_main, CSS4 + ".g .card{margin-top:0}", "CRM & conversions")

# ---------------- Import ----------------
imp_main = (header("Customers", "Import a CRM export: leads, stages, meetings, reservations and sales", "")
    + cnav("Import")
    + '<div class="drop" style="margin-top:16px"><b>Drop a CSV or Excel file here</b><p>or <u>choose a file</u> · up to 200,000 rows · we read the columns and suggest the matching</p></div>'
    + grid("g21", card("Match your columns", "".join(f'<div class="map"><span class="a">{a}</span><i>→</i><span class="b">{b} ⌄</span></div>' for a, b in [("Client Name", "Name"), ("Mobile", "Phone"), ("E-mail", "Email"), ("Deal Stage", "Stage"), ("Unit", "Interested in"), ("Deal Value", "Sale value · EGP"), ("Created On", "Date")]), pill("7 of 7 matched", GOOD), "From “nile-homes-crm-may.xlsx” · 4,812 rows"),
           card("Before we import", "".join(f'<div class="ck"><span class="y" style="background:{t[0]};color:{t[1]}">{m}</span>{n}</div>' for n, m, t in [("4,812 rows read", "✓", GOOD), ("4,652 match people we know", "✓", GOOD), ("122 new people", "+", INFO), ("38 rows with no phone or email · skipped", "!", WARN)])
                + '<div class="btns"><span class="bt">Import 4,774 rows</span></div>')))
page("customer-import", "Customers", imp_main, CSS4 + ".g .card{margin-top:0}", "Import")

# ---------------- Identity review ----------------
def person(n, rows):
    return '<div class="pc2"><b style="font-size:15px">' + n + "</b>" + "".join(f'<div class="row"><span>{k}</span><b class="{"m" if m else ""}">{v}</b></div>' for k, v, m in rows) + "</div>"


pairs = ""
for a, b, why in [(("Omar K.", [("Phone", "+20 10•• ••• 418", True), ("Email", "o•••@gmail.com", False), ("Source", "Meta lead form", False), ("City", "Cairo", True)]),
                   ("Omar Khaled", [("Phone", "+20 10•• ••• 418", True), ("Email", "—", False), ("Source", "HubSpot", False), ("City", "Cairo", True)]), "Same phone number"),
                  (("Mariam H.", [("Email", "m•••@gmail.com", True), ("Phone", "+20 11•• ••• 552", False), ("Source", "Google", False), ("Project", "Sea View", True)]),
                   ("Mariam Hassan", [("Email", "m•••@gmail.com", True), ("Phone", "+20 12•• ••• 017", False), ("Source", "WhatsApp", False), ("Project", "Sea View", True)]), "Same email, different phones")]:
    pairs += card(why, f'<div class="pair" style="margin-top:12px">{person(*a)}<span class="vs">=?</span>{person(*b)}</div><div class="btns" style="justify-content:center"><span class="bt">Same person · merge</span><span class="bt gh">Different people</span></div>', style="margin-top:14px")
rev_main = (header("Customers", "Possible duplicates we didn’t merge on our own. You decide.", pill("14 to review", WARN))
    + cnav("Identity review")
    + '<p class="cs" style="margin-top:14px">We only join people on CRM ID, phone, email or account. When only part matches, we ask.</p>' + pairs)
page("customer-review", "Customers", rev_main, CSS4, "Identity review")

# ---------------- Projects ----------------
PR = [("Sea View Residences", "Nile Homes Coast", "sea view, سي فيو, seaview", 1840, 14, "62.1M", E), ("Nile Homes City", "Nile Homes City", "city, سيتي", 920, 4, "15.8M", T),
      ("Coast Chalets", "Nile Homes Coast", "chalets, شاليهات", 610, 1, "3.4M", A), ("Business Parks", "Nile Business Parks", "offices, parks, مكاتب", 96, 0, "—", S)]
prr = [[name_cell(n, c, col), f'<small style="display:block;color:#66736C">{sp}</small>', f"<b>{p:,}</b>", f"{b}", f"<b>{r}</b>"] for n, c, sp, p, b, r, col in PR]
proj_main = (header("Projects", "Customers are linked to the projects they look at, ask about and buy", "")
    + cnav("Projects")
    + grid("g21", card("Your projects", table([("Project", ""), ("Other spellings", ""), ("Interested people", "num"), ("Bought", "num"), ("Revenue", "num")], prr)),
           card("Add a project", '<div class="formc" style="display:grid;gap:12px;margin-top:12px"><div class="field"><label>Name</label><div class="inp ph">e.g. Marina Towers</div></div><div class="field"><label>Company</label><div class="inp">Nile Homes ⌄</div></div><div class="field"><label>Other spellings (comma separated)</label><div class="inp ph">marina, مارينا</div></div><div class="btns" style="margin:0"><span class="bt">Add project</span></div></div>')))
page("customer-projects", "Customers", proj_main, CSS4 + ".g .card{margin-top:0}", "Projects")
print("ok")
