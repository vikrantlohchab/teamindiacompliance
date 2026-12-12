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

DELHI = {
  "name": "Delhi", "slug": "delhi", "effective": "1 April 2025",
  "authority": "Office of the Commissioner (Labour), Government of NCT of Delhi",
  "notification": "Order F.No.(142)/02/MW/VII/Part file/211-241 dated 15 April 2025 (dearness allowance for 1 April 2025, CPI-IW 413.42)",
  "source": "https://labour.delhi.gov.in/sites/default/files/Labour/generic_multiple_files/da15april2025.pdf",
  "status": "official",
  "tables": [
    {"name": "Unskilled, semi-skilled and skilled (all scheduled employments)",
     "head": ["Category", "Rate on 1 Oct 2024 (₹/month)", "DA from 1 Apr 2025 (₹/month)", "From 1 Apr 2025 (₹/month)", "From 1 Apr 2025 (₹/day)"],
     "rows": [["Unskilled", 18066, 390, 18456, 710], ["Semi-skilled", 19929, 442, 20371, 784], ["Skilled", 21917, 494, 22411, 862]]},
    {"name": "Clerical and supervisory staff (all scheduled employments)",
     "head": ["Category", "Rate on 1 Oct 2024 (₹/month)", "DA from 1 Apr 2025 (₹/month)", "From 1 Apr 2025 (₹/month)", "From 1 Apr 2025 (₹/day)"],
     "rows": [["Non-matriculates", 19929, 442, 20371, 784], ["Matriculates but not graduates", 21917, 494, 22411, 862], ["Graduates and above", 23836, 520, 24356, 937]]},
  ],
  "checks": [("Unskilled", 18456), ("Semi-skilled", 20371), ("Skilled", 22411), ("Clerical: non-matriculates", 20371), ("Clerical: matriculates", 22411), ("Clerical: graduates and above", 24356)],
  "earlier": [{"id": "2024-10-01", "label": "1st Oct, 2024", "effective": "1 October 2024",
               "note": "Rates in force before the 1 April 2025 dearness allowance, as shown in the Delhi Labour Commissioner's order dated 15 April 2025.",
               "rows": [["Unskilled", 18066], ["Semi-skilled", 19929], ["Skilled", 21917], ["Non-matriculates", 19929], ["Matriculates but not graduates", 21917], ["Graduates and above", 23836]]}],
  "note": "Delhi revises dearness allowance on 1 April and 1 October, based on six-monthly CPI-IW averages. The latest order published on the Delhi Labour Department website when we last checked is the one above. Check labour.delhi.gov.in for any newer order before applying a figure.",
}

HARYANA = {
  "name": "Haryana", "slug": "haryana", "effective": "1 April 2026",
  "authority": "Labour Department, Government of Haryana",
  "notification": "Notification dated 9 April 2026 fixing minimum rates of wages (effective 1 April 2026)",
  "source": "https://storage.hrylabour.gov.in/uploads/labour_laws/Y2026/Oct/W1/D05/1791186016.pdf",
  "sourceLabel": "Labour Commissioner Haryana, circular dated 5 October 2026 (confirms the 9 April 2026 notification and directs its implementation)",
  "status": "reported",
  "tables": [
    {"name": "Minimum rates of wages", "head": ["Category", "₹ per month", "₹ per day"],
     "rows": [["Unskilled", "15,220.71", "585.41"], ["Semi-skilled", "16,780.74", "645.41"], ["Skilled", "18,500.81", "711.56"], ["Highly skilled", "19,425.85", "747.14"]]},
  ],
  "checks": [("Unskilled", 15220.71), ("Semi-skilled", 16780.74), ("Skilled", 18500.81), ("Highly skilled", 19425.85)],
  "note": "These figures are as consistently reported in published summaries of the 9 April 2026 notification. The official Labour Commissioner circular above confirms the notification exists and must be implemented in all establishments, including petty establishments, but we have not yet attached the gazette copy with the rate table. Confirm with the Haryana Labour Department before relying on a figure.",
}

UP = {
  "name": "Uttar Pradesh", "slug": "uttar-pradesh", "effective": "1 April 2026 (reported)",
  "authority": "Labour Department, Government of Uttar Pradesh",
  "notification": "Notification reported as No. 374/36-2-2026-2041256 dated 17 April 2026, revising minimum wages from 1 April 2026",
  "source": "http://uplabour.gov.in/LC/DynamicPages/Go.aspx",
  "sourceLabel": "UP Labour Department: government orders",
  "status": "pending", "tables": [], "checks": [],
  "note": "Published summaries disagree on how the rates are tiered by district, and we could not open the official notification to confirm the category-wise rates. We are therefore not publishing UP figures yet. Please check the UP Labour Department site for the notification that applies to your district.",
}

JURIS = [CENTRAL, DELHI, HARYANA, UP]
