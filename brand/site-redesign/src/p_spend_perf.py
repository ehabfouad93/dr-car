"""Spend and Performance page concepts."""
from kit import *

N = 30
PL6 = list(PLAT.items())

# ---------------- Spend ----------------
daily = [(c, wave(N, b, b * .25, b * .006, i)) for i, ((n, c), b) in enumerate(zip(PL6, [34, 22, 11, 7, 4, 5]))]
pace_rows = [
    ("Nile Homes Coast", "Meta", 1_200_000, 1_034_000, 86, E),
    ("Nile Homes", "Google Ads", 700_000, 655_000, 94, T),
    ("Nile Homes City", "TikTok", 300_000, 265_000, 88, A),
    ("Nile Business Parks", "LinkedIn", 150_000, 169_000, 113, S),
    ("Nile Homes", "All platforms", 250_000, 120_000, 48, SA),
]
TODAY = 30 / 31 * 100


def pacebar(pct, col):
    c = CO if pct > 105 else (SA if pct < 70 else E)
    return f'''<div style="position:relative;width:200px;height:10px;border-radius:99px;background:#EEF1EC;display:inline-block;vertical-align:middle">
      <i style="display:block;height:100%;width:{min(pct, 100) * TODAY / 100:.0f}%;border-radius:99px;background:{c}"></i>
      <span style="position:absolute;left:{TODAY:.0f}%;top:-4px;width:2px;height:18px;background:#10201A;border-radius:2px"></span></div>'''


prow = []
for comp, pl, bud, sp, pct, col in pace_rows:
    tone = BAD if pct > 105 else (WARN if pct < 70 else GOOD)
    word = "Over plan" if pct > 105 else ("Under plan" if pct < 70 else "On track")
    proj = sp / 30 * 31
    prow.append([name_cell(comp), f'<span class="dot" style="background:{col}"></span>{pl}', f"{bud / 1000:,.0f}K", f"<b>{sp / 1000:,.0f}K</b>", pacebar(pct, col), f"{proj / 1000:,.0f}K", pill(word, tone)])

acc = [("Nile Homes Coast · Meta", "Meta", "Nile Homes Coast", 1034, "EGP"), ("Nile Homes · Search", "Google Ads", "Nile Homes", 655, "EGP"),
       ("Nile Homes City · TikTok", "TikTok", "Nile Homes City", 265, "USD"), ("Nile Business Parks", "LinkedIn", "Nile Business Parks", 169, "USD"),
       ("Nile Homes · DV360", "DV360", "Nile Homes", 72, "USD"), ("Nile Homes · Snap", "Snapchat", "Nile Homes", 48, "USD")]
arow = [[name_cell(a, p, PLAT[p]), c, f"<b>{s / 1000:.2f}M</b>" if s >= 1000 else f"<b>{s}K</b>", f'{bar(s / 2410 * 200, PLAT[p], 90)} <small style="display:inline;margin-left:6px">{s / 2410 * 100:.0f}%</small>', f"{s / 30 * 1000:,.0f}", cur] for a, p, c, s, cur in acc]

camps = [("Sea View Residences · Leads", "Meta", "Active", 412, "14,000"), ("Brand search · Arabic + English", "Google Ads", "Active", 288, "9,500"),
         ("Lookalike 3% · Prospecting", "Meta", "Review", 231, "8,000"), ("Short video · Launch teaser", "TikTok", "Active", 176, "6,000"),
         ("Decision makers · Offices", "LinkedIn", "Active", 169, "5,500")]
crow = [[name_cell(n, p, PLAT[p]), pill(s, GOOD if s == "Active" else WARN), f"<b>{v}K</b>", f"{v / 2410 * 100:.1f}%", d] for n, p, s, v, d in camps]

spend_main = (
    header("Spend", "1 May → 30 May 2026 · 2.41M EGP · avg 80.3K EGP a day", fresh() + b2("Download CSV") + b1("Set budgets"))
    + filters()
    + story("This month, so far", "You’re on track to spend <em>2.49M of your 2.6M</em> budget.",
            [(E, "Meta, Google and TikTok are pacing well."), (CO, "LinkedIn is 13% over plan and will pass its budget on 27 May."),
             (SA, "The shared Nile Homes budget is only half used, so 130K is sitting idle.")],
            '<span class="bt">Rebalance budgets</span><span class="bt gh">Cap LinkedIn</span><span class="btl">Not now</span>',
            ("“Let’s move the idle 130K into Sea View.”", "your Gildana analyst"))
    + kpis([("Spent so far", "2.41M", "EGP", "+12%", "flat", E, wave(8, 5, 1, .3)),
            ("Average a day", "80.3K", "EGP", "+9%", "flat", T, wave(8, 5, .8, .2, 1)),
            ("Month-end forecast", "2.49M", "EGP", "96% of plan", "up", A, wave(8, 5, .6, .25, 2)),
            ("Budget left", "190K", "EGP", "1 day left", "flat", SA, wave(8, 8, .4, -.6))], cols=4)
    + card("Daily spend by platform", stacked(N, daily, 250), legend(PL6))
    + grid("g2",
           card("Spend · by company", hbars([("Nile Homes Coast", 1110, E, "1.11M"), ("Nile Homes", 1014, T, "1.01M"), ("Nile Homes City", 413, A, "413K"), ("Nile Business Parks", 169, S, "169K")]), '<span class="sub" style="margin:0">EGP</span>'),
           card("Spend · by platform", hbars([(n, v, c, t) for (n, c), v, t in zip(PL6, [1110, 747, 265, 169, 48, 72], ["1.11M", "747K", "265K", "169K", "48K", "72K"])]), '<span class="sub" style="margin:0">EGP</span>'))
    + card("Budget pacing · May", table([("Company", ""), ("Platform", ""), ("Budget", "num"), ("Spent", "num"), ("Pace · black line is today", ""), ("Forecast", "num"), ("", "")], prow), '<span class="b2" style="padding:6px 10px;font-size:12px">Edit budgets</span>', "The bar shows what’s spent. If it reaches the black line, spend matches the calendar.")
    + card("By ad account", table([("Account", ""), ("Company", ""), ("Spend", "num"), ("Share", ""), ("Per day", "num"), ("Billing currency", "")], arow), '<span class="b2" style="padding:6px 10px;font-size:12px">Download CSV</span>', style="margin-top:14px")
    + card("Campaigns", table([("Campaign", ""), ("Status", ""), ("Spend", "num"), ("Share", "num"), ("Daily budget", "num")], crow), '<span class="sub" style="margin:0">Top 5 of 42</span>', style="margin-top:14px")
)
page("spend", "Spend", spend_main, ".story2+.kpis{margin-top:14px}.card{margin-top:14px}.g .card{margin-top:0}", "Spend")

# ---------------- Performance ----------------
K = [("Spend", "2.41M", "EGP", "+12%", "flat", E), ("Impressions", "18.6M", "", "+9%", "up", T), ("Reach", "3.9M", "", "−4%", "down", CO), ("Frequency", "4.77", "", "+0.6", "down", SA),
     ("Clicks", "212K", "", "+14%", "up", A), ("CTR", "1.14%", "", "+0.05", "up", S), ("CPC", "11.37", "EGP", "−2%", "up", T), ("CPM", "129.6", "EGP", "+3%", "down", SA),
     ("Conversions", "4,180", "", "+16%", "up", E), ("Conv. rate", "1.97%", "", "+0.2", "up", E), ("CPA", "577", "EGP", "−3%", "up", T), ("ROAS", "4.1×", "", "+0.6", "up", E)]
kp = kpis([(n, v, u, d, t, c, wave(8, 5, 1, .25 if t != "down" else -.2, i)) for i, (n, v, u, d, t, c) in enumerate(K)])
metric_pills = '<div class="pills">' + "".join(f'<span class="{"on" if m == "Cost / lead" else ""}">{m}</span>' for m in ["Spend", "Clicks", "CTR", "CPC", "CPM", "Leads", "Cost / lead", "Conversions", "ROAS"]) + "</div>"
cur = wave(N, 840, 70, -3.2, 0, 3.4)
prev = wave(N, 890, 60, -.5, 1.2, 3.8)
chart = card("", metric_pills + '<div style="display:flex;justify-content:space-between;align-items:baseline;margin-top:14px"><div><span style="font-size:26px;font-weight:600;letter-spacing:-.02em">827 EGP</span> <span class="pill2" style="background:#E3F7EC;color:#0E8A50">−5% vs previous 30 days</span></div>'
             + legend([("This period", E), ("Previous 30 days", "#B6C2BB")]) + "</div>" + lines(N, [(E, cur, False), ("#B6C2BB", prev, True)], 230))

ages = [("18–24", 210, 1.42, 118, 1780, .6), ("25–34", 840, 1.21, 1260, 667, .95), ("35–44", 760, 1.18, 1144, 664, 1), ("45–54", 410, 0.96, 312, 1314, .5), ("55–64", 140, 0.71, 68, 2059, .3), ("65+", 50, 0.52, 12, 4166, .1)]
ag = [[f"<b>{a}</b>", f"{s}K", f"{c:.2f}%", f"<b>{l:,}</b>", f'<span style="display:inline-flex;align-items:center;gap:8px;justify-content:flex-end">{l2:,}{bar(min(l2 / 4200 * 100, 100), CO if l2 > 1500 else (SA if l2 > 900 else E), 80)}</span>', f'{bar(l / 2914 * 100 * 2.2, E, 160)} <small style="display:inline;margin-left:6px">{l / 2914 * 100:.0f}%</small>'] for a, s, c, l, l2, h in ages]
bd = card("Audience breakdown", '<div class="pills" style="margin-top:10px">' + "".join(f'<span class="{"on" if d == "Age" else ""}">{d}</span>' for d in ["Age", "Gender", "Country", "Region", "Device", "Placement", "Hour of day"]) + "</div>"
          + table([("Age", ""), ("Spend", "num"), ("CTR", "num"), ("Leads", "num"), ("Cost / lead", "num"), ("Share of leads", "")], ag),
          '<span class="b2" style="padding:6px 10px;font-size:12px">↻ Sync breakdowns now</span>', "25–44 brings 82% of leads at under 670 EGP each. Over 55 costs 3× more.")

stage = [("New people", "Prospecting", 1210, 1214, 997, E), ("Engagers", "Watched or liked", 520, 802, 648, T), ("Site visitors", "Retargeting", 430, 690, 623, A), ("Customers", "Upsell", 250, 208, 1202, S)]
st = [[name_cell(n, f"{s2} · ad sets", c), f"{sp}K", f"<b>{l}</b>", f"{cp:,}"] for n, s2, sp, l, cp, c in stage]
tags = [("Sea View", 9, 708, 1081, 655, E), ("Launch", 6, 318, 402, 791, A), ("Brand", 4, 288, 401, 718, T), ("Ramadan", 7, 221, 380, 582, SA), ("Offices", 3, 169, 96, 1760, S)]
tg = [[name_cell(n, f"{k} campaigns", c), f"{sp}K", f"<b>{l}</b>", f"{cp:,}"] for n, k, sp, l, cp, c in tags]

acct = [[name_cell(a, p, PLAT[p]), c, f"{s}K", f"{im}", f"{ct}", f"<b>{ld}</b>", f"{cp}", f"<b>{ro}</b>"] for a, p, c, s, im, ct, ld, cp, ro in [
    ("Nile Homes Coast · Meta", "Meta", "Nile Homes Coast", 1034, "8.9M", "1.09%", 1612, "642", "4.6×"),
    ("Nile Homes · Search", "Google Ads", "Nile Homes", 655, "2.9M", "3.21%", 842, "778", "4.9×"),
    ("Nile Homes City · TikTok", "TikTok", "Nile Homes City", 265, "5.1M", "0.48%", 301, "880", "2.1×"),
    ("Nile Business Parks", "LinkedIn", "Nile Business Parks", 169, "610K", "0.67%", 96, "1,760", "3.2×")]]

perf_main = (
    header("Performance", "1 May → 30 May 2026 · compared with the previous 30 days", fresh() + b2("Ask AI why") + b1("Share report"))
    + filters()
    + '<div style="margin-top:18px"></div>' + kp
    + '<div style="margin-top:14px"></div>' + chart
    + '<div style="margin-top:14px"></div>' + bd
    + grid("g2", card("By funnel stage", table([("Stage", ""), ("Spend", "num"), ("Leads", "num"), ("Cost / lead", "num")], st), "", "Detected from each ad set’s audiences. Change it on a campaign’s Targeting tab."),
           card("By tag", table([("Tag", ""), ("Spend", "num"), ("Leads", "num"), ("Cost / lead", "num")], tg), "", "Your own groups of campaigns, compared side by side."))
    + '<div style="margin-top:14px"></div>' + card("By ad account", table([("Account", ""), ("Company", ""), ("Spend", "num"), ("Impr.", "num"), ("CTR", "num"), ("Leads", "num"), ("Cost / lead", "num"), ("ROAS", "num")], acct), b2("Download CSV"))
)
page("performance", "Performance", perf_main, "", "Performance")
print("ok")
