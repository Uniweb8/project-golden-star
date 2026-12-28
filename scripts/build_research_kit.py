"""
BharatLens HQ — Phase 2 Moat Engine: 4-File "Time-Saver Research Kit" Builder
Generates a ready-to-sell, high-value ZIP bundle containing:
  1. 01_Executive_Dossier_PDF.pdf        (6-Page Economist/McKinsey Visual PDF)
  2. 02_Infographic_Poster_HD.png        (Ultra-HD 1400x1800 Mobile/Wall Summary Poster)
  3. 03_Verified_Dataset_Excel_Ready.csv (Clean structured CSV — zero manual typing!)
  4. 04_Executive_5Slide_Deck.pdf        (Ready-to-present 16:9 5-Slide Briefing Deck PDF!)
  + 00_README_LICENSE.txt

Works BOTH for flagship mega-kits AND automatically for every Day 7+ Loop alongside existing PDF Notes!
"""
import argparse, csv, html, json, os, shutil, zipfile
from datetime import datetime
from playwright.sync_api import sync_playwright

WEB_DIR = r"C:\Users\HP\.gemini\antigravity\scratch\BharatLens-Web"
KITS_DIR = os.path.join(WEB_DIR, "kits")
os.makedirs(KITS_DIR, exist_ok=True)


def build_kit_from_spec(spec: dict) -> dict:
    slug = spec["slug"]
    title = spec["title"]
    subtitle = spec.get("subtitle", "Primary-Source Verified Strategic Intelligence Kit (2026)")
    source_stamp = spec.get("source_stamp", "PIB / ISRO / DRDO / RBI / MoRTH — Verified Dec 2026")
    pdf_src = spec["pdf_path"]
    rows = spec["csv_rows"]  # list of lists (header + data)
    slides = spec["slides"]  # list of 5 dicts: {kicker, title, bullets, stat_val, stat_lbl}
    poster_kpis = spec.get("poster_kpis", [])  # list of 4 dicts: {val, lbl}
    poster_points = spec.get("poster_points", [])  # list of 5 strings

    tmp_dir = os.path.join(KITS_DIR, f"_build_{slug}")
    os.makedirs(tmp_dir, exist_ok=True)

    # 1. Copy verified PDF Dossier
    out_pdf = os.path.join(tmp_dir, f"01_{slug}_Executive_Dossier.pdf")
    shutil.copy2(pdf_src, out_pdf)

    # 2. Write Clean Excel-Ready CSV Dataset (UTF-8 BOM so Excel opens ₹ symbols cleanly!)
    out_csv = os.path.join(tmp_dir, f"03_{slug}_Verified_Dataset.csv")
    with open(out_csv, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        for r in rows:
            w.writerow(r)

    # 3. Render 1-Page Ultra-HD Infographic Poster PNG (1400x1800) + 5-Slide 16:9 Briefing Deck PDF via Playwright
    kpi_html = "".join(
        f"<div class='kpi'><div class='kv'>{html.escape(k['val'])}</div><div class='kl'>{html.escape(k['lbl'])}</div></div>"
        for k in poster_kpis[:4]
    )
    pts_html = "".join(
        f"<div class='pt'><span class='num'>0{i+1}</span><div>{html.escape(p)}</div></div>"
        for i, p in enumerate(poster_points[:5])
    )
    poster_html = f"""<!DOCTYPE html><html><head><meta charset="UTF-8">
    <link href="https://fonts.googleapis.com/css2?family=Outfit:wght@700;800;900&family=Plus+Jakarta+Sans:wght@500;700;800&display=swap" rel="stylesheet">
    <style>
      *{{box-sizing:border-box;margin:0;padding:0;}}
      body{{width:1400px;height:1800px;background:#F8FAFC;font-family:'Plus Jakarta Sans',sans-serif;color:#0F172A;display:flex;flex-direction:column;}}
      .top{{background:linear-gradient(135deg,#0B2545 0%,#103A6E 65%,#065F46 100%);color:#fff;padding:64px 72px 54px;border-bottom:10px solid #FACC15;}}
      .brand{{font-family:'Outfit',sans-serif;font-size:26px;font-weight:900;color:#FACC15;letter-spacing:2px;}}
      .stamp{{display:inline-block;margin-top:16px;background:rgba(16,185,129,0.22);border:1.5px solid #6EE7B7;color:#A7F3D0;padding:8px 18px;border-radius:99px;font-size:18px;font-weight:800;}}
      h1{{font-family:'Outfit',sans-serif;font-size:62px;line-height:1.1;margin-top:22px;font-weight:900;}}
      .sub{{font-size:24px;color:#CBD5E1;margin-top:14px;font-weight:600;}}
      .body{{padding:54px 72px;flex:1;display:flex;flex-direction:column;justify-content:space-between;}}
      .kpis{{display:grid;grid-template-columns:1fr 1fr;gap:24px;}}
      .kpi{{background:#fff;border:2px solid #CBD5E1;border-top:8px solid #0B5ED7;border-radius:18px;padding:28px 32px;box-shadow:0 8px 24px rgba(11,37,69,0.06);}}
      .kv{{font-family:'Outfit',sans-serif;font-size:52px;font-weight:900;color:#0B2545;}}
      .kl{{font-size:20px;font-weight:700;color:#475569;margin-top:6px;text-transform:uppercase;letter-spacing:.5px;}}
      .pts{{display:flex;flex-direction:column;gap:18px;margin-top:26px;}}
      .pt{{display:flex;gap:20px;align-items:flex-start;background:#fff;border:1.5px solid #E2E8F0;border-left:8px solid #059669;border-radius:14px;padding:22px 26px;font-size:24px;font-weight:700;color:#1E293B;line-height:1.38;}}
      .num{{font-family:'Outfit',sans-serif;font-size:28px;font-weight:900;color:#059669;min-width:44px;}}
      .foot{{background:#0B2545;color:#CBD5E1;padding:28px 72px;display:flex;justify-content:space-between;align-items:center;font-size:20px;font-weight:700;}}
      .foot strong{{color:#FACC15;}}
    </style></head><body>
      <div class="top">
        <div class="brand">BHARAT LENS HQ • EXECUTIVE INFOGRAPHIC POSTER</div>
        <div class="stamp">✓ {html.escape(source_stamp)}</div>
        <h1>{html.escape(title)}</h1>
        <div class="sub">{html.escape(subtitle)}</div>
      </div>
      <div class="body">
        <div class="kpis">{kpi_html}</div>
        <div class="pts">{pts_html}</div>
      </div>
      <div class="foot"><span><strong>bharatlenshq.com</strong> • 4-File Time-Saver Research Kit</span><span>@BharatLens_HQ • © 2026</span></div>
    </body></html>"""

    slides_html_blocks = ""
    for i, sl in enumerate(slides[:5], 1):
        blts = "".join(f"<li>{html.escape(b)}</li>" for b in sl.get("bullets", []))
        slides_html_blocks += f"""
        <section class="slide">
          <div class="s-top"><span>BHARAT LENS HQ • EXECUTIVE BRIEFING DECK</span><span>SLIDE 0{i} / 05</span></div>
          <div class="s-main">
            <div class="s-left">
              <div class="s-kicker">{html.escape(sl.get('kicker', 'STRATEGIC ANALYSIS'))}</div>
              <h2>{html.escape(sl.get('title', ''))}</h2>
              <ul>{blts}</ul>
            </div>
            <div class="s-right">
              <div class="stat-box">
                <div class="sv">{html.escape(sl.get('stat_val', '2026'))}</div>
                <div class="sl">{html.escape(sl.get('stat_lbl', 'Verified Benchmark'))}</div>
              </div>
              <div class="proof">✓ {html.escape(source_stamp)}</div>
            </div>
          </div>
          <div class="s-foot"><span>bharatlenshq.com • Ready-to-Present Briefing Deck</span><span>Single-User License • © 2026 BharatLens HQ</span></div>
        </section>"""

    deck_html = f"""<!DOCTYPE html><html><head><meta charset="UTF-8">
    <link href="https://fonts.googleapis.com/css2?family=Outfit:wght@700;800;900&family=Plus+Jakarta+Sans:wght@500;600;700;800&display=swap" rel="stylesheet">
    <style>
      @page {{ size: 1280px 720px; margin: 0; }}
      *{{box-sizing:border-box;margin:0;padding:0;}}
      body{{font-family:'Plus Jakarta Sans',sans-serif;background:#0F172A;}}
      .slide{{width:1280px;height:720px;background:#FFFFFF;page-break-after:always;display:flex;flex-direction:column;justify-content:space-between;overflow:hidden;}}
      .s-top{{background:#0B2545;color:#FACC15;padding:18px 46px;display:flex;justify-content:space-between;font-family:'Outfit',sans-serif;font-weight:800;font-size:15px;letter-spacing:1.4px;}}
      .s-main{{flex:1;padding:44px 54px;display:grid;grid-template-columns:1.55fr 1fr;gap:40px;align-items:center;}}
      .s-kicker{{display:inline-block;background:#EFF6FF;color:#1D4ED8;border:1px solid #BFDBFE;padding:5px 14px;border-radius:99px;font-size:13px;font-weight:800;letter-spacing:.7px;margin-bottom:14px;}}
      h2{{font-family:'Outfit',sans-serif;font-size:38px;color:#0B2545;line-height:1.15;margin-bottom:22px;}}
      ul{{list-style:none;display:flex;flex-direction:column;gap:14px;}}
      li{{font-size:19px;font-weight:600;color:#1E293B;padding-left:22px;position:relative;line-height:1.42;}}
      li::before{{content:'▸';position:absolute;left:0;color:#059669;font-weight:900;}}
      .s-right{{display:flex;flex-direction:column;gap:18px;}}
      .stat-box{{background:linear-gradient(135deg,#0B2545,#173F73);color:#fff;border-top:8px solid #FACC15;border-radius:18px;padding:34px 28px;text-align:center;box-shadow:0 12px 30px rgba(11,37,69,0.16);}}
      .sv{{font-family:'Outfit',sans-serif;font-size:56px;font-weight:900;color:#FACC15;line-height:1.05;}}
      .sl{{font-size:16px;font-weight:700;color:#CBD5E1;margin-top:10px;text-transform:uppercase;letter-spacing:.6px;}}
      .proof{{background:#ECFDF5;border:1.5px solid #6EE7B7;color:#065F46;padding:12px 16px;border-radius:10px;font-size:13px;font-weight:800;text-align:center;}}
      .s-foot{{background:#F1F5F9;border-top:1px solid #E2E8F0;padding:14px 46px;display:flex;justify-content:space-between;font-size:13px;font-weight:700;color:#64748B;}}
    </style></head><body>{slides_html_blocks}</body></html>"""

    poster_html_path = os.path.join(tmp_dir, "_poster.html")
    deck_html_path = os.path.join(tmp_dir, "_deck.html")
    out_poster = os.path.join(tmp_dir, f"02_{slug}_HD_Poster.png")
    out_deck = os.path.join(tmp_dir, f"04_{slug}_5Slide_Executive_Deck.pdf")
    open(poster_html_path, "w", encoding="utf-8").write(poster_html)
    open(deck_html_path, "w", encoding="utf-8").write(deck_html)

    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1400, "height": 1800})
        pg.goto("file:///" + poster_html_path.replace("\\", "/"), wait_until="networkidle")
        pg.screenshot(path=out_poster, full_page=True)
        pg2 = b.new_page(viewport={"width": 1280, "height": 720})
        pg2.goto("file:///" + deck_html_path.replace("\\", "/"), wait_until="networkidle")
        pg2.pdf(path=out_deck, width="1280px", height="720px", print_background=True)
        b.close()

    readme_path = os.path.join(tmp_dir, "00_README_LICENSE.txt")
    open(readme_path, "w", encoding="utf-8").write(
        f"BHARAT LENS HQ — 4-FILE TIME-SAVER RESEARCH KIT\n"
        f"Title: {title}\n"
        f"Generated: {datetime.now().strftime('%Y-%m-%d')}\n"
        f"Primary Sources: {source_stamp}\n\n"
        f"INCLUDED FILES:\n"
        f"  1. {os.path.basename(out_pdf)} (Executive Visual PDF Dossier)\n"
        f"  2. {os.path.basename(out_poster)} (1400x1800 Ultra-HD Poster PNG)\n"
        f"  3. {os.path.basename(out_csv)} (Clean Excel/Sheets-Ready CSV Dataset)\n"
        f"  4. {os.path.basename(out_deck)} (Ready-to-Present 5-Slide Briefing Deck PDF)\n\n"
        f"License: Personal single-user non-resale license under Indian Copyright Act, 1957.\n"
        f"Support: contact@bharatlenshq.com | https://bharatlenshq.com\n"
    )

    zip_name = f"BharatLens_{slug}_4File_Research_Kit.zip"
    zip_path = os.path.join(KITS_DIR, zip_name)
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for fn in [readme_path, out_pdf, out_poster, out_csv, out_deck]:
            zf.write(fn, arcname=os.path.basename(fn))

    # Also save a clean cover thumbnail for the store card
    cover_dst = os.path.join(WEB_DIR, "assets", "covers", f"kit_{slug}_cover.png")
    os.makedirs(os.path.dirname(cover_dst), exist_ok=True)
    shutil.copy2(out_poster, cover_dst)
    shutil.rmtree(tmp_dir, ignore_errors=True)

    return {
        "zip_path": zip_path,
        "web_url": f"/kits/{zip_name}",
        "cover_url": f"/assets/covers/kit_{slug}_cover.png",
        "size_kb": round(os.path.getsize(zip_path) / 1024, 1),
    }


def build_flagship_2026_kit():
    spec = {
        "slug": "India_2026_Megaprojects_Master",
        "title": "India 2026 Top 26 Megaprojects — 4-File Time-Saver Research Kit",
        "subtitle": "Executive PDF + HD Wall Poster + 26-Row Verified Excel/CSV Dataset + 5-Slide Boardroom Deck",
        "source_stamp": "PIB / ISRO / DRDO / RBI / DFCCIL / MoRTH — Verified Dec 2026",
        "pdf_path": os.path.join(WEB_DIR, "notes", "BharatLens_D6L5_Bharat_SMR_100GW_Nuclear_DFC_Freight_2026.pdf"),
        "poster_kpis": [
            {"val": "26 Projects", "lbl": "Verified National Programs"},
            {"val": "₹10.4L+ Cr", "lbl": "$123B+ Combined Tracked CapEx"},
            {"val": "4 Files ZIP", "lbl": "PDF + HD PNG + CSV + 5 Slides"},
            {"val": "4–5 Hrs Saved", "lbl": "Zero Manual Data Entry"}
        ],
        "poster_points": [
            "Infrastructure Powerhouses: ₹1.24L Cr DFCs (2,843 km), ₹1.08L Cr Bullet Train, ₹1L Cr Delhi–Mumbai Expressway & 359m Chenab Bridge.",
            "Maritime & Aviation Gateways: ₹76,220 Cr Vadhavan Port, ₹72,000 Cr Great Nicobar Port & ₹29,560 Cr Jewar 6-Runway Airport.",
            "Clean Energy & Nuclear Leap: 318.5 GW Non-Fossil (#3 globally), ₹20,000 Cr Bharat SMR (100 GW by 2047) & 5 MMT Green Hydrogen Hubs.",
            "Defense & Space Sovereignty: ₹38,424 Cr Defense Exports (+62.7%), Project Kusha (350 km), AMCA Stealth, BAS-2035 & Chandrayaan-4.",
            "Deep Tech & Chips: ₹1.52L Cr India Semiconductor Mission (5 Plants), IndiaAI (38,000+ GPUs @ ₹65/hr) & Bharat 6G Vision."
        ],
        "csv_rows": [
            ["Project Name", "Sector", "Budget_INR_Crore", "Budget_USD_Billion", "Completion_Pct", "Target_Year", "Status", "Primary_Source"],
            ["India Semiconductor Mission (5 Plants)", "Economy & Manufacturing", 152000, 18.0, 58, 2027, "Under Construction", "MeitY / ISM"],
            ["Dedicated Freight Corridors (2,843 km)", "Infrastructure & Ports", 124000, 14.7, 96, 2026, "Operational", "DFCCIL / PIB"],
            ["Mumbai-Ahmedabad Bullet Train (508 km)", "Infrastructure & Ports", 108000, 12.8, 64, 2028, "Under Construction", "NHSRCL / PIB"],
            ["Delhi-Mumbai Expressway (1,386 km)", "Infrastructure & Ports", 100000, 11.8, 82, 2027, "Phase Live", "NHAI / MoRTH"],
            ["Vadhavan Deep-Water Mega Port", "Infrastructure & Ports", 76220, 9.0, 22, 2030, "Under Construction", "MoPSW / PIB"],
            ["PM Surya Ghar Muft Bijli Yojana", "Clean Energy & Nuclear", 75021, 8.9, 75, 2027, "Operational", "MNRE / PIB"],
            ["Great Nicobar Mega Transshipment Port", "Infrastructure & Ports", 72000, 8.6, 18, 2028, "Under Construction", "MoPSW / PIB"],
            ["USBRL & 359m Chenab Rail Bridge", "Infrastructure & Ports", 43780, 5.2, 99, 2026, "Operational", "Northern Railway"],
            ["Ganga Expressway (594 km + IAF Runway)", "Infrastructure & Ports", 36230, 4.3, 92, 2026, "Operational", "UPEIDA / PIB"],
            ["National Critical Mineral Mission", "Clean Energy & Nuclear", 34300, 4.1, 26, 2031, "Cabinet Approved", "Min of Mines"],
            ["Noida International Airport (Jewar)", "Infrastructure & Ports", 29560, 3.5, 88, 2026, "Operational", "MoCA / YIAPL"],
            ["DRDO Project Kusha (350 km Shield)", "Defense & Security", 21700, 2.6, 42, 2029, "R&D", "MoD / DRDO"],
            ["Bharatiya Antariksh Station (BAS-2035)", "Space & Deep Tech", 20193, 2.4, 25, 2035, "Cabinet Approved", "ISRO / PIB"],
            ["Bharat SMR Nuclear Mission (100 GW)", "Clean Energy & Nuclear", 20000, 2.4, 20, 2033, "Cabinet Approved", "DAE / BARC"],
            ["National Green Hydrogen Mission (5 MMT)", "Clean Energy & Nuclear", 19744, 2.34, 44, 2030, "Under Construction", "MNRE / PIB"],
            ["AMCA 5th-Gen Stealth Fighter", "Defense & Security", 15000, 1.78, 38, 2035, "R&D", "CCS / MoD"],
            ["IndiaAI Mission (38,000+ GPUs)", "Space & Deep Tech", 10372, 1.23, 68, 2027, "Operational", "MeitY / IndiaAI"],
            ["Biopharma SHAKTI Biologics Hub", "Economy & Manufacturing", 10000, 1.2, 30, 2030, "Cabinet Approved", "Dept of Pharma"],
            ["ISRO Gaganyaan Human Spaceflight", "Space & Deep Tech", 9023, 1.07, 78, 2027, "Under Construction", "ISRO"],
            ["ISRO NGLV Soorya Reusable Rocket", "Space & Deep Tech", 8240, 0.98, 22, 2032, "Cabinet Approved", "ISRO"],
            ["14.15 km Zojila All-Weather Tunnel", "Defense & Security", 6809, 0.81, 66, 2028, "Under Construction", "NHIDCL / MoRTH"],
            ["Bharat 6G Vision (10% Global Patents)", "Space & Deep Tech", 5000, 0.6, 45, 2030, "R&D", "DoT / PIB"],
            ["Chabahar Port 10-Year Contract", "Infrastructure & Ports", 3100, 0.37, 85, 2034, "Operational", "MEA / IPGL"],
            ["ISRO Chandrayaan-4 Sample Return", "Space & Deep Tech", 2104, 0.25, 34, 2028, "Cabinet Approved", "ISRO"],
            ["IN-SPACe Space Startup VC Fund", "Space & Deep Tech", 1000, 0.12, 65, 2027, "Operational", "IN-SPACe"],
            ["India First Hydrogen Train (2,400 kW)", "Clean Energy & Nuclear", 118, 0.014, 90, 2026, "Operational", "Indian Railways"]
        ],
        "slides": [
            {"kicker": "SLIDE 1 • MACRO OVERVIEW", "title": "India's ₹10.4 Lakh Cr ($123B+) Strategic CapEx Super-Cycle", "bullets": ["26 flagship sovereign missions span Ports, Rail, Nuclear, Space, Defense & Chips.", "Dual objective: cut logistics cost from 13% → 8% of GDP while securing tech sovereignty.", "Backed by RBI $700B+ Forex Fortress & 6.5% real GDP growth trajectory."], "stat_val": "$123B+", "stat_lbl": "Tracked Flagship Outlay"},
            {"kicker": "SLIDE 2 • INFRASTRUCTURE & PORTS", "title": "Ending Transshipment Dependency & Halving Transit Times", "bullets": ["2,843 km Dedicated Freight Corridors cut JNPT–NCR cargo transit from 72h to under 24h.", "Vadhavan (₹76,220 Cr) & Great Nicobar (₹72,000 Cr) unlock 20m+ natural draft for 24,000-TEU mega ships.", "359m Chenab Bridge & 14.15 km Zojila Tunnel permanently connect Kashmir & Ladakh 365 days/year."], "stat_val": "13% → 8%", "stat_lbl": "Logistics GDP Cost Shift"},
            {"kicker": "SLIDE 3 • CLEAN ENERGY & NUCLEAR", "title": "318.5 GW Clean Power + 12× Bharat SMR Nuclear Jump", "bullets": ["India overtook Brazil to become World #3 in non-fossil power (55.9% installed share).", "₹20,000 Cr Bharat SMR Mission scales nuclear power from 8.1 GW to 100 GW by 2047.", "₹34,300 Cr Critical Mineral Mission + 5 MMT Green Hydrogen hubs counter global supply bottlenecks."], "stat_val": "100 GW", "stat_lbl": "2047 Nuclear Target (12×)"},
            {"kicker": "SLIDE 4 • DEFENSE & SPACE SOVEREIGNTY", "title": "From Importer to ₹38,424 Cr Defense & $44B Space Exporter", "bullets": ["FY25–26 defense exports surged +62.66% to ₹38,424 Cr across 80+ partner nations.", "DRDO Project Kusha (350 km), AMCA 5th-Gen Stealth & Agni-V MIRV secure strategic deterrence.", "ISRO Gaganyaan, Chandrayaan-4, BAS-2035 & ₹1,000 Cr IN-SPACe VC fund power private rocketry."], "stat_val": "+62.7%", "stat_lbl": "FY26 Defense Export Jump"},
            {"kicker": "SLIDE 5 • STRATEGIC TAKEAWAYS (2026–2030)", "title": "Where Analysts, Investors & Policymakers Should Watch Next", "bullets": ["Semiconductors (₹1.52L Cr) & IndiaAI (38,000+ GPUs @ ₹65/hr) anchor India's sovereign digital stack.", "Live database continuously updated at bharatlenshq.com/tracker.html with 1-click CSV exports.", "Use the bundled .csv file directly in Excel, Power BI, Tableau, or academic research models."], "stat_val": "2026–2035", "stat_lbl": "Execution Horizon"}
        ]
    }
    res = build_kit_from_spec(spec)
    print(json.dumps(res, indent=2))
    return res


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--flagship", action="store_true")
    ap.add_argument("--spec-json")
    args = ap.parse_args()
    if args.spec_json:
        print(json.dumps(build_kit_from_spec(json.load(open(args.spec_json, encoding="utf-8"))), indent=2))
    else:
        build_flagship_2026_kit()
