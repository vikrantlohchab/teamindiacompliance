"""Minimum wage section: data/minimum-wages.json + /minimum-wages/ (interactive tool) + one page per jurisdiction.
Run after build_nav.py / build_blog.py / build_pages.py:  python3 tools/build_minwage.py   (idempotent)
Data lives in tools/minwage_data.py (transcribed from official notifications)."""
import html, json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
from minwage_data import *

BASE = "https://teamindiacompliance.com"
PHONE_DISPLAY, PHONE_TEL, WA = "+91 86838 52482", "+918683852482", "918683852482"
def read(p): return open(p, encoding="utf-8").read()
def write(p, s):
    os.makedirs(os.path.dirname(p) or ".", exist_ok=True); open(p, "w", encoding="utf-8").write(s)
def esc(s): return html.escape(str(s), quote=True)
def inr(n): return "₹" + (f"{n:,.2f}" if isinstance(n, float) and n != int(n) else f"{int(n):,}")
def li(items): return "".join(f"<li>{i}</li>" for i in items)

tpl = read("services/epf-registration/index.html")
NAV = tpl[tpl.index('<nav class="top'):tpl.index("</nav>") + 6]
FOOTER = tpl[tpl.index("<!-- FOOTER -->"):tpl.index("</footer>") + 9]
GTM_HEAD = re.search(r"<!-- GTM --><script>.*?<!-- End GTM -->", tpl, re.S).group(0)
GTM_BODY = re.search(r"<!-- GTM \(noscript\) -->.*?<!-- End GTM \(noscript\) -->", tpl, re.S).group(0)

def ld(o): return '<script type="application/ld+json">' + json.dumps(o, ensure_ascii=False) + "</script>"
def crumbs_ld(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": BASE + u} for i, (n, u) in enumerate(items)]}
def faq_ld(faqs):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}
def faq_html(faqs): return "".join(f'<details class="faq-item"{" open" if i == 0 else ""}><summary>{esc(q)}</summary><div class="ans">{esc(a)}</div></details>' for i, (q, a) in enumerate(faqs))

def page(title, desc, path, crumbs, h1, lead, main, extra_head="", extra_body="", wide=False):
    ch = " › ".join(f'<a href="{u}">{n}</a>' for n, u in crumbs[:-1]) + f" › <span>{crumbs[-1][0]}</span>"
    lds = crumbs_ld(crumbs)
    side = f"""<aside class="side">
        <div class="side-card"><h4>Check your payroll</h4><p>We review salary structures against minimum wages and the Code on Wages.</p>
          <a href="/#contact" class="btn btn-primary" style="width:100%;justify-content:center" data-cta="mw-consult">Free Consultation →</a>
          <a data-wa="sidebar" data-wa-msg="Hi TeamIndia Compliance, I would like a payroll review against minimum wages." href="https://wa.me/{WA}" class="btn btn-secondary" style="width:100%;justify-content:center;margin-top:10px">💬 Free health check on WhatsApp</a></div>
        <div class="side-card"><h4>Minimum wages</h4><ul>{li(f'<a href="/minimum-wages/{j["slug"]}/">{j["name"]}</a>' for j in JURIS)}<li><a href="/minimum-wages/"><b>Rate checker →</b></a></li></ul></div>
        <div class="side-card"><h4>Related</h4><ul><li><a href="/services/payroll-audit/">Payroll Audit</a></li><li><a href="/compliance-score/">Check Your Compliance Score</a></li><li><a href="/blog/payroll-ready-for-new-labour-codes-50-percent-wage-rule/">The 50% wage rule</a></li></ul></div>
      </aside>"""
    return f"""<!DOCTYPE html>
<html lang="en-IN">

<head>
  {GTM_HEAD}
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(desc)}">
  <link rel="canonical" href="{BASE}{path}">
  <meta name="robots" content="index, follow, max-image-preview:large">
  <meta name="theme-color" content="#0A2463">
  <link rel="icon" href="/tic-logo.jpeg">
  <meta property="og:type" content="website"><meta property="og:site_name" content="TeamIndia Compliance"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{BASE}{path}"><meta property="og:image" content="{BASE}/tic-logo.jpeg"><meta property="og:locale" content="en_IN">
  <meta name="twitter:card" content="summary"><meta name="twitter:title" content="{esc(title)}"><meta name="twitter:description" content="{esc(desc)}">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="/style.css">
  {ld(lds)}{extra_head}
</head>

<body>
  {GTM_BODY}

  {NAV}

  <section class="hero sub">
    <div class="container">
      <div class="crumbs" aria-label="Breadcrumb">{ch}</div>
      <h1>{h1}</h1>
      <p class="lead">{lead}</p>
    </div>
  </section>

  <section class="section">
    {('<div class="container"><div class="prose">' + chr(10) + main + chr(10) + '</div></div>') if wide else ('<div class="container page-grid"><div class="prose">' + chr(10) + main + chr(10) + '</div>' + side + '</div>')}
  </section>

  {FOOTER}

<script src="/wa.js" defer></script>
<script src="/nav.js" defer></script>
<script src="/analytics.js" defer></script>{extra_body}
</body>

</html>
"""

def cell_html(c, daily=True):
    return f'<b>{inr(c["t"])}</b><small>{c["b"]} + {c["v"]}</small><small>{inr(c["t"] * DAYS)}/month*</small>'

def source_box(j):
    label = j.get("sourceLabel") or j["notification"]
    status = {"official": "Rates transcribed from the official notification below.",
              "reported": "Rates as consistently reported; the official gazette copy with the rate table is not yet attached. See the note.",
              "pending": "Rates not yet published here, pending verification from the official notification."}[j["status"]]
    return (f'<div class="mw-src"><strong>Source:</strong> {esc(j["authority"])}<br><strong>Notification:</strong> {esc(j["notification"])}<br>'
            f'<strong>Official document:</strong> <a href="{esc(j["source"])}" target="_blank" rel="noopener">{esc(label)}</a><br>'
            f'<strong>Last verified:</strong> {j.get("verified", VERIFIED)}. {status}</div>')

DISCLAIM = ('<p class="mw-note"><em>General information from government notifications, not legal advice. Rates are revised periodically; confirm against the current official notification before applying a figure.</em></p>')

def central_main():
    out = [source_box(CENTRAL),
           f"<p>These are the minimum rates of wages (basic plus variable dearness allowance) for the central sphere, effective <strong>{CENTRAL['effective']}</strong>. They apply to scheduled employments under the Central Government's authority. The Chief Labour Commissioner (Central) revises the VDA twice a year, on 1 April and 1 October.</p>",
           "<p class=\"mw-note\">* Monthly figures are shown as the daily rate multiplied by 26 days, the convention used by the Chief Labour Commissioner (Central). Daily rates come directly from the order.</p>"]
    for g in CENTRAL["groups"]:
        head = "".join(f"<th>{esc(c)}</th>" for c in g["columns"])
        body = "".join(f'<tr><td>{esc(r["label"])}</td>' + "".join(f"<td>{cell_html(c)}</td>" for c in r["cells"]) + "</tr>" for r in g["rows"])
        out.append(f'<h2 id="{g["id"]}">{esc(g["name"])}</h2><div class="tbl mw-tbl"><table><thead><tr><th>Category</th>{head}</tr></thead><tbody>{body}</tbody></table></div>')
    p = CENTRAL["piece"]
    body = "".join(f"<tr><td>{esc(l)}</td><td>{b:,}</td><td>{v:,}</td><td><b>{inr(b + v)}</b></td></tr>" for l, b, v in p["rows"])
    out.append(f'<h2 id="{p["id"]}">{esc(p["name"])}</h2><p>{esc(p["note"])}</p><div class="tbl mw-tbl"><table><thead><tr><th>Item of work</th><th>Basic (₹)</th><th>VDA (₹)</th><th>Total (₹)</th></tr></thead><tbody>{body}</tbody></table></div>')
    out.append(f'<h2>Which area is my city?</h2><p><strong>Area A:</strong> {esc(", ".join(CENTRAL["areaA"]))}.</p><p><strong>Area B:</strong> {esc(", ".join(CENTRAL["areaB"]))}.</p><p><strong>Area C:</strong> all other areas to which the Minimum Wages Act extends.</p>')
    out.append('<p>In Delhi NCR, Delhi, Gurgaon, Noida, Ghaziabad and the Faridabad complex are Area A. Panchkula and Chandigarh are Area B. Other Haryana towns such as Sonipat, Rohtak, Manesar-Bawal belts outside the Gurgaon limits and Jhajjar fall in Area C.</p>')
    out.append(f"<h2>Frequently asked questions</h2><div class=\"faq-list\">{faq_html(FAQ['central'])}</div>")
    return "\n".join(out) + DISCLAIM

def fmt_cell(c, v):
    if v is None: return "—"
    if c["type"] == "inr": return inr(float(v))
    if c["type"] == "num": return f"{v:,}"
    return esc(v)

def table_html(cols, rows):
    head = "".join(f"<th>{esc(c['label'])}</th>" for c in cols)
    body = "".join("<tr>" + "".join(f"<td>{fmt_cell(c, r.get(c['key']))}</td>" for c in cols) + "</tr>" for r in rows)
    return f'<div class="tbl mw-tbl"><table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>'

def state_main(j):
    out = [source_box(j), f"<p>{esc(j['note'])}</p>"]
    if j.get("rows"):
        out.append(f'<h2>{esc(j["employment"])}: minimum rates of wages</h2><p>Effective {esc(j["effective"])}. Hourly figures are the monthly rate divided by 208 (26 days of 8 hours) unless the notification states them.</p>' + table_html(j["cols"], j["rows"]))
        for e in j.get("earlier", []):
            out.append(f'<h2>Earlier period: {esc(e["label"])}</h2><p>{esc(e["note"])}</p>' + table_html(e["cols"], e["rows"]))
    out.append(f'<p>Looking for another state? Use the <a href="/minimum-wages/">state selector</a>. Rates for states not listed here are being added as we verify each official notification.</p>')
    out.append(f"<h2>Frequently asked questions</h2><div class=\"faq-list\">{faq_html(FAQ[j['slug']])}</div>")
    return "\n".join(out) + DISCLAIM

FAQ = {
 "central": [("Who do central sphere minimum wages apply to?", "To scheduled employments under the Central Government's authority, such as railways, mines, ports, airports and central government establishments. State employers follow their own state's notified rates."),
             ("How often are central sphere rates revised?", "The variable dearness allowance is revised twice a year, effective 1 April and 1 October, linked to the Consumer Price Index for Industrial Workers."),
             ("How is the monthly figure calculated?", "The Chief Labour Commissioner (Central) shows monthly figures as the daily rate multiplied by 26 days. The orders themselves state daily rates.")],
 "delhi": [("What is the minimum wage in Delhi?", "From 1 April 2025, ₹18,456 per month (₹710 per day) for unskilled, ₹20,371 (₹784) for semi-skilled and ₹22,411 (₹862) for skilled workers, per the Delhi Labour Department order dated 15 April 2025."),
           ("How often does Delhi revise minimum wages?", "Delhi revises dearness allowance on 1 April and 1 October, based on six-monthly CPI-IW averages. Check the Delhi Labour Department site for any newer order."),
           ("Do clerical staff have separate rates in Delhi?", "Yes. Clerical and supervisory staff have separate rates by education: ₹20,371 for non-matriculates, ₹22,411 for matriculates who are not graduates and ₹24,356 for graduates and above per month.")],
 "haryana": [("What is the minimum wage in Haryana?", "As reported for the notification dated 9 April 2026 (effective 1 April 2026): ₹15,220.71 unskilled, ₹16,780.74 semi-skilled, ₹18,500.81 skilled and ₹19,425.85 highly skilled per month. Confirm against the official notification."),
             ("Does the Haryana revision apply to small establishments?", "Yes. A Labour Commissioner circular dated 5 October 2026 directs inspectors to implement the 9 April 2026 notification in all establishments, including petty establishments."),
             ("Which minimum wage applies in Gurugram or Manesar?", "Haryana's state rates apply to scheduled employments in Gurugram and Manesar. Central sphere establishments follow the central rates (Area A for Gurgaon).")],
 "uttar-pradesh": [("What is the minimum wage in Noida and Ghaziabad?", "Under the UP notification dated 17 April 2026, Category I districts (Gautam Buddha Nagar and Ghaziabad) have ₹13,690 per month for unskilled, ₹15,059 for semi-skilled and ₹16,868 for skilled workers, from 1 April 2026."),
                   ("How does UP classify districts?", "Category I is Gautam Buddha Nagar and Ghaziabad, Category II is every other district with a Nagar Nigam, and Category III is all remaining districts."),
                   ("Is the UP rate permanent?", "The order is described as interim relief, in supersession of an earlier order of 25 March 2026. Check the UP Labour Department site for any later notification.")],
 "punjab": [("What is the minimum wage in Punjab?", "From 1 May 2026: ₹13,486 per month for unskilled, ₹14,383 semi-skilled, ₹15,414 skilled and ₹16,601 highly skilled workers, per the Punjab Government Gazette notification of 1 May 2026."),
            ("Are there separate rates for staff?", "Yes. Staff categories A to D have separate monthly rates, from ₹19,431 for category A to ₹14,406 for category D."),
            ("Can employers split the Punjab minimum wage into allowances?", "No. The notification says these basic rates are not to be segregated into allowances, and that consumer price index changes are neutralised in full pro rata under the Code on Wages.")],
 "uttarakhand": [("What is the minimum wage in Uttarakhand?", "For engineering units and industries with 50 or more workers, interim minimum wages from 1 April 2026 are ₹13,800 (unskilled), ₹15,000 (semi-skilled) and ₹16,900 (skilled) per month, per the order of 29 April 2026."),
                 ("Does this apply to all industries in Uttarakhand?", "No. This order covers engineering units and industries employing 50 or more workers. Other scheduled employments are covered by separate notifications."),
                 ("Is the Uttarakhand rate final?", "It is an interim-relief rate that applies until further orders, so check the Labour Department site for any later notification.")],
 "gujarat": [("What is the minimum wage in Gujarat?", "From 1 October 2026 for the 46 scheduled employments: ₹524.50 per day for unskilled, ₹534.50 semi-skilled and ₹546.50 skilled in Zone I, and ₹513.50, ₹524.50 and ₹534.50 in Zone II."),
             ("How long are these rates valid?", "The special allowance of ₹72.50 per day applies from 1 October 2026 to 31 March 2027 and is revised every six months.")],
 "madhya-pradesh": [("What is the minimum wage in Madhya Pradesh?", "From 1 October 2026 for the 67 scheduled employments: ₹12,575 per month unskilled, ₹13,571 semi-skilled, ₹15,294 skilled and ₹16,919 highly skilled."),
                    ("Do textile and apparel units have different rates?", "Yes. Textile, apparel and footwear manufacture have separate rates, starting at ₹10,950 per month for unskilled workers.")],
 "odisha": [("What is the minimum wage in Odisha?", "From 1 October 2026: ₹478 per day unskilled, ₹528 semi-skilled, ₹578 skilled and ₹628 highly skilled."),
            ("How much did the rate change?", "Each category went up by ₹6 per day through variable dearness allowance.")],
 "jharkhand": [("What is the minimum wage in Ranchi and Jamshedpur?", "Category A areas, from 1 October 2026: ₹13,586 per month unskilled, ₹14,253 semi-skilled, ₹18,782 skilled and ₹21,656 highly skilled."),
               ("How are areas classified in Jharkhand?", "Category A covers the main municipal corporations and Jamshedpur, Category B other municipal areas and Category C the rest of the state.")],
}

# ---------- data/minimum-wages.json (for the rate checker) ----------
def state_json(j):
    return {"verified": j.get("verified", VERIFIED), "name": j["name"], "effective": j["effective"], "status": j["status"], "source": j["source"], "notification": j["notification"], "note": j["note"],
            "authority": j["authority"], "employment": j["employment"], "cols": j["cols"], "rows": j["rows"], "earlier": j.get("earlier", [])}
data = {"verified": VERIFIED, "daysPerMonth": DAYS,
        "central": {"effective": CENTRAL["effective"], "source": CENTRAL["source"], "notification": CENTRAL["notification"], "groups": CENTRAL["groups"],
                    "areaA": CENTRAL["areaA"], "areaB": CENTRAL["areaB"], "piece": CENTRAL["piece"]},
        "order": ["central"] + [j["slug"] for j in STATES],
        "states": {j["slug"]: state_json(j) for j in STATES}}
write("data/minimum-wages.json", json.dumps(data, ensure_ascii=False, indent=1))

URLS = []
# ---------- jurisdiction pages ----------
TITLES = {
 "central": ("Central Sphere Minimum Wages from 1 October 2026 (Area A, B, C) | TeamIndia Compliance", "Central Minimum Wages from 1 Oct 2026", "Daily minimum rates (basic plus VDA) for construction, agriculture, loading, sweeping, watch and ward and mines, by Area A, B and C. From the Labour Bureau order."),
 "delhi": ("Minimum Wages in Delhi: Rates per Month and Day (from 1 April 2025) | TeamIndia Compliance", "Minimum Wages in Delhi", "Delhi minimum wages for unskilled, semi-skilled, skilled and clerical staff, from the Delhi Labour Department order of 15 April 2025."),
 "haryana": ("Minimum Wages in Haryana 2026: Rates from 1 April 2026 | TeamIndia Compliance", "Minimum Wages in Haryana (from 1 April 2026)", "Haryana minimum wages for unskilled, semi-skilled, skilled and highly skilled workers under the notification dated 9 April 2026."),
 "uttar-pradesh": ("Minimum Wages in Uttar Pradesh 2026: Noida, Ghaziabad and Other Districts | TeamIndia Compliance", "Minimum Wages in Uttar Pradesh (from 1 April 2026)", "UP minimum wages by district category (Noida and Ghaziabad, Nagar Nigam districts, other districts) from the notification of 17 April 2026."),
 "punjab": ("Minimum Wages in Punjab from 1 May 2026: Workers and Staff Categories | TeamIndia Compliance", "Minimum Wages in Punjab (from 1 May 2026)", "Punjab minimum wages for unskilled, semi-skilled, skilled and highly skilled workers and staff categories, from the Punjab Government Gazette of 1 May 2026."),
 "uttarakhand": ("Minimum Wages in Uttarakhand 2026: Engineering Units with 50+ Workers | TeamIndia Compliance", "Minimum Wages in Uttarakhand (from 1 April 2026)", "Uttarakhand interim minimum wages for engineering units and industries with 50 or more workers, from the order of 29 April 2026."),
 "gujarat": ("Minimum Wages in Gujarat from 1 October 2026 (Zone I and II) | TeamIndia Compliance", "Minimum Wages in Gujarat (from 1 October 2026)", "Gujarat minimum wages for unskilled, semi-skilled and skilled workers by zone, with the special allowance from 1 October 2026."),
 "madhya-pradesh": ("Minimum Wages in Madhya Pradesh from 1 October 2026 | TeamIndia Compliance", "Minimum Wages in Madhya Pradesh (from 1 October 2026)", "Madhya Pradesh minimum wages with variable dearness allowance for 1 October 2026 to 31 March 2027."),
 "odisha": ("Minimum Wages in Odisha from 1 October 2026 | TeamIndia Compliance", "Minimum Wages in Odisha (from 1 October 2026)", "Odisha daily and monthly minimum wages for all skill categories from 1 October 2026."),
 "jharkhand": ("Minimum Wages in Jharkhand from 1 October 2026 (Area A, B, C) | TeamIndia Compliance", "Minimum Wages in Jharkhand (from 1 October 2026)", "Jharkhand minimum wages by area category and skill level, with VDA from 1 October 2026."),
}
for j in JURIS:
    t, h1, desc = TITLES[j["slug"]]
    path = f"/minimum-wages/{j['slug']}/"
    main = central_main() if j["slug"] == "central" else state_main(j)
    faqs = FAQ[j["slug"]]
    write(f"minimum-wages{'/' + j['slug']}/index.html" if False else f"minimum-wages/{j['slug']}/index.html",
          page(t, desc, path, [("Home", "/"), ("Minimum Wages", "/minimum-wages/"), (j["name"], path)], h1,
               f"Effective {esc(j['effective'])}. Official figures with the source notification and a last-verified date.", main, ld(faq_ld(faqs))))
    URLS.append(path)

# ---------- hub with the interactive rate checker ----------
hub_main = f"""<div id="mw" class="mw-tool" aria-live="polite">
        <noscript><p>Please enable JavaScript to use the rate checker, or open a page below.</p></noscript>
      </div>
      <h2>Minimum wages by jurisdiction</h2>
      <ul class="link-grid">{li(f'<a href="/minimum-wages/{j["slug"]}/">{j["name"]}</a> (effective {esc(j["effective"])})' for j in JURIS)}</ul>
      <h2>How to use these rates</h2>
      <p>Minimum wages are set by the central or state government for each scheduled employment and skill category, and are revised for inflation (the variable dearness allowance) twice a year. Compare the total wage you pay (basic plus dearness allowance) with the notified rate for your state, employment and category.</p>
      <p>The Code on Wages, 2019 also defines "wages" for statutory purposes. See our guide to the <a href="/blog/payroll-ready-for-new-labour-codes-50-percent-wage-rule/">50% wage rule</a> and how it affects payroll, or take a free <a href="/compliance-score/">compliance score check</a>.</p>
      <p class="mw-note">Every figure comes from a government notification linked on its page, with a last-verified date. Where we could not confirm a figure from the official document, we say so.</p>"""
write("minimum-wages/index.html", page("Minimum Wages by State: Delhi, Haryana, UP, Gujarat, MP and more | TeamIndia Compliance",
      "Minimum wage rates by state and category for the central sphere, Delhi, Haryana, Uttar Pradesh, Punjab, Uttarakhand, Gujarat, Madhya Pradesh, Odisha and Jharkhand, from official notifications with sources and verified dates.",
      "/minimum-wages/", [("Home", "/"), ("Minimum Wages", "/minimum-wages/")], "Minimum Wages by State",
      "Select a state to see the minimum wages for every category in one table, then check whether your wages meet them.", hub_main,
      "", '\n<script src="/minwage.js" defer></script>', wide=True))
URLS.append("/minimum-wages/")

# ---------- CSS ----------
css = read("style.css")
if "/* === MINWAGE === */" not in css:
    css += """
/* === MINWAGE === */
.mw-tool { background: #fff; border: 1px solid var(--border); border-radius: 20px; box-shadow: var(--shadow-md); padding: 28px; margin-bottom: 36px; }
.mw-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 16px 20px; }
.mw-grid label { display: grid; gap: 6px; font-size: 13px; font-weight: 600; color: var(--navy); }
.mw-grid select, .mw-grid input, .mw-check input { font: inherit; font-size: 15px; padding: 12px 14px; border: 1.5px solid var(--border); border-radius: 10px; background: #fff; color: var(--text); width: 100%; }
.mw-grid select:focus, .mw-grid input:focus, .mw-check input:focus { outline: none; border-color: var(--saffron); box-shadow: 0 0 0 3px rgba(232, 119, 34, .15); }
.mw-hint { font-weight: 500; font-size: 12px; color: var(--muted); }
.mw-result { margin-top: 22px; background: var(--bg-cream); border: 1px solid #F6D2B3; border-radius: 16px; padding: 22px; }
.mw-big { display: flex; flex-wrap: wrap; gap: 8px 36px; align-items: baseline; }
.mw-big b { font-size: 34px; color: var(--navy); font-weight: 800; } .mw-big span { font-size: 13px; color: var(--muted); font-weight: 600; display: block; }
.mw-sub { margin-top: 10px; font-size: 13.5px; color: var(--muted); line-height: 1.6; }
.mw-check { margin-top: 18px; padding-top: 18px; border-top: 1px dashed #E9C7A5; display: grid; gap: 10px; }
.mw-check label { font-size: 13px; font-weight: 600; color: var(--navy); }
.mw-verdict { padding: 12px 14px; border-radius: 10px; font-weight: 600; font-size: 14px; line-height: 1.5; }
.mw-ok { background: var(--green-light); color: var(--green); } .mw-bad { background: #FDE3E3; color: #B42318; } .mw-warn { background: #FFF4D6; color: #8A6100; }
.mw-src { background: var(--bg-light); border: 1px solid var(--border); border-radius: 12px; padding: 14px 16px; font-size: 14px; line-height: 1.7; margin-bottom: 18px; }
.mw-src a { color: var(--saffron); font-weight: 600; word-break: break-word; }
.mw-note { font-size: 13px; color: var(--muted); }
.mw-tbl td small { display: block; font-size: 12px; color: var(--muted); }
.mw-tbl td b { font-size: 15px; color: var(--navy); }
@media (max-width: 700px) { .mw-grid { grid-template-columns: 1fr; } .mw-tool { padding: 20px 16px; } }
"""
    write("style.css", css)

# ---------- sitemap ----------
sm = read("sitemap.xml")
for p in URLS: sm = re.sub(r"  <url><loc>" + re.escape(BASE + p) + r"</loc>.*?</url>\n", "", sm)
sm = sm.replace("</urlset>", "".join(f"  <url><loc>{BASE}{p}</loc><lastmod>{VERIFIED}</lastmod></url>\n" for p in URLS) + "</urlset>")
write("sitemap.xml", sm)
print("minimum wage pages:", len(URLS))
