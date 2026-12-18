"""Batch 6: setup pages and Gildana admin pages."""
from kit import *

CSS6 = '''
.g .card{margin-top:0}
.opt{display:block;padding:12px 14px;border:1px solid #E4EBE7;border-radius:12px;background:#fff}.opt b{display:block;font-size:13.5px;font-weight:600}.opt small{display:block;color:#667085;font-size:12px;margin-top:3px}.opt.on{border-color:#12B76A;background:#ECFDF3;box-shadow:0 0 0 2px #A6EBC5}
.plat{display:flex;gap:12px;align-items:center;border:1px solid var(--line);border-radius:14px;padding:14px;background:#fff}
.plat .lg{width:40px;height:40px;border-radius:12px;display:grid;place-items:center;color:#fff;font-weight:800;font-size:16px;flex:none}
.plat b{display:block;font-size:14px;color:#0B2A1F}.plat small{display:block;font-size:12px;color:var(--muted);margin-top:2px}.plat .r{margin-left:auto;display:flex;gap:6px;align-items:center}
.lgn{border:1px solid var(--line);border-radius:16px;background:#fff;margin-top:14px;overflow:hidden}
.lgn .hd{display:flex;align-items:center;gap:12px;padding:14px 16px;background:#FAFBF8;border-bottom:1px solid var(--line)}
.lgn .hd .lg{width:34px;height:34px;border-radius:10px;display:grid;place-items:center;color:#fff;font-weight:800}
.lgn .hd b{font-size:14px}.lgn .hd small{display:block;font-size:12px;color:var(--muted)}.lgn .hd .r{margin-left:auto;display:flex;gap:6px}
.lgn .t2{margin:0}.lgn .t2 td:first-child,.lgn .t2 th:first-child{padding-left:16px}
.cb{display:inline-block;width:16px;height:16px;border-radius:5px;border:1.5px solid #C9D3CC;vertical-align:middle}.cb.on{background:#12B76A;border-color:#12B76A;position:relative}.cb.on:after{content:"✓";color:#fff;font-size:11px;position:absolute;left:2px;top:-2px;font-weight:800}
.bulk{display:flex;align-items:center;gap:10px;background:#0B2A1F;color:#fff;border-radius:12px;padding:10px 14px;font-size:13px;margin:12px 16px}.bulk .bt{background:#C6F36B;color:#0B2A1F}.bulk .bt.gh{background:transparent;color:#fff;border:1px solid #2E5544}
.co{border:1px solid var(--line);border-radius:16px;background:#fff;padding:16px}
.co .hd{display:flex;align-items:center;gap:12px}.co .lg{width:42px;height:42px;border-radius:12px;display:grid;place-items:center;font-weight:800;font-size:16px}
.co .hd b{font-size:15px;display:block}.co .hd small{font-size:12px;color:var(--muted)}
.co .ac{display:flex;flex-wrap:wrap;gap:6px;margin-top:12px}.co .ac span{font-size:12px;border-radius:99px;padding:4px 10px;background:#F1F5F0;color:#33413A;display:flex;gap:6px;align-items:center}.co .ac i{width:7px;height:7px;border-radius:50%}
.co .ft{display:flex;gap:16px;margin-top:14px;padding-top:12px;border-top:1px solid #F0F2EE;font-size:12.5px;color:var(--muted)}.co .ft b{color:#0B2A1F}
.role{font-size:11.5px;font-weight:600;border-radius:99px;padding:3px 9px}
.set{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin-top:16px}
.set .mini2{flex-direction:column;gap:10px}
.wz{display:grid;grid-template-columns:260px 1fr;gap:18px;margin-top:16px}
.wsteps{display:grid;gap:4px;align-content:start}.wsteps div{display:flex;gap:10px;align-items:center;padding:10px 12px;border-radius:12px;font-size:13.5px;color:var(--muted)}
.wsteps div span{width:24px;height:24px;border-radius:50%;display:grid;place-items:center;font-size:12px;font-weight:700;background:#EEF1EE;color:#55625B;flex:none}
.wsteps div.done span{background:#12B76A;color:#fff}.wsteps div.on{background:#fff;border:1px solid var(--line);color:#0B2A1F;font-weight:600}.wsteps div.on span{background:#0B2A1F;color:#C6F36B}
.wel{text-align:center;max-width:760px;margin:26px auto 0}.wel h1{font-family:"Instrument Serif",serif;font-weight:400;font-size:44px;line-height:1.05}.wel h1 em{color:#0E8A50}.wel p{color:var(--muted);font-size:15px;margin-top:8px}
.ws{display:grid;gap:14px;max-width:860px;margin:22px auto 0}
.ws .card{display:grid;grid-template-columns:44px 1fr;gap:16px}.ws .n{width:44px;height:44px;border-radius:14px;display:grid;place-items:center;font-weight:800;font-size:17px}
.hl{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin-top:16px}
.hl .card{padding:14px}.hl b{font-size:22px;display:block;margin-top:4px}.hl small{font-size:12px;color:var(--muted)}
.adm{display:inline-flex;align-items:center;gap:6px;font-size:11.5px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:#0B2A1F;background:#C6F36B;border-radius:99px;padding:3px 10px}
.anav{display:flex;flex-direction:row;gap:2px;border-bottom:1px solid var(--line);margin-top:14px}.anav span{font-size:13.5px;color:var(--muted);padding:10px 12px;border-bottom:2px solid transparent;white-space:nowrap;display:flex;gap:6px;align-items:center}.anav span.on{color:#0B2A1F;font-weight:600;border-color:#12B76A}
.anav em{font-style:normal;font-size:11px;font-weight:700;background:#FDF2DC;color:#9A6A0C;border-radius:99px;padding:1px 7px}
.prev{border:1px solid var(--line);border-radius:16px;background:#fff;overflow:hidden}
.prev .im{height:210px;background:linear-gradient(160deg,#0B2A1F,#12B76A 70%,#C6F36B);position:relative}
.prev .im b{position:absolute;left:16px;bottom:16px;color:#fff;font-family:"Instrument Serif",serif;font-weight:400;font-size:28px;line-height:1.05}
.prev .tx{padding:12px 14px;font-size:12.5px;color:#33413A}.prev .cta{display:flex;justify-content:space-between;align-items:center;padding:10px 14px;border-top:1px solid #F0F2EE;font-size:12.5px}
'''

PL = [("Meta", "f", E), ("Google Ads", "G", T), ("TikTok", "♪", "#0B2A1F"), ("LinkedIn", "in", S), ("Snapchat", "👻", L), ("DV360", "DV", SA)]
LG = {n: (s, c) for n, s, c in PL}


def anav(active):
    tabs = [("Clients", ""), ("Join requests", "3"), ("Access requests", "2"), ("Sync health", ""), ("Platforms", ""), ("Gildana team", "")]
    return '<div class="anav">' + "".join(f'<span class="{"on" if n == active else ""}">{n}{f"<em>{c}</em>" if c else ""}</span>' for n, c in tabs) + "</div>"


def admin_badge():
    return '<span class="adm">Gildana admin</span>'


# ---------------- Ad accounts ----------------
def login(plat, who, accts, right):
    s, c = LG[plat]
    rows = [[f'<span class="cb{" on" if on else ""}"></span>', name_cell(n, i), co, st, f"<b>{sp}</b>", f'<small style="color:#66736C">{sy}</small>'] for on, n, i, co, st, sp, sy in accts]
    return (f'<div class="lgn"><div class="hd"><span class="lg" style="background:{c}">{s}</span><div><b>{plat} · {who}</b><small>{len(accts)} ad accounts · connected 14 Mar</small></div><div class="r">{right}</div></div>'
            + table([("", ""), ("Ad account", ""), ("Company", ""), ("Status", ""), ("Spend 30 d", "num"), ("Last sync", "")], rows) + "</div>")


conn_main = (header("Ad accounts", "Log in once per platform and tick the accounts to include. No API keys.", fresh() + b1("↻ Sync all accounts"))
    + '<div class="g g3" style="margin-top:16px">' + "".join(
        f'<div class="plat"><span class="lg" style="background:{c}">{s}</span><div><b>{n}</b><small>{st}</small></div><div class="r">{btn}</div></div>'
        for n, s, c, st, btn in [("Meta", "f", E, "1 login · 3 accounts", '<span class="bt gh">+ Login</span>'), ("Google Ads", "G", T, "1 login · 2 accounts", '<span class="bt gh">+ Login</span>'),
                                 ("TikTok", "♪", "#0B2A1F", "1 login · 1 account", '<span class="bt gh">+ Login</span>'), ("LinkedIn", "in", S, "1 login · 1 account", '<span class="bt gh">+ Login</span>'),
                                 ("Snapchat", "👻", L, "Not connected", '<span class="bt">Connect</span>'), ("DV360", "DV", SA, "Via Gildana · 1 account", pill("via Gildana", INFO))]) + "</div>"
    + '<div class="mini2" style="margin-top:14px;background:#F6FBF3"><span class="mk" style="background:#E3F7EC;color:#0E8A50">↗</span><div><b>Rather not log in? Share access with Gildana instead</b><p>Add Gildana as a partner in your Business Manager. We see the account and an admin approves it here.</p></div></div>'
    + login("Meta", "marketing@nilehomes.eg", [(True, "Nile Homes · Coast", "act_2049…118", "Nile Homes Coast", pill("Syncing", GOOD), "1.06M", "12 min ago"),
                                                  (True, "Nile Homes · City", "act_2049…304", "Nile Homes City", pill("Syncing", GOOD), "212K", "12 min ago"),
                                                  (False, "Old brand test", "act_1187…552", "<small style='color:#9AA49E'>Unassigned</small>", pill("Disabled", NEUT), "—", "—")],
            '<span class="bt gh">Choose accounts</span><span class="bt gh" style="color:#B4432F">Remove login</span>')
    .replace('<table class="t2">', '<div class="bulk"><b>2 ticked</b><span style="opacity:.7">With ticked accounts:</span><span class="bt">Assign to company ⌄</span><span class="bt gh">Sync now</span><span class="bt gh">Disable</span></div><table class="t2">', 1)
    + login("Google Ads", "ads@nilehomes.eg", [(False, "Nile Homes · Search", "412-118-2049", "Nile Homes Coast", pill("Syncing", GOOD), "812K", "12 min ago"),
                                               (False, "Business Parks", "412-118-7730", "Nile Business Parks", pill("Needs login again", WARN), "—", "3 days ago")],
            '<span class="bt">Log in again</span>'))
page("connections", "Ad accounts", conn_main, CSS6, "Ad accounts")

# ---------------- Choose accounts ----------------
CH = [(True, "Nile Homes · Coast", "act_2049…118 · EGP", "Active · spent 1.06M in 30 d"), (True, "Nile Homes · City", "act_2049…304 · EGP", "Active · spent 212K in 30 d"),
      (False, "Old brand test", "act_1187…552 · USD", "No spend in 90 days"), (False, "Agency sandbox", "act_9930…021 · USD", "No spend ever")]
choose_main = (header("Choose ad accounts", "Meta · marketing@nilehomes.eg · tick the accounts to include", b2("← Ad accounts"), crumb="<span>Ad accounts</span> / <b>Choose</b>")
    + grid("g21",
           card("This login can see 4 ad accounts", "".join(f'<div class="ck" style="padding:13px 0"><span class="cb{" on" if on else ""}"></span><span style="flex:1"><b style="font-size:13.5px">{n}</b><small style="display:block;color:#66736C;font-size:12px">{i}</small></span><small style="color:#66736C">{s}</small></div>' for on, n, i, s in CH)
                + '<div class="btns"><span class="bt">Include 2 accounts</span><span class="bt gh">Tick all</span></div>', right=pill("2 ticked", GOOD)),
           card("What happens next", '<div class="steps" style="counter-reset:s;display:grid;gap:10px;margin-top:12px">'
                + "".join(f'<div style="display:flex;gap:10px;font-size:13px"><span class="av" style="width:24px;height:24px;font-size:11px;background:#E3F7EC;color:#0E8A50">{i}</span>{t}</div>' for i, t in enumerate(["The last 30 days sync first, in about 5 minutes.", "Older history follows in the background.", "Put each account in a company, now or later."], 1))
                + '</div><div class="note3" style="margin-top:16px;font-size:19px">“Leave out sandboxes and old tests. They only add noise.”<span>your Gildana analyst</span></div>')))
page("connections-choose", "Ad accounts", choose_main, CSS6, "Choose accounts")

# ---------------- API key connection ----------------
key_main = (header("Connect DV360 with a key", "For platforms without a login button. The key is stored encrypted and never shown again.", b2("← Ad accounts"), crumb="<span>Ad accounts</span> / <b>DV360</b>")
    + grid("g21",
           card("Service account", '''<div style="display:grid;gap:12px;margin-top:12px"><div class="field"><label>Partner ID</label><div class="inp">1184 220</div></div>
             <div class="field"><label>Service account key (JSON)</label><div class="inp" style="height:120px;font-family:ui-monospace,monospace;font-size:12px;color:#9AA49E">{ "type": "service_account", … }</div></div>
             <div class="btns" style="margin:0"><span class="bt">Test and save</span><span class="bt gh">Cancel</span></div></div>'''),
           card("Where do I find it?", '<div class="ck"><span class="y" style="background:#E3F7EC;color:#0E8A50">1</span>Google Cloud → IAM → Service accounts</div><div class="ck"><span class="y" style="background:#E3F7EC;color:#0E8A50">2</span>Create a key → JSON</div>'
                + '<div class="ck"><span class="y" style="background:#E3F7EC;color:#0E8A50">3</span>In DV360, add its email as a Read only user</div>'
                + mini("✓", GOOD, "Easier: let Gildana connect it", "We already have a DV360 login. Ask your account manager.")
                .replace('class="mini2"', 'class="mini2" style="margin-top:14px"'))))
page("connections-api-key", "Ad accounts", key_main, CSS6, "Connect with a key")

# ---------------- Companies ----------------
COS = [("NH", "Nile Homes Coast", "Real estate", "#D7F7C2", [("Meta · Coast", E), ("Google · Search", T), ("TikTok", A)], "Sea View, Coast Chalets", "1.84M", "2 destinations"),
       ("NC", "Nile Homes City", "Real estate", "#DCEBFF", [("Meta · City", E), ("Google · City", T)], "Nile Homes City", "352K", "1 destination"),
       ("NB", "Nile Business Parks", "Commercial", "#FFE9B8", [("LinkedIn", S), ("Google · Business Parks", T)], "Business Parks", "220K", "1 destination")]
cos = "".join(f'''<div class="co"><div class="hd"><span class="lg" style="background:{c}">{i}</span><div><b>{n}</b><small>{ind}</small></div><span class="lk" style="margin:0 0 0 auto">View dashboard →</span></div>
  <div class="ac">{"".join(f'<span><i style="background:{cc}"></i>{a}</span>' for a, cc in acc)}</div>
  <div class="ft"><span>Websites: <b>{web}</b></span><span>Spend 30 d: <b>{sp} EGP</b></span><span>Leads sync: <b>{ls}</b></span></div></div>''' for i, n, ind, c, acc, web, sp, ls in COS)
comp_main = (header("Companies", "Your brands. Ad accounts and websites belong to a company, so every page can filter by it.", b2("Leads sync"))
    + grid("g21", '<div style="display:grid;gap:14px">' + cos + "</div>",
           card("Add a company", '''<div style="display:grid;gap:12px;margin-top:12px"><div class="field"><label>Name</label><div class="inp ph">New company name</div></div>
             <div class="field"><label>Industry</label><div class="inp">Real estate ⌄</div></div><div class="btns" style="margin:0"><span class="bt">Add company</span></div>
             <p class="cs">1 ad account is still <b>Unassigned</b>. It shows on its own in reports until you put it in a company.</p></div>''')))
page("companies", "Companies", comp_main, CSS6, "Companies")

# ---------------- Team ----------------
ROLE = {"Owner": ("#0B2A1F", "#C6F36B"), "Admin": GOOD, "Editor": INFO, "Viewer": NEUT, "Client": WARN}
TEAM = [("MT", "Marketing team", "marketing@nilehomes.eg", "Owner", "All companies", "Now", "#D7F7C2"), ("HA", "Hana A.", "h•••@nilehomes.eg", "Editor", "All companies", "12 min ago", "#DCEBFF"),
        ("AM", "Ahmed M.", "a•••@nilehomes.eg", "Editor", "Nile Homes Coast", "Yesterday", "#FFE9B8"), ("SR", "Sales director", "s•••@nilehomes.eg", "Viewer", "All companies", "3 days ago", "#FCE1DA"),
        ("GA", "Gildana · account manager", "via Gildana", "Admin", "All companies", "1 h ago", "#E3F7EC")]
tr = [[f'<span class="av" style="background:{c};margin-right:10px;vertical-align:middle">{i}</span><span style="display:inline-block;vertical-align:middle"><b style="display:block;font-size:13.5px">{n}</b><small>{e}</small></span>',
       f'<span class="role" style="background:{ROLE[r][0]};color:{ROLE[r][1]}">{r}</span>', co, f'<small style="color:#66736C">{l}</small>', '<small style="color:#66736C">Change ⌄</small>'] for i, n, e, r, co, l, c in TEAM]
team_main = (header("Team", "Who can see and change what. Limit anyone to some companies.", b1("+ Invite"))
    + grid("g21", card("5 people", table([("Person", ""), ("Role", ""), ("Can see", ""), ("Last active", ""), ("", "num")], tr)),
           card("Roles in plain words", "".join(f'<div class="ck"><span class="role" style="background:{ROLE[r][0]};color:{ROLE[r][1]};min-width:58px;text-align:center">{r}</span><span>{d}</span></div>'
                                              for r, d in [("Owner", "Everything, billing and deleting the workspace"), ("Admin", "Everything except billing"), ("Editor", "Change ads, audiences and rules"),
                                                           ("Viewer", "See every page, change nothing"), ("Client", "Reports and approvals only")]))))
page("team", "Team", team_main, CSS6, "Team")

# ---------------- Settings ----------------
set_main = (header("Workspace settings", "Nile Homes · one workspace for all your brands", "")
    + '<div class="set">' + "".join(mini(i, t, h, p, l) for i, t, h, p, l in [("👥", GOOD, "Team", "Add people, change roles, limit them to some companies.", "Open team"),
                                                                              ("⚡", INFO, "Ad accounts", "Connect platforms and put accounts in companies.", "Open ad accounts"),
                                                                              ("{ }", WARN, "API keys", "Let your CRM, WhatsApp provider or back-end send and read customer data.", "Manage keys"),
                                                                              ("☺", NEUT, "My account", "Your own name, language and password.", "Open account")]) + "</div>"
    + grid("g2",
           card("Workspace", '''<div style="display:grid;gap:12px;margin-top:12px"><div class="field"><label>Workspace name</label><div class="inp">Nile Homes</div></div>
             <div class="g g2" style="margin:0"><div class="field"><label>Reporting currency</label><div class="inp">EGP · Egyptian pound ⌄</div></div><div class="field"><label>Time zone</label><div class="inp">Africa/Cairo ⌄</div></div></div>
             <div class="field"><label>Week starts on</label><div class="seg"><span class="on">Saturday</span><span>Sunday</span><span>Monday</span></div></div><div class="btns" style="margin:0"><span class="bt">Save</span></div></div>'''),
           card("Notifications", "".join(f'<div class="ck">{t}<span class="tog{"" if on else " off"}"></span></div>' for t, on in [("Daily “Today” email at 9:00", True), ("Money leak alerts right away", True),
                                                                                                                                  ("Weekly summary for the client", True), ("Every new lead (WhatsApp)", False)]))))
page("settings", "Settings", set_main, CSS6, "Settings")

# ---------------- API keys ----------------
KEYS = [("HubSpot sync", "sk_live_…4f2a", "Customers: write · Leads: read", "2 min ago", "14 Mar", True), ("WhatsApp provider", "sk_live_…91c0", "Messages: write", "Today 09:12", "2 Apr", True),
        ("Website back-end", "sk_live_…a77e", "Events: write", "Yesterday", "20 Apr", True), ("Old CRM", "sk_live_…0b13", "Customers: write", "60 days ago", "4 Jan", False)]
kr = [[name_cell(n, "", E if on else "#B8C4BD"), f'<small style="font-family:ui-monospace,monospace;color:#33413A;font-size:12px">{k}</small>', f"<small style='color:#33413A;font-size:12.5px'>{p}</small>", lu, c,
       '<small style="color:#B4432F">Revoke</small>' if on else pill("revoked", NEUT)] for n, k, p, lu, c, on in KEYS]
api_main = (header("API keys", "Let your CRM, WhatsApp provider or website back-end send and read customer data", b2("← Settings") + b2("API documentation"))
    + card("Keys", table([("Name", ""), ("Key", ""), ("Permissions", ""), ("Last used", ""), ("Created", ""), ("", "num")], kr), style="margin-top:16px")
    + grid("g2",
           card("Create a key", '''<div style="display:grid;gap:12px;margin-top:12px"><div class="field"><label>Name</label><div class="inp ph">e.g. Zoho sync</div></div>
             <div class="field"><label>Permissions</label><div class="pills"><span class="on">Customers: write</span><span>Customers: read</span><span>Events: write</span><span>Messages: write</span><span>Leads: read</span></div></div>
             <div class="btns" style="margin:0"><span class="bt">Create key</span></div><p class="cs">You see the key once. Keep it on your server, never in a website or app.</p></div>'''),
           card("Send a customer", '<div class="code" style="font-family:ui-monospace,monospace;font-size:12px;background:#0B2A1F;color:#D7F5E3;border-radius:12px;padding:14px 16px;line-height:1.6;white-space:pre;margin-top:10px">'
                'POST /api/v1/customers\nAuthorization: Bearer sk_live_…\n\n{\n  "crm_id": "NH-20931",\n  "phone": "+2010••••418",\n  "stage": "visited",\n  "project": "Sea View"\n}</div>')))
page("settings-api", "Settings", api_main, CSS6, "API keys")

# ---------------- My account ----------------
acc_main = (header("My account", "Your own name, language and password", "")
    + grid("g2",
           card("Profile", '''<div style="display:flex;gap:14px;align-items:center;margin-top:12px"><span class="av" style="width:56px;height:56px;font-size:20px;background:#D7F7C2">M</span><div><b>Marketing team</b><small style="display:block;color:#66736C">marketing@nilehomes.eg · Owner</small></div></div>
             <div style="display:grid;gap:12px;margin-top:16px"><div class="field"><label>Name</label><div class="inp">Marketing team</div></div>
             <div class="field"><label>Language</label><div class="seg"><span class="on">English</span><span>العربية</span></div></div><div class="btns" style="margin:0"><span class="bt">Save</span></div></div>'''),
           card("Change password", '''<div style="display:grid;gap:12px;margin-top:12px"><div class="field"><label>Current password</label><div class="inp">••••••••</div></div>
             <div class="field"><label>New password</label><div class="inp ph">At least 10 characters</div></div><div class="field"><label>Repeat it</label><div class="inp ph"></div></div>
             <div class="btns" style="margin:0"><span class="bt">Change password</span></div></div>''')))
page("account", "Settings", acc_main, CSS6, "My account")

# ---------------- Welcome ----------------
wel_main = ('''<div class="wel"><span class="kick">Welcome to Signalytics</span><h1>Three quick steps, then your <em>first insight</em>.</h1>
  <p>You never need API keys. Just log in to the ad platforms you use.</p></div><div class="ws">'''
    + card("", f'''<span class="n" style="background:#12B76A;color:#fff">✓</span><div><h3>Add the brands you manage</h3><p class="cs">Done: Nile Homes Coast, Nile Homes City, Nile Business Parks</p>
      <div class="pills" style="margin-top:10px"><span class="on">Nile Homes Coast</span><span class="on">Nile Homes City</span><span class="on">Nile Business Parks</span><span>+ Add</span></div></div>''')
    + card("", '<span class="n" style="background:#0B2A1F;color:#C6F36B">2</span><div><h3>Connect your ad accounts</h3><p class="cs">Click a platform, log in, and tick the accounts to include. You can connect several logins per platform.</p><div class="g g3" style="margin-top:12px">'
           + "".join(f'<div class="plat" style="padding:10px"><span class="lg" style="background:{c};width:32px;height:32px;font-size:13px">{s}</span><div><b style="font-size:13px">{n}</b><small>{st}</small></div></div>'
                     for n, s, c, st in [("Meta", "f", E, "✓ 3 accounts"), ("Google Ads", "G", T, "✓ 2 accounts"), ("TikTok", "♪", "#0B2A1F", "Log in"), ("LinkedIn", "in", S, "Log in"), ("Snapchat", "👻", L, "Log in"), ("DV360", "DV", SA, "Via Gildana")])
           + '</div><p class="cs" style="margin-top:10px"><span class="lk" style="margin:0">Prefer not to log in? Share access with Gildana instead →</span></p></div>')
    + card("", '''<span class="n" style="background:#EEF1EE;color:#55625B">3</span><div><h3>Put ad accounts in companies <small style="color:#9AA49E;font-weight:400">(optional)</small></h3>
      <p class="cs">Every connected account is already syncing. Accounts without a company show as “Unassigned” in reports.</p>
      <div style="display:grid;grid-template-columns:1fr 1fr auto;gap:8px;margin-top:10px"><div class="inp">Meta · Nile Homes · Coast</div><div class="inp">Nile Homes Coast ⌄</div><span class="bt" style="align-self:center">Add</span></div></div>''')
    + '<div style="display:flex;justify-content:space-between;align-items:center;margin-top:4px"><span class="note3" style="font-size:19px">“First numbers land in about 5 minutes. Grab a coffee.”<span>your Gildana analyst</span></span>'
    + b1("Go to my dashboard →") + "</div></div>")
page("welcome", "Overview", wel_main, CSS6, "Get started")

# ---------------- New campaign ----------------
OBJ = [("Leads · instant form", "People fill a form inside Facebook / Instagram", True), ("Messages · WhatsApp", "People start a WhatsApp chat with you", False),
       ("Leads · on your website", "People fill a form on your site (needs a pixel)", False), ("Traffic · website visits", "Send people to a page of your site", False),
       ("Awareness · reach", "Show the ads to as many people as possible", False), ("Engagement · video views", "People watch your video", False)]
newc_main = (header("New campaign", "Meta · Nile Homes · Coast · created paused, so nothing spends until you switch it on", b2("← Campaigns") + b2("Save draft"), crumb="<span>Campaigns</span> / <b>New</b>")
    + '<div class="wz"><div class="wsteps">' + "".join(f'<div class="{c}"><span>{"✓" if c == "done" else i}</span>{n}</div>' for i, (n, c) in enumerate([("Goal", "done"), ("Audience", "on"), ("Budget and dates", ""), ("Ad", ""), ("Check and send", "")], 1))
    + '<p class="note3" style="margin-top:14px;font-size:18px">“Leads usually cost 15% less with Advantage+ placements.”<span>your Gildana analyst</span></p></div>'
    + '<div>' + card("Goal: what should people do?", '<div class="g g3" style="margin-top:10px">' + "".join(f'<div class="opt{" on" if on else ""}"><b>{n}</b><small>{d}</small></div>' for n, d, on in OBJ) + "</div>")
    + grid("g21",
           card("Audience", '''<div style="display:grid;gap:12px;margin-top:12px"><div class="field"><label>Where</label><div class="pills"><span class="on">Cairo +40 km</span><span class="on">Giza</span><span>+ Add</span></div></div>
             <div class="g g2" style="margin:0"><div class="field"><label>Age</label><div class="inp">28 – 55</div></div><div class="field"><label>Language</label><div class="inp">Arabic, English</div></div></div>
             <div class="field"><label>Your audiences</label><div class="pills"><span class="on">Hot leads · Sea View · 1,240</span><span>Lookalike · buyers 1%</span><span style="background:#FDECE8;border-color:#F6C9BE;color:#B4432F">Exclude: Buyers · 412</span></div></div>
             <div class="field"><label>Interests</label><div class="inp ph">Filter your audiences, or search Meta interests…</div><div class="pills"><span>Real estate investing</span><span>Luxury homes</span><span>Beach resorts</span></div></div>
             <div class="field"><label>Placements</label><div class="pills"><span class="on">Facebook</span><span class="on">Instagram</span><span>Messenger</span><span>Audience Network</span></div></div>
             <div class="btns" style="margin:0"><span class="bt">Next: budget →</span><span class="bt gh">Split test 3 interests</span></div></div>'''),
           card("Preview", '<div class="prev" style="margin-top:12px"><div class="tx"><b>Nile Homes</b> · Sponsored<br>Sea view from every bedroom. Ground floor 3-beds, 8-year plan.</div><div class="im"><b>Wake up<br>to the sea.</b></div><div class="cta"><span>Sea View Residences</span><span class="bt gh">Get quote</span></div></div>'
                + '<p class="cs" style="margin-top:10px">Estimated: 1,100 – 1,900 people reached a day at 3,000 EGP a day.</p>')) + "</div></div>")
page("campaigns-new", "Campaigns", newc_main, CSS6, "New campaign")

# ================= ADMIN =================
CL = [("NH", "Nile Homes", "Workspace · 3 companies", "Mona S.", "3", "8", "5", "2.41M", "#D7F7C2", ("Healthy", GOOD)), ("RK", "Red Kite Clinics", "Workspace · 1 company", "Mona S.", "1", "3", "2", "640K", "#DCEBFF", ("1 login expired", WARN)),
      ("AF", "Atlas Foods", "Managed by Gildana", "Karim T.", "2", "5", "1", "1.12M", "#FFE9B8", ("Healthy", GOOD)), ("SL", "Sahel Lofts", "Trial · 9 days left", "Karim T.", "1", "2", "1", "96K", "#FCE1DA", ("Waiting for access", INFO))]
clr = [[f'<span class="av" style="background:{c};margin-right:10px;vertical-align:middle">{i}</span><span style="display:inline-block;vertical-align:middle"><b style="display:block;font-size:13.5px">{n}</b><small>{t}</small></span>', am, co, ac, us, f"<b>{sp}</b>", pill(*st), '<span class="lk" style="margin:0">Open dashboard</span>'] for i, n, t, am, co, ac, us, sp, c, st in CL]
cli_main = (header("Clients", "Every workspace you look after, with spend in their own reporting currency", b1("+ New client"), badges=admin_badge())
    + anav("Clients")
    + '<div class="hl">' + "".join(f'<div class="card"><small>{a}</small><b>{b}</b><small>{c}</small></div>' for a, b, c in [("Clients", "4", "1 on trial"), ("Ad accounts", "18", "17 syncing"), ("Spend · 30 d", "4.27M", "EGP, all clients"), ("Needs you", "3", "1 login · 2 access")]) + "</div>"
    + card("", table([("Client", ""), ("Account manager", ""), ("Companies", "num"), ("Ad accounts", "num"), ("Users", "num"), ("Spend (30 d)", "num"), ("Health", ""), ("", "num")], clr), style="margin-top:14px")
    + card("New client", '<div style="display:grid;grid-template-columns:2fr 1fr 1fr auto;gap:10px;margin-top:12px;align-items:end"><div class="field"><label>New client name</label><div class="inp ph">e.g. Marina Towers</div></div><div class="field"><label>Reporting currency</label><div class="inp">EGP ⌄</div></div><div class="field"><label>Time zone</label><div class="inp">Africa/Cairo ⌄</div></div><span class="bt" style="margin-bottom:4px">Create</span></div>', style="margin-top:14px"))
page("admin-clients", None, cli_main, CSS6, "Admin · Clients")

# client detail
cd_main = (header("Nile Homes", "Workspace · since 14 Mar · EGP · Africa/Cairo", b2("Open dashboard") + b1("Save"), crumb="<span>Admin</span> / <span>Clients</span> / <b>Nile Homes</b>", badges=admin_badge() + pill("Healthy", GOOD))
    + '<div class="hl">' + "".join(f'<div class="card"><small>{a}</small><b>{b}</b><small>{c}</small></div>' for a, b, c in [("Spend · 30 d", "2.41M", "EGP"), ("Leads · 30 d", "2,914", "+18%"), ("Ad accounts", "8", "all syncing"), ("Last login", "Today", "Hana A.")]) + "</div>"
    + grid("g2",
           card("Settings", '''<div style="display:grid;gap:12px;margin-top:12px"><div class="field"><label>Account manager</label><div class="inp">Mona S. ⌄</div></div>
             <div class="field"><label>Plan</label><div class="seg"><span>Trial</span><span class="on">Workspace</span><span>Managed by Gildana</span></div></div>
             <div class="g g2" style="margin:0"><div class="field"><label>Reporting currency</label><div class="inp">EGP ⌄</div></div><div class="field"><label>Time zone</label><div class="inp">Africa/Cairo ⌄</div></div></div></div>'''),
           card("Companies and accounts", table([("Company", ""), ("Ad accounts", ""), ("Spend 30 d", "num")],
                                                [[name_cell("Nile Homes Coast", "", E), "<small>Meta ×1 · Google ×1 · TikTok ×1</small>", "<b>1.84M</b>"],
                                                 [name_cell("Nile Homes City", "", T), "<small>Meta ×1 · Google ×1</small>", "<b>352K</b>"],
                                                 [name_cell("Nile Business Parks", "", S), "<small>LinkedIn ×1 · Google ×1</small>", "<b>220K</b>"],
                                                 [name_cell("Unassigned", "", "#B8C4BD"), "<small>Meta ×1</small>", "—"]])))
    + card("Users", table([("Person", ""), ("Role", ""), ("Last active", "")], [[name_cell("Marketing team", "marketing@nilehomes.eg"), pill("Owner", ("#0B2A1F", "#C6F36B")), "Now"],
                                                                             [name_cell("Hana A.", "h•••@nilehomes.eg"), pill("Editor", INFO), "12 min ago"], [name_cell("Sales director", "s•••@nilehomes.eg"), pill("Viewer", NEUT), "3 days ago"]]), style="margin-top:14px"))
page("admin-client-detail", None, cd_main, CSS6, "Admin · Client")

# access requests
AR = [("Sahel Lofts", "Meta", "act_7730…118", "Sahel Lofts", True), ("Red Kite Clinics", "Google Ads", "552-204-1180", "Red Kite · Zayed", False)]
arr = [[f"<b>{c}</b>", f'<span class="dot" style="background:{PLAT[p]}"></span>{p}', f'<small style="font-family:ui-monospace,monospace">{a}</small>', co,
        pill("Yes", GOOD) if ok else pill("Not yet: not shared, or Gildana’s login is missing", WARN), '<span class="bt">Approve</span> <span class="bt gh">Reject</span>' if ok else '<span class="bt gh">Reject</span>'] for c, p, a, co, ok in AR]
acc2_main = (header("Access requests", "Clients who shared an ad account with Gildana instead of logging in", "", badges=admin_badge())
    + anav("Access requests")
    + card("Waiting", table([("Client", ""), ("Platform", ""), ("Ad account", ""), ("Company", ""), ("Gildana can see it?", ""), ("", "num")], arr), right=pill("2 waiting", WARN), style="margin-top:16px")
    + card("Decided", table([("Client", ""), ("Platform", ""), ("Ad account", ""), ("Decision", ""), ("By", "")],
                            [["<b>Atlas Foods</b>", f'<span class="dot" style="background:{PLAT["DV360"]}"></span>DV360', "<small>1184 220</small>", pill("Approved", GOOD), "Karim T. · 12 May"],
                             ["<b>Nile Homes</b>", f'<span class="dot" style="background:{PLAT["Meta"]}"></span>Meta', "<small>act_1187…552</small>", pill("Rejected · duplicate", NEUT), "Mona S. · 3 May"]]), style="margin-top:14px"))
page("admin-access", None, acc2_main, CSS6, "Admin · Access requests")

# sync health
jobs = [[60 + (8 if d in (9, 10) else 0) + (d * 7) % 13 for d in range(24)]]
health_main = (header("Sync health", "Is everything syncing? Checked every minute.", fresh(), badges=admin_badge())
    + anav("Sync health")
    + '<div class="hl">' + "".join(f'<div class="card"><small>{a}</small><b style="color:{col}">{b}</b><small>{c}</small></div>' for a, b, c, col in
                                   [("Worker", "● Running", "last job 14 s ago", "#0E8A50"), ("Queue", "12", "jobs waiting · normal", "#0B2A1F"), ("Website events", "38.2K", "today · 3 sites", "#0B2A1F"), ("Failed · 24 h", "3", "2 retried fine", "#B4432F")]) + "</div>"
    + card("Jobs finished per hour", stacked(24, [(E, [x - 6 for x in jobs[0]]), (CO, [6 if h in (9, 10) else (1 if h % 7 == 0 else 0) for h in range(24)])], height=150, labels=("00:00", "06:00", "12:00", "18:00", "24:00")),
           right=legend([("Finished", E), ("Failed", CO)]), style="margin-top:14px")
    + grid("g3",
           card("Logins needing attention", table([("Login", ""), ("Client", "")], [[name_cell("Google Ads · ads@redkite", "expired 3 days ago", T), "Red Kite"], [name_cell("Google Ads · ads@nilehomes", "Business Parks only", T), "Nile Homes"]])),
           card("Not synced in 12 hours", table([("Account", ""), ("Last sync", "")], [[name_cell("Business Parks", "Google Ads", T), "3 days ago"]])),
           card("Failed jobs", table([("Job", ""), ("When", "")], [[name_cell("sync · TikTok · Nile", "rate limit · retried ✓"), "10:02"], [name_cell("sync · Google · Red Kite", "login expired"), "09:40"], [name_cell("audience push · Meta", "retried ✓"), "09:12"]]))))
page("admin-health", None, health_main, CSS6, "Admin · Sync health")

# platforms
plat_main = (header("Platforms", "Gildana’s own logins, sign-ups, email and AI settings", b1("Save"), badges=admin_badge())
    + anav("Platforms")
    + grid("g2",
           card("Gildana’s own login · for accounts clients share with you", "".join(f'<div class="plat" style="margin-top:10px"><span class="lg" style="background:{c}">{s}</span><div><b>{n}</b><small>{st}</small></div><div class="r">{pill(*t)}</div></div>'
                                                                                 for n, s, c, st, t in [("Meta", "f", E, "Business Manager · system user", ("Connected", GOOD)), ("Google Ads", "G", T, "Manager account 412-000-1180", ("Connected", GOOD)),
                                                                                                        ("DV360", "DV", SA, "Service account", ("Connected", GOOD)), ("TikTok", "♪", "#0B2A1F", "Business Center", ("Not set", NEUT))])),
           card("Workspace", "".join(f'<div class="ck">{t}<span class="tog{"" if on else " off"}"></span></div>' for t, on in [("Anyone can sign up at /signup and create a workspace", False), ("Show demo logins (sample data) on the connect screens", True)])
                + '<h3 style="font-size:13.5px;margin-top:16px">Email · for password resets and invitations</h3><div style="display:grid;gap:10px;margin-top:10px"><div class="g g2" style="margin:0"><div class="field"><label>SMTP host</label><div class="inp">smtp.gildana.net</div></div><div class="field"><label>From</label><div class="inp">insights@gildana.net</div></div></div>'
                + '<div class="btns" style="margin:0"><span class="bt gh">Send me a test email</span><small style="color:#0E8A50">✓ Last test delivered 2 min ago</small></div></div>'
                + '<h3 style="font-size:13.5px;margin-top:16px">AI and speed checks</h3><div class="ck">Ask AI and plain-words summaries<span class="tog"></span></div><div class="ck">Website speed checks (daily)<span class="tog"></span></div>')))
page("admin-platforms", None, plat_main, CSS6, "Admin · Platforms")

# join requests
JR = [("Today 10:42", "Yasmin R.", "Marina Towers", "500K – 1M EGP", ["Meta", "Google Ads", "TikTok"], "Landing page", ("New", INFO)),
      ("Yesterday", "Tarek F.", "Delta Pharma", "200K – 500K EGP", ["Meta", "LinkedIn"], "Main site form", ("New", INFO)),
      ("22 May", "Laila N.", "Bloom Café", "Under 100K EGP", ["Meta"], "Landing page", ("New", INFO)),
      ("18 May", "Omar S.", "Sahel Lofts", "100K – 200K EGP", ["Meta", "Google Ads"], "Landing page", ("Became a client", GOOD))]
jrr = [[w, name_cell(n, "•••@" + b.split()[0].lower() + ".com"), f"<b>{b}</b>", s, "<small style='color:#33413A;font-size:12.5px'>" + " · ".join(p.replace(" Ads", "") for p in ps) + "</small>", src, pill(*st),
        '<span class="bt">Make client</span>' if st[0] == "New" else ""] for w, n, b, s, ps, src, st in JR]
req_main = (header("Join requests", "People who asked to join from the landing page and the main Gildana site", b2("Open /request ↗") + b2("Open landing page ↗"), badges=admin_badge())
    + anav("Join requests")
    + '<div class="hl">' + "".join(f'<div class="card"><small>{a}</small><b>{b}</b><small>{c}</small></div>' for a, b, c in [("This month", "11", "+4 vs April"), ("New", "3", "answer within a day"), ("Became clients", "2", "18%"), ("Top source", "Landing page", "7 of 11")]) + "</div>"
    + card("", table([("Received", ""), ("Name", ""), ("Business", ""), ("Ad spend", ""), ("Platforms", ""), ("Source", ""), ("Status", ""), ("", "num")], jrr), style="margin-top:14px"))
page("admin-requests", None, req_main, CSS6, "Admin · Join requests")

# gildana team
GT = [("MS", "Mona S.", "Account manager", "Nile Homes, Red Kite Clinics", "#D7F7C2", ("Admin", GOOD)), ("KT", "Karim T.", "Account manager", "Atlas Foods, Sahel Lofts", "#DCEBFF", ("Admin", GOOD)),
      ("EF", "Gildana founder", "Owner", "All clients", "#FFE9B8", ("Owner", ("#0B2A1F", "#C6F36B"))), ("NA", "Nada A.", "Media buyer", "Nile Homes, Atlas Foods", "#FCE1DA", ("Editor", INFO))]
gtr = [[f'<span class="av" style="background:{c};margin-right:10px;vertical-align:middle">{i}</span><span style="display:inline-block;vertical-align:middle"><b style="display:block;font-size:13.5px">{n}</b><small>{j}</small></span>', pill(*r), f"<small style='color:#33413A;font-size:12.5px'>{cl}</small>", '<small style="color:#66736C">Assign clients ⌄</small>'] for i, n, j, cl, c, r in GT]
gt_main = (header("Gildana team", "Who at Gildana sees which clients", b1("+ Add teammate"), badges=admin_badge())
    + anav("Gildana team")
    + grid("g21", card("4 people", table([("Person", ""), ("Role", ""), ("Clients", ""), ("", "num")], gtr)),
           card("Who looks after whom", hbars([("Mona S.", 2, E, "2 clients · 3.05M"), ("Karim T.", 2, T, "2 clients · 1.22M"), ("Nada A.", 2, A, "2 clients")], 2.4)
                + '<div class="note3" style="margin-top:16px;font-size:18px">“Keep it to 6 clients each, so nobody misses a Monday leak.”<span>your Gildana analyst</span></div>')))
page("admin-team", None, gt_main, CSS6, "Admin · Gildana team")
print("ok")
