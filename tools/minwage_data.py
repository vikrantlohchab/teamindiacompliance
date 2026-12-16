"""Minimum wage data, transcribed from official government notifications (see `source` on each jurisdiction).
Keep this file the single source of truth: tools/build_minwage.py writes data/minimum-wages.json and the static pages from it.
Update when a new order is published, and bump VERIFIED."""

VERIFIED = "2026-11-11"
DAYS = 26   # convention used by the Chief Labour Commissioner (Central) for monthly figures

def row(label, *cells):          # cells: (basic, vda) per column
    return {"label": label, "cells": [{"b": b, "v": v, "t": b + v} for b, v in cells]}

def area_rows(*rows):            # rows: (label, A, B, C), each (basic, vda)
    return [row(l, a, b, c) for l, a, b, c in rows]

CENTRAL = {
  "name": "Central sphere", "slug": "central", "effective": "1 October 2026",
  "authority": "Labour Bureau, Ministry of Labour & Employment, Government of India",
  "notification": "Order File No. 6/1/2026-VDA dated 30 September 2026 (VDA revision under Notification S.O. 2451(E) dated 12 May 2026, CPI-IW 431.42)",
  "source": "https://labourbureau.gov.in/uploads/public/notice/VDA-orders-October-2026-1pdf-f1c4d10c67a017bf34cd65319b294b99.pdf",
  "status": "official", "unit": "per day", "daysPerMonth": DAYS,
  "groups": [
    {"id": "construction", "name": "Construction or maintenance of roads or runways, building operations, underground cabling, water supply and sewerage lines",
     "columns": ["Area A", "Area B", "Area C"], "zoned": True,
     "rows": area_rows(("Unskilled", (523, 317), (437, 267), (350, 215)),
                       ("Semi-skilled / Unskilled supervisory", (579, 354), (494, 300), (410, 251)),
                       ("Skilled / Clerical", (637, 387), (579, 354), (494, 300)),
                       ("Highly skilled", (693, 418), (637, 387), (579, 354)))},
    {"id": "agriculture", "name": "Agriculture", "columns": ["Area A", "Area B", "Area C"], "zoned": True,
     "rows": area_rows(("Unskilled", (333, 204), (303, 188), (300, 186)),
                       ("Semi-skilled / Unskilled supervisory", (364, 223), (335, 204), (307, 189)),
                       ("Skilled / Clerical", (395, 242), (364, 223), (334, 204)),
                       ("Highly skilled", (438, 267), (407, 248), (364, 223)))},
    {"id": "loading", "name": "Loading and unloading (goods sheds, railway parcel offices, godowns, warehouses, docks and ports, airports)",
     "columns": ["Area A", "Area B", "Area C"], "zoned": True,
     "rows": area_rows(("All workers", (523, 317), (437, 267), (350, 215)))},
    {"id": "sweeping", "name": "Sweeping and cleaning (excluding activities prohibited under the Manual Scavengers Act, 1993)",
     "columns": ["Area A", "Area B", "Area C"], "zoned": True,
     "rows": area_rows(("All workers", (523, 317), (437, 267), (350, 215)))},
    {"id": "watch", "name": "Watch and ward", "columns": ["Area A", "Area B", "Area C"], "zoned": True,
     "rows": area_rows(("Without arms", (637, 387), (579, 354), (494, 300)),
                       ("With arms", (693, 418), (637, 387), (579, 354)))},
    {"id": "mines", "name": "Mines (gypsum, bauxite, manganese, copper, iron ore, granite, marble, mica, lignite and other notified mines)",
     "columns": ["Above ground", "Below ground"], "zoned": False,
     "rows": [row("Unskilled", (350, 215), (437, 267)), row("Semi-skilled / Unskilled supervisory", (437, 267), (523, 317)),
              row("Skilled / Clerical", (523, 317), (610, 369)), row("Highly skilled", (610, 369), (683, 412))]},
  ],
  "piece": {"id": "stone-mines", "name": "Stone mines: piece rates",
            "note": "Items 1 and 2 are per 2.831 cubic metres (100 cubic feet). Stone breaking is per truck load of 5.662 cubic metres (200 cubic feet).",
            "rows": [("Excavation and removal of overburden (50 m lead, 1.5 m lift): soft soil", 351, 218),
                     ("Excavation and removal of overburden: soft soil with rock", 531, 323),
                     ("Excavation and removal of overburden: rock", 703, 428),
                     ("Removal and stacking of rejected stones (50 m lead, 1.5 m lift)", 283, 174),
                     ("Stone breaking or crushing: 1.0 inch to 1.5 inches", 2171, 1297),
                     ("Stone breaking or crushing: above 1.5 inches to 3.0 inches", 1857, 1109),
                     ("Stone breaking or crushing: above 3.0 inches to 5.0 inches", 1088, 654),
                     ("Stone breaking or crushing: above 5.0 inches", 893, 539)]},
  "areaA": ["Ahmedabad", "Bengaluru", "Delhi", "Greater Mumbai", "Kolkata", "Navi Mumbai", "Hyderabad", "Kanpur", "Chennai", "Nagpur", "Lucknow", "Pune",
            "Faridabad complex", "Ghaziabad", "Noida", "Secunderabad", "Gurgaon"],
  "areaB": ["Agra", "Ajmer", "Aligarh", "Allahabad", "Amravati", "Amritsar", "Asansol", "Aurangabad", "Bareilly", "Belgaum", "Bhavnagar", "Bhiwandi", "Bhopal",
            "Bhubaneshwar", "Bikaner", "Bokaro Steel City", "Chandigarh", "Coimbatore", "Cuttack", "Dehradun", "Dhanbad", "Durgapur", "Durg-Bhilai Nagar", "Erode",
            "Firozabad", "Goa", "Gorakhpur", "Greater Visakhapatnam", "Gulbarga", "Guntur", "Guwahati", "Gwalior", "Hubli-Dharwad", "Indore", "Jabalpur", "Jaipur",
            "Jalandhar", "Jalandhar-Cantt.", "Jammu", "Jamnagar", "Jamshedpur", "Jhansi", "Jodhpur", "Kannur", "Kochi", "Kolhapur", "Kollam", "Kota", "Kozhikode",
            "Ludhiana", "Madurai", "Malappuram", "Malegaon", "Mangalore", "Meerut", "Moradabad", "Mysore", "Nanded Waghala", "Nasik", "Nellore", "Panchkula", "Patna",
            "Port Blair", "Puducherry", "Raipur", "Raurkela", "Rajkot", "Ranchi", "Saharanpur", "Salem", "Sangli", "Shillong", "Siliguri", "Solapur", "Srinagar",
            "Surat", "Thiruvananthapuram", "Thrissur", "Tiruchirappalli", "Tiruppur", "Ujjain", "Vadodara", "Varanasi", "Vasai-Virar City", "Vijayawada",
            "Vishakhapatnam", "Warangal"],
}

HOURS = 26 * 8   # monthly figure divided by 26 days x 8 hours

def hr(m): return round(m / HOURS, 2)
def col(key, label, typ="inr"): return {"key": key, "label": label, "type": typ}   # typ: text | num | inr

DELHI = {
  "name": "Delhi", "slug": "delhi", "effective": "1 April 2025", "employment": "All scheduled employments",
  "authority": "Office of the Commissioner (Labour), Government of NCT of Delhi",
  "notification": "Order F.No.(142)/02/MW/VII/Part file/211-241 dated 15 April 2025 (dearness allowance for 1 April 2025, CPI-IW 413.42)",
  "source": "https://labour.delhi.gov.in/sites/default/files/Labour/generic_multiple_files/da15april2025.pdf", "status": "official",
  "cols": [col("cat", "Skill category", "text"), col("prev", "Rate on 1 Oct 2024 (₹/month)"), col("da", "DA from 1 Apr 2025 (₹/month)"), col("monthly", "Minimum wage (₹/month)"), col("daily", "Per day (₹)"), col("hourly", "Hourly (÷ 208)")],
  "rows": [dict(cat=c, prev=p, da=d, monthly=m, daily=dy, hourly=hr(m)) for c, p, d, m, dy in [
      ("Unskilled", 18066, 390, 18456, 710), ("Semi-skilled", 19929, 442, 20371, 784), ("Skilled", 21917, 494, 22411, 862),
      ("Clerical: non-matriculates", 19929, 442, 20371, 784), ("Clerical: matriculates but not graduates", 21917, 494, 22411, 862), ("Clerical: graduates and above", 23836, 520, 24356, 937)]],
  "earlier": [{"id": "2024-10-01", "label": "1st Oct, 2024", "effective": "1 October 2024",
               "note": "Rates in force before the 1 April 2025 dearness allowance, as shown in the Delhi Labour Commissioner's order dated 15 April 2025.",
               "cols": [col("cat", "Skill category", "text"), col("monthly", "Minimum wage (₹/month)"), col("hourly", "Hourly (÷ 208)")],
               "rows": [dict(cat=c, monthly=m, hourly=hr(m)) for c, m in [("Unskilled", 18066), ("Semi-skilled", 19929), ("Skilled", 21917), ("Clerical: non-matriculates", 19929), ("Clerical: matriculates but not graduates", 21917), ("Clerical: graduates and above", 23836)]]}],
  "note": "Delhi revises dearness allowance on 1 April and 1 October, based on six-monthly CPI-IW averages. The latest order published on the Delhi Labour Department website when we last checked is the one above. Check labour.delhi.gov.in for any newer order before applying a figure.",
}

HARYANA = {
  "name": "Haryana", "slug": "haryana", "effective": "1 April 2026", "employment": "All scheduled employments",
  "authority": "Labour Department, Government of Haryana",
  "notification": "Notification dated 9 April 2026 fixing minimum rates of wages (effective 1 April 2026)",
  "source": "https://storage.hrylabour.gov.in/uploads/labour_laws/Y2026/Oct/W1/D05/1791186016.pdf",
  "sourceLabel": "Labour Commissioner Haryana, circular dated 5 October 2026 (confirms the 9 April 2026 notification and directs its implementation)",
  "status": "reported",
  "cols": [col("cat", "Skill category", "text"), col("monthly", "Minimum wage (₹/month)"), col("daily", "Per day (₹)"), col("hourly", "Hourly (÷ 208)")],
  "rows": [dict(cat=c, monthly=m, daily=d, hourly=hr(m)) for c, m, d in [("Unskilled", 15220.71, 585.41), ("Semi-skilled", 16780.74, 645.41), ("Skilled", 18500.81, 711.56), ("Highly skilled", 19425.85, 747.14)]],
  "note": "These figures are as consistently reported in published summaries of the 9 April 2026 notification. The official Labour Commissioner circular above confirms the notification exists and must be implemented in all establishments, including petty establishments, but we have not yet attached the gazette copy with the rate table. Confirm with the Haryana Labour Department before relying on a figure.",
}

UP = {
  "name": "Uttar Pradesh", "slug": "uttar-pradesh", "effective": "1 April 2026", "employment": "Scheduled employments (interim relief)",
  "authority": "Labour Department (Shram Anubhag-2), Government of Uttar Pradesh",
  "notification": "Notification No. 374/36-2-2026-2041256 dated 17 April 2026: interim minimum wages from 1 April 2026, superseding Labour Commissioner's order No. 1477-84 (M.W.)/15 dated 25 March 2026",
  "source": "https://uplabour.gov.in/MediaGallery/Circulars/document-34.pdf", "sourceLabel": "UP Labour Department, official English translation of the notification", "status": "official",
  "cols": [col("cat", "Skill category", "text"), col("zone", "District category", "text"), col("basic", "Basic wage (₹/month)"), col("vda", "VDA (₹/month)"), col("monthly", "Minimum wage (₹/month)"), col("hourly", "Hourly (÷ 208)")],
  "rows": [dict(cat=c, zone=z, basic=b, vda=v, monthly=b + v, hourly=hr(b + v)) for z, rs in [
      ("Category I: Gautam Buddha Nagar and Ghaziabad", [("Unskilled", 12885, 805), ("Semi-skilled", 14173, 886), ("Skilled", 15876, 992)]),
      ("Category II: districts with a Nagar Nigam", [("Unskilled", 12241, 765), ("Semi-skilled", 13464, 842), ("Skilled", 15082, 943)]),
      ("Category III: all other districts", [("Unskilled", 11629, 727), ("Semi-skilled", 12791, 799), ("Skilled", 14328, 896)])] for c, b, v in rs],
  "note": "This is an interim-relief order issued after the labour unrest in Noida and Greater Noida. It applies to workers in employments where minimum wages are fixed under the Minimum Wages Act, 1948, and fixes three district categories: Category I (Gautam Buddha Nagar and Ghaziabad), Category II (all other districts with a Nagar Nigam) and Category III (all remaining districts). The Uttar Pradesh Code on Wages Rules, 2026 were still being notified when the order was issued. UP also publishes VDA rates for individual scheduled employments on its Labour Department website.",
}

PUNJAB = {
  "name": "Punjab", "slug": "punjab", "effective": "1 May 2026", "employment": "All employments",
  "authority": "Labour Department (Labour Branch), Government of Punjab",
  "notification": "Notification No. Labour-LabOMIWA/1/2021-4L (260032)/166 dated 1 May 2026, Punjab Government Gazette (Extraordinary), under section 8(3) of the Code on Wages, 2019",
  "source": "https://pblabour.gov.in/pbLabourStaticSiteAdmin/uploads/8ec9bd9d-aecf-4bf6-b9bf-672b2970adad_Basic%20Minimum%20rates%20of%20wages.pdf", "sourceLabel": "Punjab Government Gazette, 1 May 2026", "status": "official",
  "cols": [col("group", "Group", "text"), col("cat", "Category", "text"), col("monthly", "Minimum wage (₹/month)"), col("daily", "Per day (₹)"), col("hourly", "Per hour (₹)")],
  "rows": [dict(group="Workers", cat=c, monthly=m, daily=d, hourly=h) for c, m, d, h in [("Unskilled", 13486, 518.69, 64.83), ("Semi-skilled", 14383, 553.19, 69.14), ("Skilled", 15414, 592.84, 74.10), ("Highly skilled", 16601, 638.50, 79.81)]]
          + [dict(group="Staff", cat=c, monthly=m, daily=d, hourly=h) for c, m, d, h in [
              ("Staff category A (post-graduate or professional degree)", 19431, 747.34, 93.41), ("Staff category B (graduate or supervisory staff)", 17510, 673.46, 84.18),
              ("Staff category C (above matriculate, not graduate)", 15786, 607.15, 75.89), ("Staff category D (Class-IV, casual or contract)", 14406, 554.07, 69.25)]]
          + [dict(group="Agriculture", cat="Other agriculture labour, with meals", monthly=None, daily=486.588, hourly=None),
             dict(group="Agriculture", cat="Other agriculture labour, without meals", monthly=None, daily=540.983, hourly=None)],
  "note": "These are basic minimum rates under the Code on Wages, 2019. The notification says they must not be split into allowances by the employer, and that the rise or fall of the consumer price index is to be neutralised in full on a pro rata basis as the Code and its rules provide. The daily rate is the monthly rate divided by 26. Attached agricultural labour (unskilled, with meals) is fixed at ₹90,973.28 per year. Rates for brick kilns are notified separately.",
}

UTTARAKHAND = {
  "name": "Uttarakhand", "slug": "uttarakhand", "effective": "1 April 2026", "employment": "Engineering units (50+ workers), interim relief",
  "authority": "Labour Department (Shram Anubhag), Government of Uttarakhand",
  "notification": "Order No. 391604/VIII-1/26-228(Shram)/2001 dated 29 April 2026: interim minimum wages from 1 April 2026 for engineering units and industries employing 50 or more workers",
  "source": "https://cdnbbsr.s3waas.gov.in/s36547884cea64550284728eb26b0947ef/uploads/2026/05/202605021122219431.pdf", "sourceLabel": "Uttarakhand Labour Department, Minimum Wages 2026 (order dated 29 April 2026)", "status": "official",
  "cols": [col("cat", "Skill category", "text"), col("scope", "Applies to", "text"), col("monthly", "Basic wage with DA (₹/month)"), col("hourly", "Hourly (÷ 208)")],
  "rows": [dict(cat=c, scope="Engineering units and industries with 50 or more workers", monthly=m, hourly=hr(m)) for c, m in [("Unskilled", 13800), ("Semi-skilled", 15000), ("Skilled", 16900)]],
  "note": "This order sets interim-relief minimum wages, adjusted with dearness allowance, only for engineering units and industries employing 50 or more workers in Uttarakhand, effective 1 April 2026 and until further orders. It supersedes earlier notifications for these units. Rates for other scheduled employments are set by separate notifications on the Uttarakhand Labour Department website.",
}

CHECKED = "2026-12-16"

GUJARAT = {
  "name": "Gujarat", "slug": "gujarat", "effective": "1 October 2026", "verified": CHECKED, "employment": "46 scheduled employments",
  "authority": "Office of the Labour Commissioner, Government of Gujarat",
  "notification": "Basic rates: Notification No. KHR/2023/28/LVD/10/2022/18/M2 dated 27 March 2023. Special allowance of ₹72.50 per day for 1 October 2026 to 31 March 2027: Labour Commissioner's order dated 5 October 2026",
  "source": "https://www.sgcms.com/regulatory-updates/wp-content/uploads/2026/10/1791211487881-Special_Allowance__dt_01-10-2026_to_31-03-27.pdf",
  "sourceLabel": "Copy of the Labour Commissioner's special allowance order of 5 October 2026 (hosted by SGCMS); basic rates from col.gujarat.gov.in", "status": "official",
  "cols": [col("cat", "Skill category", "text"), col("zone", "Zone", "text"), col("basic", "Basic (₹/day)"), col("vda", "Special allowance (₹/day)"), col("daily", "Total (₹/day)"), col("monthly", "Per month, 26 days (₹)"), col("hourly", "Hourly (÷ 208)")],
  "rows": [dict(cat=c, zone=z, basic=b, vda=72.5, daily=b + 72.5, monthly=(b + 72.5) * 26, hourly=hr((b + 72.5) * 26)) for z, rs in [
      ("Zone I", [("Unskilled", 452), ("Semi-skilled", 462), ("Skilled", 474)]),
      ("Zone II", [("Unskilled", 441), ("Semi-skilled", 452), ("Skilled", 462)])] for c, b in rs],
  "note": "Zone I is the area within Municipal Corporations, Municipalities, Urban Development Authorities and Nagar Palikas; Zone II is the rest of the state. The order fixes daily rates; monthly figures here are the daily total multiplied by 26. Brick manufacturing, zari, readymade garments, salt pans, tobacco and bidi, and agriculture have separate basic rates and a different special allowance, and are not shown here.",
}

def mp_rows(group, data):
    return [dict(group=group, cat=c, basic=b, vda=v, monthly=b + v, daily=d, hourly=hr(b + v)) for c, b, v, d in data]

MP = {
  "name": "Madhya Pradesh", "slug": "madhya-pradesh", "effective": "1 October 2026", "verified": CHECKED, "employment": "Scheduled employments",
  "authority": "Office of the Labour Commissioner, Madhya Pradesh, Indore",
  "notification": "Notifications No. 22283 and 22284 dated 30 September 2026: minimum wages and variable dearness allowance for 1 October 2026 to 31 March 2027",
  "source": "https://www.sgcms.com/regulatory-updates/wp-content/uploads/2026/10/Madhya-Pradesh-Minimum-Wages-VDA-Revised-Rates-Effective-01.10.2026-to-31.03.2027.pdf",
  "sourceLabel": "Copy of the Labour Commissioner's notifications of 30 September 2026 (hosted by SGCMS)", "status": "official",
  "cols": [col("group", "Employments", "text"), col("cat", "Skill category", "text"), col("basic", "Basic wage (₹/month)"), col("vda", "VDA (₹/month)"), col("monthly", "Minimum wage (₹/month)"), col("daily", "Per day (₹)"), col("hourly", "Hourly (÷ 208)")],
  "rows": mp_rows("67 scheduled employments", [("Unskilled", 9575, 3000, 484), ("Semi-skilled", 10571, 3000, 522), ("Skilled", 12294, 3000, 588), ("Highly skilled", 13919, 3000, 651)])
          + mp_rows("Textile, made-ups, apparel and footwear", [("Unskilled", 6500, 4450, 421), ("Semi-skilled", 7057, 4750, 454), ("Skilled", 8435, 4750, 507), ("Highly skilled", 9735, 4750, 557)]),
  "note": "Daily rates are the rounded figures printed in the notification. The first group is the 67 notified employments under the 4 March 2024 revision; textile and made-ups, woven, knitted and technical textile apparel, and footwear manufacture have their own rates. Agriculture, bidi and agarbatti employments are notified separately and are not shown here.",
}

ODISHA = {
  "name": "Odisha", "slug": "odisha", "effective": "1 October 2026", "verified": CHECKED, "employment": "All scheduled employments",
  "authority": "Office of the Labour Commissioner, Odisha, Bhubaneswar",
  "notification": "Labour Commissioner's notification dated 8 October 2026 adding ₹6 a day variable dearness allowance from 1 October 2026",
  "source": "https://www.sgcms.com/regulatory-updates/wp-content/uploads/2026/10/Odisha_SMW_OCT26.pdf",
  "sourceLabel": "Copy of the Labour Commissioner's notification of 8 October 2026 (hosted by SGCMS)", "status": "official",
  "cols": [col("cat", "Skill category", "text"), col("prev", "Before 1 Oct 2026 (₹/day)"), col("daily", "Per day from 1 Oct 2026 (₹)"), col("monthly", "Per month, 26 days (₹)"), col("hourly", "Hourly (÷ 208)")],
  "rows": [dict(cat=c, prev=p, daily=d, monthly=d * 26, hourly=hr(d * 26)) for c, p, d in [("Unskilled", 472, 478), ("Semi-skilled", 522, 528), ("Skilled", 572, 578), ("Highly skilled", 622, 628)]],
  "note": "The notification fixes daily rates including variable dearness allowance; monthly figures here are the daily rate multiplied by 26.",
}

JHARKHAND = {
  "name": "Jharkhand", "slug": "jharkhand", "effective": "1 October 2026", "verified": CHECKED, "employment": "All employments",
  "authority": "Department of Labour, Employment, Training and Skill Development, Government of Jharkhand",
  "notification": "Notification No. 2/MW-2071/2010 (Part-3)-1603 dated 15 October 2026 under section 6 of the Code on Wages, 2019: VDA from 1 October 2026",
  "source": "https://www.sgcms.com/regulatory-updates/wp-content/uploads/2026/10/Jharkhand_Minimum-Wages-Notification-October-2026.pdf",
  "sourceLabel": "Copy of the Jharkhand notification of 15 October 2026 (hosted by SGCMS)", "status": "official",
  "cols": [col("cat", "Skill category", "text"), col("zone", "Area category", "text"), col("basic", "Basic wage (₹/month)"), col("vda", "VDA (₹/month)"), col("monthly", "Minimum wage (₹/month)"), col("daily", "Per day (₹)"), col("hourly", "Hourly (÷ 208)")],
  "rows": [dict(cat=c, zone=z, basic=b, vda=v, monthly=b + v, daily=d, hourly=hr(b + v)) for z, rs in [
      ("Category A", [("Unskilled", 12168, 1418, 523), ("Semi-skilled", 12766, 1487, 548), ("Skilled", 16822, 1960, 722), ("Highly skilled", 19396, 2260, 833)]),
      ("Category B", [("Unskilled", 11596, 1351, 498), ("Semi-skilled", 12168, 1418, 523), ("Skilled", 16042, 1869, 689), ("Highly skilled", 18512, 2157, 795)]),
      ("Category C", [("Unskilled", 11050, 1287, 475), ("Semi-skilled", 11596, 1351, 498), ("Skilled", 15288, 1781, 657), ("Highly skilled", 17628, 2054, 757)])] for c, b, v, d in rs],
  "note": "Category A: Ranchi, Chas, Dhanbad, Deoghar and Hazaribagh municipal corporations, the Jamshedpur notified area, Mango, Jugsalai and Adityapur. Category B: municipal areas of all other districts. Category C: the rest of the state.",
}

JURIS = [CENTRAL, DELHI, HARYANA, UP, PUNJAB, UTTARAKHAND, GUJARAT, MP, ODISHA, JHARKHAND]
STATES = JURIS[1:]
