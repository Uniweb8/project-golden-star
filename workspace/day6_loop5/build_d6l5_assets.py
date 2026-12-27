"""
Build Day 6 Loop 5 Complete Global Assets (Cycle #26 — Day 6 Final 5/5):
  1) 16:9 Website Covers for Articles #43 (Bharat SMR 100 GW Nuclear) & #44 (2,843 km Dedicated Freight Corridors)
  2) NEW Cyber-Emerald V3 IG/FB Cover (1080x1350) + Split X Card (1600x900)
  3) 6-Page Global Intelligence PDF #11 (₹19 Launch Offer — 100% International English!)
  4) web_articles_d6l5.json & store_product_d6l5.json
"""
import base64, json, os, shutil
from PIL import Image
from playwright.sync_api import sync_playwright

PROJ = r"C:\Users\HP\.gemini\antigravity\scratch\Project-Golden-Star"
WEB = r"C:\Users\HP\.gemini\antigravity\scratch\BharatLens-Web"
WORK = os.path.join(PROJ, "workspace", "day6_loop5")
PROD = os.path.join(WORK, "prod_v5")
OUT = os.path.join(PROJ, "workspace", "05_finished_good", "day6_loop5")
os.makedirs(OUT, exist_ok=True)


def make_16x9(src, dst):
    im = Image.open(src).convert("RGB")
    iw, ih = im.size; tw, th = 1280, 720
    if iw / ih > tw / th:
        nw = int(ih * tw / th); l = (iw - nw) // 2; im = im.crop((l, 0, l + nw, ih))
    else:
        nh = int(iw * th / tw); t = (ih - nh) // 2; im = im.crop((0, t, iw, t + nh))
    im.resize((tw, th), Image.LANCZOS).save(dst, "JPEG", quality=90)


def b64(p):
    return "data:image/jpeg;base64," + base64.b64encode(open(p, "rb").read()).decode("ascii")


def main():
    bg1 = os.path.join(PROD, "bg_1.jpg")
    bg4 = os.path.join(PROD, "bg_4.jpg")
    make_16x9(bg1, os.path.join(WEB, "assets", "covers", "d6l5_bharat_smr_nuclear_cover.jpg"))
    make_16x9(bg4, os.path.join(WEB, "assets", "covers", "d6l5_dedicated_freight_corridor_cover.jpg"))

    fonts = '<link href="https://fonts.googleapis.com/css2?family=Outfit:wght@700;800;900&family=Noto+Sans:wght@400;600;700;800&family=Noto+Sans+Devanagari:wght@600;700;800;900&display=swap" rel="stylesheet"/>'

    # 1. NEW Cyber-Emerald IG/FB Cover
    ig_html = os.path.join(WORK, "igfb_v3_d6l5.html")
    ig_png = os.path.join(OUT, "Bharat-SMR-100GW-V5-Emerald-IG-FB-Cover.png")
    open(ig_html, "w", encoding="utf-8").write(f"""<!DOCTYPE html><html lang="hi"><head><meta charset="UTF-8"/>{fonts}<style>
    *{{box-sizing:border-box;margin:0;padding:0;}} body{{width:1080px;height:1350px;background:#031412;color:#FFF;font-family:'Outfit','Noto Sans Devanagari',sans-serif;position:relative;overflow:hidden;}}
    .photo{{position:absolute;inset:0;background:url('{b64(bg1)}') center/cover no-repeat;filter:brightness(0.95) contrast(1.12);}}
    .grad{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(3,20,18,0.28) 0%,rgba(3,20,18,0.08) 36%,rgba(3,20,18,0.82) 66%,#031412 92%);}}
    .top-tag{{position:absolute;top:44px;left:48px;background:rgba(3,20,18,0.85);padding:10px 22px;border-radius:10px;border-left:5px solid #10B981;font-size:22px;font-weight:900;letter-spacing:2px;color:#A7F3D0;}}
    .bottom{{position:absolute;left:52px;right:52px;bottom:52px;}}
    .kicker{{font-size:22px;font-weight:900;color:#22D3EE;letter-spacing:2px;margin-bottom:14px;}}
    h1{{font-size:58px;font-weight:900;line-height:1.15;}}
    .hl{{background:#10B981;color:#021512;padding:2px 14px;border-radius:8px;display:inline-block;}}
    .sub{{font-size:26px;font-weight:700;color:#CBD5E1;margin-top:16px;line-height:1.4;}}
    .meta{{display:flex;justify-content:space-between;margin-top:26px;padding-top:18px;border-top:1.5px solid rgba(16,185,129,0.35);font-size:21px;font-weight:800;color:#A7F3D0;}}
    </style></head><body>
    <div class="photo"></div><div class="grad"></div><div class="top-tag">BHARAT LENS HQ</div>
    <div class="bottom">
      <div class="kicker">12× NUCLEAR LEAP • ₹20,000 Cr BHARAT SMR MISSION</div>
      <h1>8.1 GW से सीधे <span class="hl">100 GW Nuclear!</span></h1>
      <div class="sub">2033 तक 5 स्वदेशी SMRs + 2,843 km Dedicated Freight Corridors (Logistics 13% → 8%)</div>
      <div class="meta"><span>24/7 Zero-Carbon AI &amp; Industry Grid</span><span>bharatlenshq.com</span></div>
    </div></body></html>""")

    # 2. NEW Cyber-Emerald X 16:9 Editorial Split Card
    x_html = os.path.join(WORK, "x_card_v3_d6l5.html")
    x_png = os.path.join(OUT, "Bharat-SMR-100GW-V5-Emerald-X-Card.png")
    open(x_html, "w", encoding="utf-8").write(f"""<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"/>{fonts}<style>
    *{{box-sizing:border-box;margin:0;padding:0;}} body{{width:1600px;height:900px;background:#031412;color:#FFF;font-family:'Outfit','Noto Sans',sans-serif;display:flex;overflow:hidden;}}
    .left{{width:56%;padding:64px 58px;display:flex;flex-direction:column;justify-content:space-between;background:linear-gradient(145deg,#041F1B,#031412);}}
    .right{{width:44%;position:relative;background:url('{b64(bg1)}') center/cover no-repeat;}}
    .right::after{{content:'';position:absolute;inset:0;background:linear-gradient(90deg,#031412 0%,rgba(3,20,18,0.08) 34%);}}
    .badge{{display:inline-block;background:#10B981;color:#021512;font-weight:900;font-size:19px;padding:7px 16px;border-radius:8px;letter-spacing:1.4px;width:fit-content;}}
    h1{{font-size:54px;font-weight:900;line-height:1.12;margin:16px 0;}}
    .accent{{color:#34D399;}}
    .grid{{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:10px;}}
    .stat{{background:rgba(16,185,129,0.08);border:1px solid rgba(52,211,153,0.28);border-left:4px solid #22D3EE;border-radius:10px;padding:16px 18px;}}
    .stat .v{{font-size:34px;font-weight:900;color:#34D399;}}
    .stat .l{{font-size:16px;color:#CBD5E1;font-weight:600;margin-top:3px;}}
    .foot{{font-size:18px;color:#94A3B8;font-weight:700;display:flex;justify-content:space-between;border-top:1px solid rgba(52,211,153,0.22);padding-top:18px;}}
    </style></head><body>
    <div class="left">
      <div class="badge">BHARATLENS HQ • ENERGY &amp; FREIGHT INTELLIGENCE</div>
      <div>
        <h1>India's 12× Nuclear Leap: <span class="accent">100 GW SMR Mission</span> &amp; 2,843 km DFC</h1>
        <div class="grid">
          <div class="stat"><div class="v">₹20,000 Cr</div><div class="l">$2.4B Bharat SMR R&amp;D Mission</div></div>
          <div class="stat"><div class="v">100 GW</div><div class="l">2047 Clean Baseload Target (5 SMRs by 2033)</div></div>
          <div class="stat"><div class="v">2,843 km</div><div class="l">WDFC + EDFC Electric Freight Spine</div></div>
          <div class="stat"><div class="v">13% → 8%</div><div class="l">Logistics Cost Drop (% of GDP)</div></div>
        </div>
      </div>
      <div class="foot"><span>Sources: DAE • BARC • DFCCIL • Union Budget / PIB</span><span>bharatlenshq.com</span></div>
    </div>
    <div class="right"></div></body></html>""")

    # 3. 6-Page Global Intelligence PDF #11 (100% International English!)
    pdf_html = os.path.join(WORK, "global_dossier_d6l5.html")
    pdf_name = "BharatLens_D6L5_Bharat_SMR_100GW_Nuclear_DFC_Freight_2026.pdf"
    pdf_path = os.path.join(OUT, pdf_name)
    open(pdf_html, "w", encoding="utf-8").write(f"""<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"/>{fonts}<style>
    @page{{size:A4;margin:0;}} *{{box-sizing:border-box;margin:0;padding:0;}}
    body{{font-family:'Noto Sans',sans-serif;color:#0F172A;background:#fff;}}
    .page{{width:210mm;height:297mm;padding:18mm 18mm 16mm;page-break-after:always;display:flex;flex-direction:column;justify-content:space-between;}}
    .cover{{background:linear-gradient(155deg,#031412 0%,#06322B 60%,#0B4D42 100%);color:#fff;}}
    .kicker{{color:#34D399;font-family:'Outfit',sans-serif;font-weight:800;font-size:12px;letter-spacing:2px;}}
    .cover h1{{font-family:'Outfit',sans-serif;font-size:38px;line-height:1.14;margin:14px 0 16px;font-weight:900;}}
    .cover-img{{width:100%;height:92mm;object-fit:cover;border-radius:12px;border:2px solid rgba(52,211,153,0.45);margin:14px 0;}}
    .kpi-grid{{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin:14px 0;}}
    .kpi{{background:rgba(255,255,255,0.08);border:1px solid rgba(255,255,255,0.16);border-top:3px solid #34D399;border-radius:8px;padding:12px;}}
    .kpi .v{{font-family:'Outfit',sans-serif;font-size:20px;font-weight:900;color:#34D399;}}
    .kpi .l{{font-size:10.5px;color:#CBD5E1;margin-top:4px;}}
    h2{{font-family:'Outfit',sans-serif;font-size:22px;color:#06322B;border-left:5px solid #10B981;padding-left:12px;margin-bottom:12px;}}
    p{{font-size:12.5px;line-height:1.68;color:#334155;margin-bottom:10px;}}
    table{{width:100%;border-collapse:collapse;margin:12px 0;font-size:11.5px;}}
    th{{background:#06322B;color:#fff;padding:8px 10px;text-align:left;}}
    td{{border:1px solid #CBD5E1;padding:8px 10px;color:#1E293B;}}
    tr:nth-child(even) td{{background:#F0FDF4;}}
    .box{{background:#F0FDF4;border:1px solid #86EFAC;border-left:4px solid #059669;border-radius:8px;padding:12px 14px;margin:12px 0;}}
    .hdr{{display:flex;justify-content:space-between;font-size:10px;font-weight:700;color:#64748B;border-bottom:1px solid #E2E8F0;padding-bottom:6px;margin-bottom:14px;}}
    .ftr{{display:flex;justify-content:space-between;font-size:10px;color:#64748B;border-top:1px solid #E2E8F0;padding-top:8px;margin-top:auto;}}
    </style></head><body>
    <section class="page cover">
      <div>
        <div class="kicker">BHARATLENS HQ • GLOBAL ENERGY &amp; LOGISTICS DOSSIER #11 (2026)</div>
        <h1>India's 12× Nuclear Leap: ₹20,000 Cr Bharat SMR Mission &amp; 2,843 km Dedicated Freight Corridors</h1>
        <p style="color:#CBD5E1;font-size:14px;">Deep institutional analysis of India's 100 GW Nuclear Energy 2047 roadmap, 5 indigenous Small Modular Reactors (SMRs) by 2033, and the ₹1.24 Lakh Cr ($14.7B) WDFC + EDFC logistics revolution.</p>
        <img class="cover-img" src="{b64(bg1)}" />
        <div class="kpi-grid">
          <div class="kpi"><div class="v">100 GW</div><div class="l">2047 Nuclear Capacity Target (up from 8.1 GW)</div></div>
          <div class="kpi"><div class="v">₹20,000 Cr</div><div class="l">$2.4B Bharat SMR R&amp;D Mission</div></div>
          <div class="kpi"><div class="v">2,843 km</div><div class="l">WDFC + EDFC Electric Double-Stack Grid</div></div>
          <div class="kpi"><div class="v">13% → 8%</div><div class="l">Logistics Cost Target (% of India GDP)</div></div>
        </div>
      </div>
      <div style="border-top:1px solid rgba(255,255,255,0.2);padding-top:12px;display:flex;justify-content:space-between;font-size:11px;color:#A7F3D0;">
        <span>Published by BharatLens HQ Editorial Desk • International Edition</span>
        <span>https://bharatlenshq.com/</span>
      </div>
    </section>

    <section class="page">
      <div>
        <div class="hdr"><span>BHARATLENS HQ • DOSSIER #11</span><span>PAGE 2 OF 6 • NUCLEAR ENERGY MISSION</span></div>
        <h2>1. Why India Needs 100 GW of Nuclear Baseload for AI &amp; Green Manufacturing</h2>
        <p>Solar and wind have propelled India past 318 GW of non-fossil power, yet heavy industry (steel, aluminum, green hydrogen) and hyperscale AI data centers require uninterrupted 24/7 zero-carbon baseload electricity. To solve this, India's Nuclear Energy Mission commits ₹20,000 Crore ($2.4 Billion) toward indigenous Small Modular Reactors (SMRs), targeting 5 operational indigenous SMRs by 2033 and 100 GW of total nuclear power by 2047.</p>
        <table>
          <tr><th>Reactor Tier</th><th>Capacity / Design</th><th>Strategic Use Case</th></tr>
          <tr><td><strong>BSR-220 (Bharat Small Reactor)</strong></td><td>220 MWe Upgraded PHWR</td><td>Captive industrial power for steel, cement &amp; refining hubs</td></tr>
          <tr><td><strong>Indigenous SMR-55 / SMR-200</strong></td><td>55–200 MWe Modular Units</td><td>Repowering retiring coal plants &amp; hyperscale AI clusters</td></tr>
          <tr><td><strong>Large PHWR-700 Fleet</strong></td><td>700 MWe Standardized Fleet</td><td>National grid baseload across Kakrapar, Rawatbhata &amp; Kaiga</td></tr>
        </table>
      </div>
      <div class="ftr"><span>Sources: Department of Atomic Energy (DAE), BARC, PIB</span><span>bharatlenshq.com</span></div>
    </section>

    <section class="page">
      <div>
        <div class="hdr"><span>BHARATLENS HQ • DOSSIER #11</span><span>PAGE 3 OF 6 • PRIVATE PARTICIPATION &amp; LAW</span></div>
        <h2>2. Legislative Reform &amp; Public-Private Nuclear Capital</h2>
        <p>Historically restricted to state-owned NPCIL, India's nuclear buildout is opening to private capital through amendments to the Atomic Energy Act and Civil Liability for Nuclear Damage framework. Major Indian conglomerates in power, steel, and digital infrastructure can now co-invest in Bharat Small Reactors under strict AERB safety oversight.</p>
        <div class="box"><strong>Global Context:</strong> While the US, France, and China race to deploy SMRs for AI energy demand, India's 40-year domestic Pressurized Heavy Water Reactor (PHWR) supply chain gives Indian engineers a 35–45% capital-cost advantage per megawatt.</div>
      </div>
      <div class="ftr"><span>BharatLens HQ Energy Economics Desk</span><span>bharatlenshq.com</span></div>
    </section>

    <section class="page">
      <div>
        <div class="hdr"><span>BHARATLENS HQ • DOSSIER #11</span><span>PAGE 4 OF 6 • DEDICATED FREIGHT CORRIDORS</span></div>
        <h2>3. 2,843 km Dedicated Freight Corridors (WDFC + EDFC): Rewiring Indian Trade</h2>
        <p>Built at an investment of ₹1.24 Lakh Crore ($14.7 Billion), the Western Dedicated Freight Corridor (1,506 km: Dadri NCR to JNPT Mumbai) and Eastern Dedicated Freight Corridor (1,337 km: Ludhiana to Sonnagar) separate heavy cargo trains from congested passenger tracks — running 1.5-km-long double-stack electric freight trains at up to 100 km/h.</p>
        <table>
          <tr><th>Corridor Metric</th><th>Legacy Mixed Indian Rail</th><th>WDFC + EDFC Super-Corridor</th></tr>
          <tr><td>Average Freight Speed</td><td>24–26 km/h</td><td>55–65 km/h (100 km/h Max)</td></tr>
          <tr><td>Max Train Load</td><td>5,000 Tonnes</td><td>13,000 Tonnes (Double-Stack)</td></tr>
          <tr><td>Port-to-NCR Transit</td><td>60–72 Hours</td><td>Under 24 Hours</td></tr>
        </table>
      </div>
      <div class="ftr"><span>Sources: DFCCIL, Ministry of Railways, DPIIT National Logistics Policy</span><span>bharatlenshq.com</span></div>
    </section>

    <section class="page">
      <div>
        <div class="hdr"><span>BHARATLENS HQ • DOSSIER #11</span><span>PAGE 5 OF 6 • GDP &amp; EXPORT IMPACT</span></div>
        <h2>4. Slashing Logistics Cost from 13% to 8% of GDP</h2>
        <p>High logistics costs (historically 13–14% of GDP vs. 8% in the US/Germany) were the single biggest hidden tax on Indian manufacturing exports. By shifting bulk containers from diesel trucks to 100% electrified double-stack DFC trains, India saves hundreds of thousands of crores annually while cutting over 450 million tonnes of CO₂ over 30 years.</p>
      </div>
      <div class="ftr"><span>BharatLens HQ Macroeconomics Desk</span><span>bharatlenshq.com</span></div>
    </section>

    <section class="page">
      <div>
        <div class="hdr"><span>BHARATLENS HQ • DOSSIER #11</span><span>PAGE 6 OF 6 • STRATEGIC OUTLOOK</span></div>
        <h2>5. Twin Pillars of Viksit Bharat 2047: Clean Energy + Zero-Friction Freight</h2>
        <p>Together, 100 GW of zero-carbon nuclear baseload and 2,843+ km of electrified double-stack freight corridors attack the two hardest constraints on Indian industrial competitiveness: reliable low-cost power and fast port-to-factory logistics.</p>
        <div class="box"><strong>Analyst Takeaway:</strong> Investors tracking India's China+1 manufacturing shift should watch SMR deployment milestones (2026–2033) and DFC port-connectivity extensions (East Coast, East-West &amp; North-South corridors) as leading indicators of export margin expansion.</div>
      </div>
      <div class="ftr"><span>© 2026 BharatLens HQ • Independent Global Research • bharatlenshq.com</span><span>END OF DOSSIER</span></div>
    </section>
    </body></html>""")

    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1080, "height": 1350})
        pg.goto("file:///" + ig_html.replace("\\", "/"), wait_until="networkidle")
        pg.wait_for_timeout(600)
        pg.screenshot(path=ig_png)

        pg2 = b.new_page(viewport={"width": 1600, "height": 900})
        pg2.goto("file:///" + x_html.replace("\\", "/"), wait_until="networkidle")
        pg2.wait_for_timeout(600)
        pg2.screenshot(path=x_png)

        pg3 = b.new_page()
        pg3.goto("file:///" + pdf_html.replace("\\", "/"), wait_until="networkidle")
        pg3.wait_for_timeout(800)
        pg3.pdf(path=pdf_path, format="A4", print_background=True)
        b.close()

    shutil.copy2(ig_png, os.path.join(WEB, "assets", "social", "d6l5_bharat_smr_v5_cover.png"))
    shutil.copy2(pdf_path, os.path.join(WEB, "notes", pdf_name))

    articles = [
        {
            "id": "india-20000-crore-bharat-smr-nuclear-energy-mission-100gw-2047",
            "title": "India's ₹20,000 Cr ($2.4B) Bharat SMR Nuclear Mission: Inside the 12× Leap from 8.1 GW to 100 GW by 2047",
            "category": "Energy & Clean Tech",
            "date": "2026-12-27",
            "readTime": "6 min read",
            "cover": "/assets/covers/d6l5_bharat_smr_nuclear_cover.jpg",
            "excerpt": "With 5 indigenous Small Modular Reactors targeted by 2033 and 100 GW nuclear capacity by 2047, India is building 24/7 zero-carbon baseload power for AI data centers and heavy industry.",
            "content": [
                "India has launched one of the world's most ambitious clean baseload transformations: a ₹20,000 Crore ($2.4 Billion) Nuclear Energy Mission for Research & Development of Small Modular Reactors (SMRs), designed to scale national nuclear capacity more than 12-fold — from 8.1 GW today to 100 GW by 2047.",
                "Under the roadmap led by the Department of Atomic Energy (DAE) and BARC, at least five indigenously designed and manufactured SMRs are slated to become operational by 2033. Compact, factory-fabricated, and passively safe, these 55–220 MWe reactors can repower retiring coal-fired power stations using existing transmission grids.",
                "While India's solar and wind capacity has surged past 318 GW, energy-intensive steel plants, green hydrogen electrolyzers, and hyperscale AI data centers demand uninterrupted 24/7 zero-carbon power. Bharat Small Reactors (BSRs) directly fill this strategic baseload gap.",
                "Coupled with legislative reforms opening private-sector participation under strict AERB regulatory oversight, India's four-decade domestic PHWR supply chain provides a 35–45% capital-cost advantage over Western reactor builds."
            ],
            "sources": ["Department of Atomic Energy (DAE)", "Union Budget / PIB Nuclear Energy Mission", "Bhabha Atomic Research Centre (BARC)"]
        },
        {
            "id": "india-2843km-dedicated-freight-corridors-wdfc-edfc-logistics-cost-2026",
            "title": "2,843 km Dedicated Freight Corridors (₹1.24 Lakh Cr / $14.7B): How Double-Stack Electric Trains Cut Logistics Costs to 8% of GDP",
            "category": "Infrastructure & Economy",
            "date": "2026-12-27",
            "readTime": "5 min read",
            "cover": "/assets/covers/d6l5_dedicated_freight_corridor_cover.jpg",
            "excerpt": "Running 1.5-km double-stack electric freight trains at 100 km/h, India's WDFC and EDFC super-highways slash port-to-NCR transit from 72 hours to under 24 hours.",
            "content": [
                "Constructed at a capital outlay of ₹1.24 Lakh Crore ($14.7 Billion), India's 2,843-km Dedicated Freight Corridor network — combining the 1,506-km Western DFC (Dadri to JNPT Mumbai) and 1,337-km Eastern DFC (Ludhiana to Sonnagar) — has fundamentally re-engineered Indian supply chains.",
                "By separating heavy cargo from congested passenger rail lines, DFCCIL operates 1.5-km-long, 13,000-tonne double-stack electric container trains at maximum speeds of 100 km/h, more than doubling average freight speeds from 25 km/h to 55–65 km/h.",
                "Transit times between India's largest container port (JNPT) and Delhi NCR have dropped from 60–72 hours to under 24 hours, directly advancing the National Logistics Policy target of lowering India's logistics cost from 13% of GDP toward the global 8% benchmark.",
                "Fully electrified from day one, the DFC network is projected to eliminate over 450 million tonnes of CO₂ emissions over 30 years while supercharging India's China+1 manufacturing export competitiveness."
            ],
            "sources": ["DFCCIL Official Operations Data", "Ministry of Railways (PIB)", "DPIIT National Logistics Policy"]
        }
    ]
    open(os.path.join(WORK, "web_articles_d6l5.json"), "w", encoding="utf-8").write(json.dumps(articles, indent=2, ensure_ascii=False))

    product = {
        "id": "note-d6l5-bharat-smr-100gw-nuclear-dfc-freight-2026",
        "category": "soft-digital",
        "badge": "GLOBAL DOSSIER #11 • 35% OFF",
        "title": "Bharat SMR 100 GW Nuclear Mission & 2,843 km Dedicated Freight Corridors — 6-Page Global Dossier (PDF)",
        "shortTitle": "Bharat SMR Nuclear & DFC Freight Dossier (6-Page PDF)",
        "priceInr": 19,
        "mrpInr": 99,
        "format": "6-Page A4 Executive PDF • Dual INR/USD Metrics • Primary-Source Verified",
        "description": "Complete 6-page global energy & logistics intelligence dossier covering India's ₹20,000 Cr ($2.4B) Bharat SMR 100 GW Nuclear roadmap and ₹1.24 Lakh Cr ($14.7B) WDFC + EDFC double-stack electric freight revolution.",
        "cover": "/assets/covers/d6l5_bharat_smr_nuclear_cover.jpg",
        "fileUrl": f"/notes/{pdf_name}",
        "previewUrl": f"/notes/{pdf_name}",
        "requiresShipping": False,
        "requiresBrief": False,
        "featured": True,
        "tags": ["Bharat SMR", "100 GW Nuclear", "DFC", "Indian Economy"]
    }
    open(os.path.join(WORK, "store_product_d6l5.json"), "w", encoding="utf-8").write(json.dumps(product, indent=2, ensure_ascii=False))
    print(f"D6L5_ASSETS_ALL_OK | PDF={os.path.getsize(pdf_path)//1024} KB")


if __name__ == "__main__":
    main()
