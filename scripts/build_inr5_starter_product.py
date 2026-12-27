"""
Build the ₹5 Starter Edition 1-Page Executive Quick-Sheet PDF + add to BharatLens-Web store_catalog.json
"""
import json, os, shutil
from playwright.sync_api import sync_playwright

WEB = r"C:\Users\HP\.gemini\antigravity\scratch\BharatLens-Web"
OUT_PDF = os.path.join(WEB, "notes", "BharatLens_India_2026_Executive_Quick_Sheet_INR5.pdf")
TMP_HTML = os.path.join(WEB, "notes", "_tmp_inr5_sheet.html")

html = """<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"/>
<link href="https://fonts.googleapis.com/css2?family=Outfit:wght@700;800;900&family=Noto+Sans:wght@400;600;700;800&display=swap" rel="stylesheet"/>
<style>
@page{size:A4;margin:0;} *{box-sizing:border-box;margin:0;padding:0;}
body{width:210mm;height:297mm;font-family:'Noto Sans',sans-serif;background:#FAF8F5;color:#0F172A;padding:12mm 14mm;display:flex;flex-direction:column;justify-content:space-between;-webkit-print-color-adjust:exact;print-color-adjust:exact;}
.hdr{background:#0B2545;color:#FFF;padding:14px 18px;border-radius:10px;display:flex;justify-content:space-between;align-items:center;}
.brand{font-family:'Outfit',sans-serif;font-size:17pt;font-weight:900;color:#FACC15;letter-spacing:1.2px;}
.tag{font-size:8.5pt;font-weight:800;background:rgba(56,189,248,0.2);border:1px solid #38BDF8;color:#7DD3FC;padding:4px 10px;border-radius:99px;}
h1{font-family:'Outfit',sans-serif;font-size:20pt;font-weight:900;color:#0B2545;margin:10px 0 4px;}
.sub{font-size:9.2pt;color:#475569;margin-bottom:10px;}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:9px;}
.card{background:#FFF;border:1.5px solid #CBD5E1;border-left:5px solid #D97706;border-radius:8px;padding:10px 12px;}
.card.blue{border-left-color:#0284C7;} .card.green{border-left-color:#059669;} .card.navy{border-left-color:#0B2545;}
.ct{font-family:'Outfit',sans-serif;font-size:10.5pt;font-weight:800;color:#0B2545;}
.cv{font-family:'Outfit',sans-serif;font-size:14pt;font-weight:900;color:#B45309;margin:2px 0;}
.card.blue .cv{color:#0369A1;} .card.green .cv{color:#047857;} .card.navy .cv{color:#0F172A;}
.cd{font-size:8.1pt;color:#334155;line-height:1.42;}
.box{background:#0B2545;color:#E2E8F0;border-radius:9px;padding:11px 14px;margin-top:10px;font-size:8.4pt;line-height:1.5;}
.box strong{color:#FACC15;}
.foot{display:flex;justify-content:space-between;border-top:1.5px solid #CBD5E1;padding-top:6px;font-size:7.8pt;color:#64748B;font-weight:700;}
</style></head><body>
<div>
  <div class="hdr"><span class="brand">BHARAT LENS HQ</span><span class="tag">EXECUTIVE QUICK-SHEET • ₹5 STARTER EDITION</span></div>
  <h1>India 2026 Strategic Intelligence Cheat-Sheet</h1>
  <div class="sub">8 Verified Flagship Programs Shaping India's Infrastructure, Sovereign AI, Defense &amp; Global Trade (Dual INR / USD Boardroom Brief)</div>
  <div class="grid">
    <div class="card"><div class="ct">1. Ganga Expressway + IAF Runway</div><div class="cv">594 km • ₹36,230 Cr (~$4.3B)</div><div class="cd">Links 12 UP districts (Meerut–Prayagraj); cuts transit 50% (12h→6h); 3.5-km Shahjahanpur emergency fighter airstrip for IAF Rafale &amp; Su-30MKI.</div></div>
    <div class="card blue"><div class="ct">2. IndiaAI Mission Sovereign Compute</div><div class="cv">38,000+ GPUs @ ₹65/hr (~$0.78)</div><div class="cd">Subsidized AI compute for startups &amp; labs; BharatGen/EKA-1 sovereign models; AIKosh national dataset &amp; BHASHINI 22-language voice layer.</div></div>
    <div class="card green"><div class="ct">3. Biopharma SHAKTI Mission</div><div class="cv">₹10,000 Cr (~$1.2B)</div><div class="cd">Shifts India from generic drugs to high-margin biologics, biosimilars &amp; mRNA platforms; 3 new NIPERs + 1,000+ clinical trial sites.</div></div>
    <div class="card navy"><div class="ct">4. Vadhavan Mega Deep-Draft Port</div><div class="cv">₹76,220 Cr (~$9.1B) • 23.2M TEU</div><div class="cd">20m natural draft in Maharashtra; handles 24,000-TEU mega-ships; anchor maritime gateway for the India–Middle East–Europe Corridor (IMEC).</div></div>
    <div class="card blue"><div class="ct">5. Mumbai–Ahmedabad Bullet Train</div><div class="cv">508 km • 320 km/h • 7 km Undersea</div><div class="cd">India's first Shinkansen high-speed rail corridor including a 21-km Thane Creek tunnel (7 km undersea); slashes travel time to ~2 hours.</div></div>
    <div class="card"><div class="ct">6. DRDO Project Kusha (Indigenous S-400)</div><div class="cv">350 km Range • 3-Tier LR-SAM</div><div class="cd">Indigenous long-range surface-to-air missile shield designed to intercept stealth fighters, AWACS, and hypersonic cruise missiles.</div></div>
    <div class="card green"><div class="ct">7. India's First Hydrogen Train</div><div class="cv">1,200 HP • Zero CO2 Emissions</div><div class="cd">89-km Jind–Sonipat corridor in Haryana; world's highest-power broad-gauge hydrogen fuel-cell trainset built at ICF Chennai.</div></div>
    <div class="card navy"><div class="ct">8. ISRO Bharatiya Antariksh Station</div><div class="cv">400 km LEO • Target 2028–2035</div><div class="cd">5-module indigenous orbital station (52 tonnes) following Gaganyaan human spaceflight &amp; Chandrayaan-4 lunar sample return.</div></div>
  </div>
  <div class="box">
    <strong>Why Readers Upgrade to Full 6-Page ₹29 Global Dossiers:</strong> Each full BharatLens HQ Dossier adds 3 vector SVG charts, a 3-vector Strategic Risk Radar, 2026–2030 Global ROI Forecasts, 12 Boardroom KPIs, and verified primary source citations (PIB, MeitY, UPEIDA, ISRO, DRDO). Explore all full reports at <strong>https://bharatlenshq.com/#store</strong>.
  </div>
</div>
<div class="foot"><span>© 2026 BharatLens HQ (bharatlenshq.com) • Verified Primary Sources: PIB / MeitY / ISRO / UPEIDA</span><span>Edition: Dec 2026 • Starter ₹5</span></div>
</body></html>"""

with open(TMP_HTML, "w", encoding="utf-8") as f:
    f.write(html)

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page()
    pg.goto("file:///" + TMP_HTML.replace("\\", "/"), wait_until="networkidle")
    pg.pdf(path=OUT_PDF, format="A4", print_background=True)
    b.close()
os.remove(TMP_HTML)
print("INR5_PDF_OK:", OUT_PDF, os.path.getsize(OUT_PDF), "bytes")

# Insert ₹5 Starter product at top of store_catalog.json
cat_path = os.path.join(WEB, "data", "store_catalog.json")
cat = json.load(open(cat_path, encoding="utf-8"))
prod = {
    "id": "note-starter-india-2026-quick-sheet-inr5",
    "title": "India 2026 Strategic Quick-Sheet — 1-Page Executive Cheat-Sheet (Starter Edition)",
    "titleHi": "भारत 2026 स्ट्रैटेजिक क्विक-शीट — 1-पेज एग्जीक्यूटिव चीट-शीट (₹5 स्टार्टर एडिशन)",
    "category": "soft-digital",
    "categoryName": "Soft Digital Products",
    "type": "Soft Digital PDF",
    "price": 5,
    "priceInr": 5,
    "mrp": 29,
    "mrpInr": 29,
    "badge": "₹5 Starter Offer",
    "pages": "1 Page • A4 Executive Cheat-Sheet",
    "file": "/notes/BharatLens_India_2026_Executive_Quick_Sheet_INR5.pdf",
    "fileUrl": "/notes/BharatLens_India_2026_Executive_Quick_Sheet_INR5.pdf",
    "cover": "/assets/covers/d5l3_ganga_expressway_cover.jpg",
    "date": "2026-12-27",
    "keywords": ["india 2026", "quick sheet", "cheat sheet", "5 rupees", "starter", "ganga expressway", "indiaai", "bullet train", "kusha", "bas 2035"],
    "summary": "Crisp 1-page Economist-style executive cheat-sheet summarizing India's top 8 flagship 2026 programs (Ganga Expressway, IndiaAI GPUs, Biopharma SHAKTI, Vadhavan Port, Bullet Train, Project Kusha, Hydrogen Train & BAS-2035) with dual INR/USD data."
}
cat["products"] = [p for p in cat.get("products", []) if p.get("id") != prod["id"]]
cat["products"].insert(0, prod)
cat["store"]["lastUpdated"] = "2026-12-27T08:15:00+05:30"
with open(cat_path, "w", encoding="utf-8") as f:
    json.dump(cat, f, ensure_ascii=False, indent=2)
print("STORE_CATALOG_UPDATED_INR5_OK")
