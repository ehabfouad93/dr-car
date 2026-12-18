"""Batch 5: Revenue (+models, experiments), To-do (+rules), Ask AI, Reports, Leads sync."""
from kit import *

CSS5 = '''
.rnav{display:flex;flex-direction:row;gap:2px;border-bottom:1px solid var(--line);margin-top:14px}.rnav span{font-size:13.5px;color:var(--muted);padding:10px 12px;border-bottom:2px solid transparent;white-space:nowrap}.rnav span.on{color:#0B2A1F;font-weight:600;border-color:#12B76A}
.fun{display:grid;grid-template-columns:repeat(6,1fr);gap:0;margin-top:16px;align-items:start}
.fun .st{padding:0 10px;border-left:1px solid #EEF1EC}.fun .st:first-child{border-left:0;padding-left:0}
.fun .st small{display:block;font-size:12px;color:var(--muted)}.fun .st b{display:block;font-size:24px;letter-spacing:-.02em;margin-top:2px}
.fun .st .cv{font-size:11.5px;font-weight:600;color:#0E8A50;margin-top:2px;display:block}
.fun .cw{height:170px;display:flex;align-items:flex-end;margin-top:10px;border-bottom:1px solid #E4EBE7}.fun .col{width:70%;border-radius:8px 8px 2px 2px}
.mdl{display:flex;flex-direction:row;gap:6px}.mdl span{font-size:12.5px;border:1px solid var(--line);border-radius:99px;padding:5px 12px;background:#fff}.mdl span.on{background:#0B2A1F;color:#fff;border-color:#0B2A1F}
.todo{display:grid;grid-template-columns:34px 1fr auto;gap:14px;align-items:start;padding:14px 0;border-bottom:1px solid #F0F2EE}.todo:last-child{border:0}
.todo .ic{width:34px;height:34px;border-radius:11px;display:grid;place-items:center;font-weight:800;font-size:14px}
.todo b{font-size:14px;display:block}.todo p{font-size:12.5px;color:var(--muted);margin-top:3px;line-height:1.45}.todo .why{font-size:12px;color:#33413A;background:#F6F8F4;border-radius:8px;padding:6px 9px;margin-top:8px;display:inline-block}
.todo .acts2{display:flex;gap:6px;align-items:center}
.ring5{width:56px;height:56px;border-radius:50%;display:grid;place-items:center;background:conic-gradient(#12B76A 0 33%,#E4ECE6 33% 100%)}.ring5 span{width:44px;height:44px;border-radius:50%;background:#fff;display:grid;place-items:center;font-weight:700;font-size:13px}
.chat2{display:grid;gap:14px;margin-top:16px}
.q{justify-self:end;background:#0B2A1F;color:#fff;border-radius:16px 16px 4px 16px;padding:10px 14px;font-size:14px;max-width:70%}
.a{background:#fff;border:1px solid var(--line);border-radius:16px 16px 16px 4px;padding:16px 18px;max-width:86%;font-size:13.5px;line-height:1.55;color:#24322B}
.a h4{font-family:"Instrument Serif",serif;font-weight:400;font-size:23px;line-height:1.15;color:#0B2A1F}.a h4 em{color:#0E8A50}
.a .src{display:flex;gap:6px;flex-wrap:wrap;margin-top:10px}.a .src span{font-size:11.5px;background:#F1F5F0;border-radius:99px;padding:3px 9px;color:#55625B}
.askbox{display:flex;align-items:center;gap:10px;background:#fff;border:1.5px solid #12B76A;border-radius:16px;padding:12px 14px;margin-top:18px;box-shadow:0 10px 30px -18px rgba(18,183,106,.6)}
.askbox span.ph{flex:1;color:#9AA49E;font-size:14px}.askbox .go{width:34px;height:34px;border-radius:10px;background:#0B2A1F;color:#C6F36B;display:grid;place-items:center;font-weight:800}
.sug{display:flex;flex-wrap:wrap;gap:8px;margin-top:12px}.sug span{font-size:12.5px;background:#fff;border:1px solid var(--line);border-radius:99px;padding:7px 12px;color:#33413A}
.rpt{display:grid;grid-template-columns:120px 1fr;gap:16px;align-items:center}
.rpt .pv{height:150px;border-radius:10px;border:1px solid var(--line);background:#fff;padding:10px;display:grid;gap:6px;align-content:start;box-shadow:0 8px 20px -16px rgba(0,0,0,.4)}
.rpt .pv i{display:block;height:6px;border-radius:3px;background:#E4ECE6}.rpt .pv .k{display:grid;grid-template-columns:1fr 1fr;gap:4px}.rpt .pv .k i{height:18px;background:#E9F7EF}
.code{font-family:ui-monospace,Menlo,monospace;font-size:12px;background:#0B2A1F;color:#D7F5E3;border-radius:12px;padding:14px 16px;line-height:1.6;white-space:pre;margin-top:10px;overflow:hidden}
.code em{color:#C6F36B;font-style:normal}.code s{color:#7FA894;text-decoration:none}
.steps{counter-reset:s;display:grid;gap:8px;margin-top:10px}.steps div{counter-increment:s;display:flex;gap:10px;font-size:13px;color:#33413A}.steps div:before{content:counter(s);flex:none;width:22px;height:22px;border-radius:50%;background:#E3F7EC;color:#0E8A50;font-weight:700;font-size:12px;display:grid;place-items:center}
.lift{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:12px}.lift div{border:1px solid var(--line);border-radius:12px;padding:12px}.lift small{display:block;font-size:12px;color:var(--muted)}.lift b{display:block;font-size:22px;margin-top:2px}
.ci{position:relative;height:34px;margin-top:14px}.ci .ax{position:absolute;left:0;right:0;top:16px;height:2px;background:#EEF1EC}.ci .zero{position:absolute;left:30%;top:4px;bottom:4px;width:2px;background:#9AA49E}
.ci .rng{position:absolute;top:11px;height:12px;border-radius:99px;background:#A6EBC5}.ci .pt{position:absolute;top:8px;width:18px;height:18px;border-radius:50%;background:#12B76A;border:3px solid #fff;box-shadow:0 0 0 1px #12B76A;margin-left:-9px}
.g .card{margin-top:0}
'''


def rnav(active):
    return '<div class="rnav">' + "".join(f'<span class="{"on" if n == active else ""}">{n}</span>' for n in ("Results", "Prediction models", "Experiments")) + "</div>"


# ---------------- Revenue ----------------
FUN = [("Leads", "2,914", "from the platforms", 100, E), ("Qualified", "1,078", "37%", 37, T), ("Meetings", "486", "45%", 16.7, A),
       ("Attended", "312", "64%", 10.7, S), ("Reservations", "41", "13%", 1.4, SA), ("Sales", "19", "46%", .65, E)]
fun = '<div class="fun">' + "".join(
    f'<div class="st"><small>{n}</small><b>{v}</b><span class="cv">{"" if i == 0 else "→ " + cv}</span><div class="cw"><div class="col" style="height:{max(6, h * 1.6):.0f}px;background:{c}"></div></div></div>'
    for i, (n, v, cv, h, c) in enumerate(FUN)) + "</div>"

MODELS = [("Meta", [42.6, 31.8, 38.4, 37.9], E), ("Google Ads", [24.1, 33.9, 27.5, 28.0], T), ("TikTok", [6.2, 9.8, 8.1, 7.9], A),
          ("LinkedIn", [3.1, 1.6, 2.9, 2.8], S), ("Direct / other", [5.3, 4.2, 4.4, 4.7], "#B8C4BD")]
mrows = [[name_cell(n, "", c)] + [f'<b>{v:.1f}M</b>' if j == 0 else f"{v:.1f}M" for j, v in enumerate(vals)] for n, vals, c in MODELS]

RT = [("Meta", "1.06M", "1,412", "751", "566", "1.9K", "224", "4.7K", "152", "21", "50K", "9", "118K", "42.6M", "40×"),
      ("Google Ads", "812K", "964", "842", "382", "2.1K", "182", "4.5K", "112", "14", "58K", "7", "116K", "24.1M", "30×"),
      ("TikTok", "318K", "396", "803", "84", "3.8K", "51", "6.2K", "31", "4", "80K", "2", "159K", "6.2M", "19×"),
      ("LinkedIn", "220K", "142", "1.5K", "46", "4.8K", "29", "7.6K", "17", "2", "110K", "1", "220K", "3.1M", "14×")]
rt = [[name_cell(r[0], "", PLAT[r[0]])] + [f"<b>{x}</b>" if k in (12, 13) else x for k, x in enumerate(r[1:])] for r in RT]

rev_main = (header("Revenue", "From ad click to signed contract: what the CRM says happened after the lead", fresh() + b2("Prediction models") + b1("Recalculate"))
    + rnav("Results")
    + filters(date="Last 30 days", tags=False, extra='<span class="f">Model: <b>Last touch</b> ⌄</span>')
    + story("Where the money came from", "81.3M EGP in sales this month, and <em>Meta closed 52%</em> of them.",
            [(E, "19 sales from 2.41M EGP of ads: about 127K EGP to win one buyer."), (T, "Google finds more buyers than it closes: 33.9M on first touch."),
             (CO, "TikTok leads qualify less (21%). Worth checking the form questions.")],
            b2("See the sales") + b2("Start a holdout test"), ("“Credit, not proof. A holdout test tells you what the ads really caused.”", "your Gildana analyst"))
    + kpis([("Revenue", "81.3", "M EGP", "+22%", "up", E, wave(10, 5, 1, .3)), ("Sales", "19", "", "+6", "up", T, wave(10, 5, 1, .2, 1)),
            ("Cost to win a buyer", "127", "K EGP", "−9%", "up", A, wave(10, 5, 1, -.2, 2)), ("Return on ad spend", "33.7", "×", "+4.1", "up", S, wave(10, 5, 1, .3, 3))], 4)
    + card("Funnel", fun + '<p class="cs" style="margin-top:14px">Leads are what the platforms report; the steps after come from your CRM, counted when they happened. Attributed means credit for outcomes, not proof the ads caused them.</p>',
           right=legend([("Platforms", E), ("Your CRM", SA)]), style="margin-top:14px")
    + grid("g21",
           card("Sales credited by each model", table([("Platform", ""), ("Last", "num"), ("First", "num"), ("Linear", "num"), ("Position", "num")], mrows),
                sub="Same sales, different rules for who gets the credit."),
           card("Which model should I read?", mini("L", GOOD, "Last touch", "Who closed it. Good for daily buying decisions.")
                + '<div style="height:8px"></div>' + mini("F", INFO, "First touch", "Who found the buyer. Good for awareness budgets.")
                + '<div style="height:8px"></div>' + mini("≈", NEUT, "Linear and position", "Shares the credit. Good for the monthly review.")))
    + card("Cost of each step, by platform", table([("Platform", ""), ("Spend", "num"), ("Leads", "num"), ("CPL", "num"), ("Qualified", "num"), ("CPQL", "num"), ("Meetings", "num"), ("Cost / meeting", "num"),
                                                   ("Attended", "num"), ("Reserv.", "num"), ("Cost / reserv.", "num"), ("Sales", "num"), ("CAC", "num"), ("Revenue", "num"), ("ROAS", "num")], rt),
           sub="All money in EGP · last touch", style="margin-top:14px"))
page("revenue", "Revenue", rev_main, CSS5, "Revenue")

# ---------------- Prediction models ----------------
FEAT = [("Payment plan views (7 d)", 100, E), ("Visit requests on WhatsApp", 86, E), ("Stage reached", 74, T), ("Unit views", 61, T), ("First WhatsApp reply time", 48, A),
        ("Website visits (7 d)", 41, A), ("Budget vs prices", 33, S), ("Missed meetings", 27, CO), ("Marked lost before", 22, CO)]
models_main = (header("Prediction models", "Who is likely to take the next step. Trained every night on your own CRM history.", b2("← Revenue") + b1("Retrain now"))
    + rnav("Prediction models")
    + story("How good is it?", "The top 10% it picks book a visit <em>4.6× more</em> than average.",
            [(E, "Trained on 14,210 people, checked on 3,552 it had never seen."), (SA, "Sales model still learning: only 19 sales so far. Profiles show the stage-based estimate.")],
            note=("“A ranking, not a crystal ball. Use it to choose who to call first.”", "your Gildana analyst"))
    + grid("g3", *[card(n, f'<div class="tline" style="margin-top:10px"><b style="font-size:26px">{auc}</b><small style="color:#66736C">ranking (AUC)</small>{pill(st, tone)}</div>'
                       f'<div class="ck"><span class="y" style="background:{GOOD[0]};color:{GOOD[1]}">✓</span>Trained on {tr}</div><div class="ck"><span class="y" style="background:{INFO[0]};color:{INFO[1]}">↻</span>Checked on {ck}</div>'
                       f'<div class="ck"><span class="y" style="background:#F1F5F0;color:#0B2A1F">↑</span>Top tenth vs the rest: <b style="margin-left:4px">{lift}</b></div>')
                   for n, auc, st, tone, tr, ck, lift in [("Will book a visit · 30 days", "0.84", "In use", GOOD, "14,210 people", "3,552 people", "4.6×"),
                                                         ("Will reserve · 60 days", "0.79", "In use", GOOD, "9,840 people", "2,460 people", "3.9×"),
                                                         ("Will buy · 90 days", "0.71", "Not in use", WARN, "2,104 people", "526 people", "2.8×")]])
    + grid("g2",
           card("What moves the score", hbars([(n, v, c, "") for n, v, c in FEAT]), sub="Will book a visit · red lowers the chance"),
           card("Top tenth vs the rest", table([("Group", ""), ("People", "num"), ("Actually reached it", "num"), ("× average", "num")],
                                              [[name_cell("Top 10%", "the ones to call first", E), "355", "<b>96</b> · 27%", f'<b style="color:#0E8A50">4.6×</b>'],
                                               [name_cell("Next 20%", "", T), "710", "71 · 10%", "1.7×"], [name_cell("Middle 40%", "", A), "1,421", "57 · 4%", "0.7×"],
                                               [name_cell("Bottom 30%", "", "#B8C4BD"), "1,066", "11 · 1%", "0.2×"]]), sub="Checked on 3,552 people it had never seen")))
page("revenue-models", "Revenue", models_main, CSS5, "Prediction models")

# ---------------- Experiments ----------------
exp_main = (header("Incrementality experiments", "Did the ads cause the result, or would those people have come anyway?", b2("← Revenue") + b1("+ Start a holdout"))
    + rnav("Experiments")
    + grid("g21",
           card("Hot leads · Sea View · retargeting", f'''<div class="tline" style="margin-top:6px">{pill("Running · day 24 of 42", INFO)}<small style="color:#66736C">Measure: booked a visit · 10% held out</small></div>
             <div class="lift"><div><small>Advertised to · 1,116 people</small><b>14.2%</b><small>booked a visit</small></div><div><small>Held out · 124 people</small><b>9.7%</b><small>booked a visit</small></div></div>
             <p class="cs" style="margin-top:14px">Difference: <b style="color:#0E8A50">+4.5 points</b> (95% range: −0.8 to +9.8)</p>
             <div class="ci"><div class="ax"></div><div class="zero" style="left:33.3%"></div><div class="rng" style="left:28%;width:70.7%"></div><div class="pt" style="left:63.3%"></div></div>
             <div style="position:relative;height:16px;font-size:11px;color:#9AA49E"><span style="position:absolute;left:0">−5</span><span style="position:absolute;left:33.3%;transform:translateX(-50%)">0</span><span style="position:absolute;left:66.6%;transform:translateX(-50%)">+5</span><span style="position:absolute;right:0">+10 points</span></div>
             <div class="btns"><span class="note3" style="font-size:18px">“Leaning yes, not sure yet. Give it the full 6 weeks.”<span>your Gildana analyst</span></span></div>''',
                right=b2("Stop")),
           card("Start a holdout experiment", '''<div style="display:grid;gap:12px;margin-top:12px"><div class="field"><label>Audience</label><div class="inp">Visited, not reserved · 214 ⌄</div></div>
             <div class="field"><label>Measure</label><div class="inp">Reserved ⌄</div></div><div class="field"><label>Hold out</label><div class="seg"><span>5%</span><span class="on">10%</span><span>20%</span></div></div>
             <div class="field"><label>Name (optional)</label><div class="inp ph">Visited → reserve · June</div></div><div class="btns" style="margin:0"><span class="bt">Start</span></div>
             <p class="cs">Held-out people are removed from the platform copy now and kept out for the whole test. Run it 2–6 weeks for meetings, longer for sales.</p></div>'''))
    + card("Finished", table([("Experiment", ""), ("Measure", ""), ("Advertised to", "num"), ("Held out", "num"), ("Difference (95% range)", "num"), ("Verdict", "")],
                             [[name_cell("Buyers · exclude check", "Meta · 6 weeks · April", E), "Bought", "1.1%", "1.0%", "+0.1 (−0.6 to +0.8)", pill("No real effect", NEUT)],
                              [name_cell("Webinar sign-ups · LinkedIn", "LinkedIn · 4 weeks · March", S), "Meeting", "8.4%", "3.1%", "+5.3 (+1.9 to +8.7)", pill("Ads worked", GOOD)]]), style="margin-top:14px"))
page("revenue-experiments", "Revenue", exp_main, CSS5, "Experiments")

# ---------------- To-do ----------------
TODO = [("€", BAD, "Meta · Sea View · Sunset tour is spending with no leads for 3 days", "4,860 EGP since Friday · 0 leads · frequency 4.1", "Your rule: “Stop spend without leads after 3 days”", b2("Not now") + '<span class="bt">Pause ad set</span>'),
        ("↑", GOOD, "Raise budget of Google · Brand search by 20%", "Cost per lead 410 EGP, half your average. Lost 38% of searches to budget.", "Ready-made tactic: scale the cheap winners", b2("Dismiss") + '<span class="bt">Change budget to 3,600 / day</span>'),
        ("✎", WARN, "2 creatives are tired: refresh them", "8-year plan carousel and Villa walkthrough: CTR down 41% in 14 days", "Creative audit · daily", b2("Dismiss") + '<span class="bt">Open creatives</span>')]
todos = "".join(f'<div class="todo"><span class="ic" style="background:{t[0]};color:{t[1]}">{i}</span><div><b>{h}</b><p>{p}</p><span class="why">Why: {w}</span></div><div class="acts2">{a}</div></div>' for i, t, h, p, w, a in TODO)
FOLLOW = [("OK", "Call Omar K. today", "Back on the 3-bed page twice since the visit", "Hana", "#D7F7C2"), ("YA", "Send contract reminder to Youssef A.", "Reserved 9 days ago, no signature yet", "Ahmed", "#FFE9B8"),
          ("NS", "Answer Nour S. on WhatsApp", "Asked about the payment plan 2 h ago", "Hana", "#DCEBFF")]
fol = "".join(f'<div class="ck"><span class="av" style="background:{c}">{i}</span><span><b style="font-size:13.5px">{h}</b><small style="display:block;color:#66736C;font-size:12px">{s}</small></span><span style="margin-left:auto;font-size:12px;color:#66736C">{o}</span></div>' for i, h, s, o, c in FOLLOW)
todo_main = (header("Today", "Monday, 25 May · what needs you, picked from the daily audit and your rules", b2("Automation rules") + b2("History"))
    + f'''<section class="story2"><div style="display:flex;gap:18px;align-items:center"><div class="ring5"><span>1/3</span></div><div><span class="kick">Good morning</span><h2>2 things left, about <em>10 minutes</em>.</h2>
      <ul><li><i style="background:{E}"></i>Done already: paused TikTok · Chalets (no leads in 4 days), saved 2,100 EGP a day.</li></ul></div></div>
      <div class="note3">“Start with the money leak. The rest can wait till lunch.”<span>your Gildana analyst</span></div></section>'''
    + grid("g21", card("Ad changes", todos, right=pill("3 open", WARN)),
           card("Team follow-ups", fol, right=pill("From the CRM", INFO)))
    + card("Waiting for the client", table([("Request", ""), ("Status", ""), ("Client’s answer", ""), ("Link", "")],
                                          [[name_cell("Sea View · split test · 3 hooks", "sent Sat 18:20", E), pill("Approved", GOOD), "“Go with B and C.”", '<span class="lk" style="margin:0">Launch as approved →</span>'],
                                           [name_cell("Business Parks · mixed audience", "sent Sun 11:05", S), pill("Not yet", NEUT), "—", '<small>Copy link</small>']]),
           sub="They open the link without an account and approve, reject or ask for changes.", style="margin-top:14px")
    + card("Done this week", table([("When", ""), ("Change", ""), ("Account", ""), ("Result", "")],
                                   [["Today 08:40", "Paused TikTok · Chalets", "TikTok · Nile Homes", pill("Saved 2.1K / day", GOOD)],
                                    ["Sat", "Budget +15% · Google · Sea View", "Google Ads · Coast", pill("CPL −8% since", GOOD)],
                                    ["Thu", "New creative · Villa tour v2", "Meta · Coast", pill("Too early", NEUT)]]), style="margin-top:14px"))
page("todo", "Today", todo_main, CSS5, "Today")

# ---------------- Automation rules ----------------
RULES = [("Stop spend without leads", "Ad set spent > 3,000 EGP and 0 leads in 3 days", "Pause the ad set", "All", "Today 08:00", "1", True),
         ("Scale the cheap winners", "CPL < 60% of account average for 5 days", "Budget +20%", "Leads", "Today 08:00", "1", True),
         ("Tired creative", "CTR down > 35% in 14 days, frequency > 3", "Refresh the creative", "All", "Today 08:00", "2", True),
         ("Weekend slowdown", "Saturday and CPL > 1.5× weekday", "Budget −25%", "Leads", "Sat 08:00", "0", False)]
rr = [[name_cell(n, "", E if on else "#B8C4BD"), f"<small style='display:block;color:#33413A;font-size:12.5px'>{w}</small>", f"<b>{s}</b>", st, lr, f"<b>{wt}</b>", f'<span class="tog{"" if on else " off"}" style="display:inline-block;margin:0"></span>'] for n, w, s, st, lr, wt, on in RULES]
TAC = [("Stop the leaks", "Pause anything spending with no leads"), ("Scale the winners", "More budget where leads are cheap"), ("Refresh tired ads", "Flag creatives losing clicks"), ("Protect the weekend", "Spend less when leads cost more")]
rules_main = (header("Automation rules", "Rules check every account after each sync. They suggest; nothing changes until you press the button.", b2("← Today") + b1("Run now"))
    + card("Your rules", table([("Rule", ""), ("When", ""), ("Suggests", ""), ("Stages", ""), ("Last run", ""), ("Waiting", "num"), ("On", "")], rr), style="margin-top:16px")
    + grid("g21",
           card("Ready-made tactics", '<div class="g g2" style="margin-top:10px">' + "".join(f'<div class="opt"><b>{n}</b><small>{d}</small><span class="lk">+ Add</span></div>' for n, d in TAC) + "</div>"),
           card("Your own rule", '''<div style="display:grid;gap:10px;margin-top:12px"><div class="field"><label>When</label><div class="inp">Cost per lead ⌄ &nbsp; ≥ ⌄ &nbsp; 1,200 EGP</div></div>
             <div class="field"><label>For</label><div class="inp">3 days in a row ⌄</div></div><div class="field"><label>Suggest</label><div class="inp">Budget −20% ⌄</div></div>
             <div class="btns" style="margin:0"><span class="bt">Add rule</span></div></div>''')))
page("todo-rules", "Today", rules_main, CSS5 + '.opt{display:block;padding:12px 14px;border:1px solid #E4EBE7;border-radius:12px;background:#fff}.opt b{display:block;font-size:13.5px}.opt small{display:block;color:#667085;font-size:12px;margin-top:3px}', "Automation rules")

# ---------------- Ask AI ----------------
ask_main = (header("Ask", "Ask in plain words, in English or Arabic. Answers come only from your own accounts, CRM and website.", pill("Reads: 8 ad accounts · HubSpot · 3 websites", INFO))
    + '''<div class="chat2">
      <div class="q">Why did leads cost more last week?</div>
      <div class="a"><h4>Mostly <em>one ad set</em>: Meta · Sea View · Sunset tour.</h4>
        <p style="margin-top:8px">Cost per lead went from <b>742</b> to <b>891 EGP</b> (+20%). Three things, biggest first:</p>
        <ol style="margin:8px 0 0 18px;display:grid;gap:4px"><li><b>Sunset tour</b> spent 4,860 EGP from Friday with no leads. Its form broke after an edit.</li>
        <li><b>The 8-year plan carousel</b> got tired: clicks down 41% in two weeks.</li><li><b>Eid weekend</b>: every platform was 10–15% dearer, as last year.</li></ol>
        <div class="card" style="margin-top:12px;padding:12px 14px;box-shadow:none">''' + lines(14, [(E, wave(14, 760, 40, 10), False), ("#B8C4BD", wave(14, 740, 25, 0, 1), True)], height=110, labels=("12 May", "18 May", "25 May")) + '''</div>
        <div class="btns"><span class="bt">Pause Sunset tour</span><span class="bt gh">Open the carousel</span><span class="bt gh">Show the numbers</span></div>
        <div class="src"><span>Meta · Nile Homes Coast</span><span>Spend · 12–25 May</span><span>Creatives</span></div></div>
      <div class="q">مين أكتر حد محتمل يشتري الأسبوع ده؟</div>
      <div class="a" dir="rtl" style="text-align:right"><h4 style="font-family:Inter,sans-serif;font-size:18px;font-weight:700">عمر ك. · 64% فرصة يشتري خلال 30 يوم</h4>
        <p style="margin-top:6px">زار الشقة 3 غرف مرتين بعد المعاينة، وسأل على الدور الأرضي على واتساب. بعده مريم ح. بنسبة 51%، ويوسف أ. بنسبة 48%.</p>
        <div class="src" style="justify-content:flex-end"><span>HubSpot</span><span>Website · Sea View</span><span>WhatsApp</span></div></div>
    </div>
    <div class="askbox"><span style="color:#12B76A;font-size:18px">✦</span><span class="ph">Ask anything about your ads, leads or websites…</span><span class="go">→</span></div>
    <div class="sug"><span>Which campaign should get more budget?</span><span>Compare this month with April</span><span>Who visited the site but never called?</span><span>Write a client summary for May</span></div>''')
page("ask", None, ask_main, CSS5 + ".a ol li{font-size:13.5px}", "Ask")

# ---------------- Reports ----------------
LINKS = [("May performance · Nile Homes", "Nile Homes Coast · all platforms · 1–31 May", "password", "Never", "38 opens"),
         ("Sea View · weekly", "Rolling: last 7 days · Meta + Google", "—", "30 days", "12 opens"),
         ("Business Parks · LinkedIn test", "Single campaign · LinkedIn", "password", "14 days", "3 opens")]
lr = [[f'<div class="rpt" style="grid-template-columns:52px 1fr"><div class="pv" style="height:60px;padding:6px;gap:3px"><i></i><div class="k"><i style="height:10px"></i><i style="height:10px"></i></div><i></i></div><div>{name_cell(n, s)}</div></div>',
       pill("🔒 password", NEUT) if pw != "—" else pill("Open link", INFO), ex, o, '<span class="lk" style="margin:0">Open</span> &nbsp; <small style="display:inline;color:#B4432F">Revoke</small>'] for n, s, pw, ex, o in LINKS]
rep_main = (header("Reports", "A live, read-only link for your client. Always the latest numbers, ready to print as PDF.", "")
    + grid("g12",
           card("Build a report", '''<div style="display:grid;gap:11px;margin-top:12px"><div class="field"><label>Title</label><div class="inp">May performance · Nile Homes</div></div>
             <div class="field"><label>Company</label><div class="inp">Nile Homes Coast ⌄</div></div><div class="field"><label>Platform</label><div class="inp">All platforms ⌄</div></div>
             <div class="field"><label>Single campaign (optional)</label><div class="inp ph">—</div></div>
             <div class="field"><label>Dates</label><div class="seg"><span class="on">Fixed: 1–31 May</span><span>Rolling: last 30 days</span></div></div>
             <div class="g g2" style="margin:0"><div class="field"><label>Password (optional)</label><div class="inp">••••••</div></div><div class="field"><label>Expires after (days)</label><div class="inp">0 = never</div></div></div>
             <div class="btns" style="margin:0"><span class="bt">Create live link</span></div></div>'''),
           card("What your client sees", f'''<div class="rpt" style="grid-template-columns:1fr;margin-top:12px"><div style="border:1px solid var(--line);border-radius:14px;padding:18px;background:#FBFCFA">
             <div class="tline"><b style="font-size:13px">Nile Homes Coast</b>{pill("May 2026", NEUT)}<span style="margin-left:auto;font-size:11px;color:#9AA49E">Prepared by Gildana · Download PDF</span></div>
             <h2 style="font-family:Instrument Serif,serif;font-weight:400;font-size:28px;margin-top:8px">2,914 leads, <em style="color:#0E8A50">19 sales</em>, 81.3M EGP.</h2>'''
                + kpis([("Spend", "2.41", "M EGP", "+4%", "flat", E, wave(8, 5, 1, .2)), ("Leads", "2,914", "", "+18%", "up", T, wave(8, 5, 1, .3, 1)),
                        ("Cost per lead", "827", "EGP", "−6%", "up", A, wave(8, 5, 1, -.2, 2)), ("Sales", "19", "", "+6", "up", S, wave(8, 5, 1, .3, 3))], 4)
                + stacked(31, [(PLAT[p], wave(31, b, b * .2, 0, k)) for k, (p, b) in enumerate([("Meta", 34), ("Google Ads", 26), ("TikTok", 10), ("LinkedIn", 7)])], height=120, labels=("1 May", "15 May", "31 May"))
                + '<p class="cs" style="margin-top:10px">Read-only. No account needed. Numbers update after every sync.</p></div></div>'))
    + card("Live links", table([("Report", ""), ("Access", ""), ("Expires", ""), ("Opened", "num"), ("", "num")], lr), style="margin-top:14px"))
page("reports", "Reports", rep_main, CSS5, "Reports")

# ---------------- Leads sync ----------------
DEST = [("HubSpot · Nile Homes", "Nile Homes Coast", "api.hubapi.com/…/leads", "2,412", ("Working", GOOD), True), ("Google Sheet · Sales team", "All companies", "script.google.com/…/exec", "2,914", ("Working", GOOD), True),
        ("Zapier · Business Parks", "Nile Business Parks", "hooks.zapier.com/…/catch", "96", ("Retrying · 502 at 10:12", WARN), True), ("Old CRM", "Nile Homes City", "crm.example.com/hook", "1,180", ("Paused", NEUT), False)]
dr = [[name_cell(n, "", E if on else "#B8C4BD"), c, f'<small style="font-family:ui-monospace,monospace;color:#55625B">{u}</small>', f"<b>{s}</b>", pill(*st), "Resume" if not on else '<small style="color:#B4432F">Delete</small>'] for n, c, u, s, st, on in DEST]
leads_main = (header("Leads sync", "Every new lead from Meta, TikTok, Google and LinkedIn forms, sent to your CRM or sheet within a minute", b2("← Companies"), badges=pill("2,914 leads sent in May", GOOD))
    + card("Destinations", table([("Destination", ""), ("Leads of", ""), ("Sends to", ""), ("Sent", "num"), ("Status", ""), ("", "")], dr), style="margin-top:16px")
    + grid("g2",
           card("Add a destination", '''<div style="display:grid;gap:11px;margin-top:12px"><div class="field"><label>Name</label><div class="inp ph">e.g. Zoho · sales</div></div>
             <div class="field"><label>Leads of</label><div class="inp">All companies ⌄</div></div><div class="field"><label>Webhook address</label><div class="inp ph">https://…</div></div>
             <div class="btns" style="margin:0"><span class="bt">Add and send a test lead</span></div>
             <p class="cs">One request per lead (JSON, POST), only for leads after the destination is added. If it is down we retry after 2, 10, 30 and 120 minutes.</p>
             <div class="pills"><span>Zapier</span><span>Make</span><span>HubSpot</span><span>Zoho</span><span>Odoo</span><span>Any webhook</span></div></div>'''),
           card("What is sent", '<div class="code"><s>{</s>\n  <em>"name"</em>: "Omar K.",\n  <em>"phone"</em>: "+2010••••418",\n  <em>"platform"</em>: "meta",\n  <em>"form"</em>: "Sea View · 3-bed",\n  <em>"campaign"</em>: "Sunset tour",\n  <em>"answers"</em>: { "budget": "8-10M" },\n  <em>"created_at"</em>: "2026-05-25T09:12"\n<s>}</s></div>'
                + '<h3 style="font-size:13.5px;margin-top:14px">Into a Google Sheet</h3><div class="steps"><div>Open the sheet → Extensions → Apps Script, paste our script.</div><div>Deploy → Web app → Execute as me, anyone can access.</div><div>Copy the address ending in /exec and add it on the left.</div></div>')))
page("leads-sync", "Companies", leads_main, CSS5, "Leads sync")
print("ok")
