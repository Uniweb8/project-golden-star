"""
Build Day 6 Loop 4 Complete Global Assets (Cycle #25):
  1) 16:9 Website Covers for Articles #41 (Chenab Rail Bridge 359m) & #42 (Zojila Tunnel 14.15 km)
  2) V3 Newsroom IG/FB Cover (1080x1350) + V3 X 16:9 Editorial Split Card (1600x900)
  3) 6-Page Global Intelligence Store PDF #10 (₹19 Launch Offer / MRP ₹99 — 100% International English!)
  4) web_articles_d6l4.json & store_product_d6l4.json
"""
import base64, json, os, shutil
from PIL import Image
from playwright.sync_api import sync_playwright

PROJ = r"C:\Users\HP\.gemini\antigravity\scratch\Project-Golden-Star"
WEB = r"C:\Users\HP\.gemini\antigravity\scratch\BharatLens-Web"
WORK = os.path.join(PROJ, "workspace", "day6_loop4")
PROD = os.path.join(WORK, "prod_v4")
OUT = os.path.join(PROJ, "workspace", "05_finished_good", "day6_loop4")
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
    bg2 = os.path.join(PROD, "bg_2.jpg")
    bg4 = os.path.join(PROD, "bg_4.jpg")
    os.makedirs(os.path.join(WEB, "assets", "covers"), exist_ok=True)
    os.makedirs(os.path.join(WEB, "assets", "social"), exist_ok=True)
    os.makedirs(os.path.join(WEB, "notes"), exist_ok=True)

    make_16x9(bg1, os.path.join(WEB, "assets", "covers", "d6l4_chenab_bridge_cover.jpg"))
    make_16x9(bg4, os.path.join(WEB, "assets", "covers", "d6l4_zojila_tunnel_cover.jpg"))

    fonts = '<link href="https://fonts.googleapis.com/css2?family=Newsreader:wght@700;800&family=Poppins:wght@700;800;900&family=Outfit:wght@700;800;900&family=Noto+Sans:wght@400;600;700;800&family=Noto+Sans+Devanagari:wght@600;700;800;900&display=swap" rel="stylesheet"/>'

    # 1. V3 Newsroom IG/FB Cover
    ig_html = os.path.join(WORK, "igfb_v3_d6l4.html")
    ig_png = os.path.join(OUT, "Chenab-Bridge-V3-Newsroom-IG-FB-Cover.png")
    open(ig_html, "w", encoding="utf-8").write(f"""<!DOCTYPE html><html lang="hi"><head><meta charset="UTF-8"/>{fonts}<style>
    *{{box-sizing:border-box;margin:0;padding:0;}} body{{width:1080px;height:1350px;background:#080D1A;color:#FFF;font-family:'Poppins','Noto Sans Devanagari',sans-serif;position:relative;overflow:hidden;}}
    .photo{{position:absolute;inset:0;background:url('{b64(bg2)}') center/cover no-repeat;filter:brightness(1.04) contrast(1.08) saturate(1.14);}}
    .grad{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,0.22) 0%,rgba(0,0,0,0.04) 34%,rgba(8,13,26,0.74) 64%,rgba(8,13,26,0.98) 86%,#080D1A 100%);}}
    .top-tag{{position:absolute;top:44px;left:48px;background:rgba(10,14,26,0.8);padding:10px 20px;border-radius:10px;border-left:5px solid #FACC15;font-size:22px;font-weight:900;letter-spacing:2px;}}
    .bottom{{position:absolute;left:52px;right:52px;bottom:52px;}}
    .kicker{{font-size:23px;font-weight:900;color:#FACC15;letter-spacing:2px;margin-bottom:14px;}}
    h1{{font-size:58px;font-weight:900;line-height:1.16;text-shadow:0 4px 18px rgba(0,0,0,0.88);}}
    .hl{{background:#FACC15;color:#0B1120;padding:2px 14px;border-radius:8px;display:inline-block;}}
    .sub{{font-size:26px;font-weight:700;color:#E2E8F0;margin-top:16px;line-height:1.4;}}
    .meta{{display:flex;justify-content:space-between;margin-top:26px;padding-top:18px;border-top:1.5px solid rgba(255,255,255,0.22);font-size:21px;font-weight:800;color:#CBD5E1;}}
    </style></head><body>
    <div class="photo"></div><div class="grad"></div><div class="top-tag">BHARAT LENS</div>
    <div class="bottom">
      <div class="kicker">WORLD'S HIGHEST RAIL ARCH • USBRL + ZOJILA</div>
      <h1>Eiffel Tower से 35m ऊँचा! <span class="hl">359m Chenab Bridge</span></h1>
      <div class="sub">₹43,780 Cr Kashmir-to-Kanyakumari All-Weather Rail + 14.15 km Zojila Ladakh Tunnel</div>
      <div class="meta"><span>28,660 Tonnes Steel • 266 km/h Wind Proof</span><span>bharatlenshq.com</span></div>
    </div></body></html>""")

    # 2. V3 X 16:9 Editorial Split Card
    x_html = os.path.join(WORK, "x_card_v3_d6l4.html")
    x_png = os.path.join(OUT, "Chenab-Bridge-V3-Editorial-X-Card.png")
    open(x_html, "w", encoding="utf-8").write(f"""<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"/>{fonts}<style>
    *{{box-sizing:border-box;margin:0;padding:0;}} body{{width:1600px;height:900px;background:#080F1E;color:#FFF;font-family:'Outfit','Noto Sans',sans-serif;display:flex;overflow:hidden;}}
    .left{{width:56%;padding:64px 58px;display:flex;flex-direction:column;justify-content:space-between;background:linear-gradient(145deg,#0B162C,#080F1E);}}
    .right{{width:44%;position:relative;background:url('{b64(bg2)}') center/cover no-repeat;}}
    .right::after{{content:'';position:absolute;inset:0;background:linear-gradient(90deg,#080F1E 0%,rgba(8,15,30,0.05) 32%);}}
    .badge{{display:inline-block;background:#FACC15;color:#0B162C;font-weight:900;font-size:19px;padding:7px 16px;border-radius:8px;letter-spacing:1.4px;width:fit-content;}}
    h1{{font-size:56px;font-weight:900;line-height:1.12;margin:18px 0;}}
    .accent{{color:#FACC15;}}
    .grid{{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:12px;}}
    .stat{{background:rgba(255,255,255,0.06);border:1px solid rgba(255,255,255,0.12);border-left:4px solid #FACC15;border-radius:10px;padding:16px 18px;}}
    .stat .v{{font-size:34px;font-weight:900;color:#FACC15;}}
    .stat .l{{font-size:16px;color:#CBD5E1;font-weight:600;margin-top:3px;}}
    .foot{{font-size:18px;color:#94A3B8;font-weight:700;display:flex;justify-content:space-between;border-top:1px solid rgba(255,255,255,0.12);padding-top:18px;}}
    </style></head><body>
    <div class="left">
      <div class="badge">BHARATLENS HQ • HIMALAYAN ENGINEERING DOSSIER</div>
      <div>
        <h1>World's Highest Rail Arch: <span class="accent">359m Chenab Bridge</span> &amp; Zojila</h1>
        <div class="grid">
          <div class="stat"><div class="v">359 Meters</div><div class="l">35m Taller than Eiffel Tower</div></div>
          <div class="stat"><div class="v">₹43,780 Cr</div><div class="l">$5.2B USBRL Kashmir Rail Link</div></div>
          <div class="stat"><div class="v">266 km/h</div><div class="l">Wind &amp; Zone-V Quake Rated</div></div>
          <div class="stat"><div class="v">14.15 km</div><div class="l">Zojila Tunnel (11,578 ft Ladakh)</div></div>
        </div>
      </div>
      <div class="foot"><span>Sources: Indian Railways • Konkan Railway • NHIDCL • PIB</span><span>bharatlenshq.com</span></div>
    </div>
    <div class="right"></div></body></html>""")

    # 3. 6-Page Global Intelligence PDF #10 (100% International English!)
    pdf_html = os.path.join(WORK, "global_dossier_d6l4.html")
    pdf_name = "BharatLens_D6L4_Chenab_Bridge_Zojila_Himalayan_Corridor_2026.pdf"
    pdf_path = os.path.join(OUT, pdf_name)
    open(pdf_html, "w", encoding="utf-8").write(f"""<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"/>{fonts}<style>
    @page{{size:A4;margin:0;}} *{{box-sizing:border-box;margin:0;padding:0;}}
    body{{font-family:'Noto Sans',sans-serif;color:#0F172A;background:#fff;}}
    .page{{width:210mm;height:297mm;padding:18mm 18mm 16mm;page-break-after:always;position:relative;display:flex;flex-direction:column;justify-content:space-between;}}
    .cover{{background:linear-gradient(155deg,#071326 0%,#0B2545 62%,#12345E 100%);color:#fff;}}
    .kicker{{color:#FACC15;font-family:'Outfit',sans-serif;font-weight:800;font-size:12px;letter-spacing:2px;text-transform:uppercase;}}
    .cover h1{{font-family:'Outfit',sans-serif;font-size:38px;line-height:1.14;margin:14px 0 16px;font-weight:900;}}
    .cover-img{{width:100%;height:92mm;object-fit:cover;border-radius:12px;border:2px solid rgba(250,204,21,0.45);margin:14px 0;}}
    .kpi-grid{{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin:14px 0;}}
    .kpi{{background:rgba(255,255,255,0.08);border:1px solid rgba(255,255,255,0.16);border-top:3px solid #FACC15;border-radius:8px;padding:12px;}}
    .kpi .v{{font-family:'Outfit',sans-serif;font-size:20px;font-weight:900;color:#FACC15;}}
    .kpi .l{{font-size:10.5px;color:#CBD5E1;margin-top:4px;}}
    h2{{font-family:'Outfit',sans-serif;font-size:22px;color:#0B2545;border-left:5px solid #D97706;padding-left:12px;margin-bottom:12px;}}
    h3{{font-family:'Outfit',sans-serif;font-size:15px;color:#0B2545;margin:14px 0 6px;}}
    p{{font-size:12.5px;line-height:1.68;color:#334155;margin-bottom:10px;}}
    table{{width:100%;border-collapse:collapse;margin:12px 0;font-size:11.5px;}}
    th{{background:#0B2545;color:#fff;padding:8px 10px;text-align:left;font-weight:700;}}
    td{{border:1px solid #CBD5E1;padding:8px 10px;color:#1E293B;}}
    tr:nth-child(even) td{{background:#F8FAFC;}}
    .box{{background:#F8FAFC;border:1px solid #CBD5E1;border-left:4px solid #0B5ED7;border-radius:8px;padding:12px 14px;margin:12px 0;}}
    .hdr{{display:flex;justify-content:space-between;font-size:10px;font-weight:700;color:#64748B;border-bottom:1px solid #E2E8F0;padding-bottom:6px;margin-bottom:14px;}}
    .ftr{{display:flex;justify-content:space-between;font-size:10px;color:#64748B;border-top:1px solid #E2E8F0;padding-top:8px;margin-top:auto;}}
    </style></head><body>
    <section class="page cover">
      <div>
        <div class="kicker">BHARATLENS HQ • GLOBAL INFRASTRUCTURE INTELLIGENCE DOSSIER #10 (2026)</div>
        <h1>Conquering the Himalayas: 359m Chenab Rail Bridge &amp; 14.15 km Zojila Corridor</h1>
        <p style="color:#CBD5E1;font-size:14px;">An institutional engineering, economic, and strategic analysis of India's ₹43,780 Cr ($5.2B) Udhampur–Srinagar–Baramulla Rail Link (USBRL) and ₹6,809 Cr ($810M) Zojila All-Weather Ladakh Tunnel.</p>
        <img class="cover-img" src="{b64(bg2)}" />
        <div class="kpi-grid">
          <div class="kpi"><div class="v">359 m</div><div class="l">Height above Chenab riverbed (35m > Eiffel Tower)</div></div>
          <div class="kpi"><div class="v">₹43,780 Cr</div><div class="l">$5.2B Total USBRL Capital Outlay</div></div>
          <div class="kpi"><div class="v">266 km/h</div><div class="l">Aerodynamic Wind Load Certification</div></div>
          <div class="kpi"><div class="v">14.15 km</div><div class="l">Zojila Bi-Directional Ladakh Tunnel</div></div>
        </div>
      </div>
      <div style="border-top:1px solid rgba(255,255,255,0.2);padding-top:12px;display:flex;justify-content:space-between;font-size:11px;color:#94A3B8;">
        <span>Published by BharatLens HQ Editorial Desk • International Edition</span>
        <span>https://bharatlenshq.com/</span>
      </div>
    </section>

    <section class="page">
      <div>
        <div class="hdr"><span>BHARATLENS HQ • DOSSIER #10</span><span>PAGE 2 OF 6 • EXECUTIVE SUMMARY</span></div>
        <h2>1. Strategic Overview: Why Himalayan All-Weather Connectivity Changes South Asia</h2>
        <p>For over seven decades, the Kashmir Valley and the high-altitude Union Territory of Ladakh faced severe seasonal isolation every winter as snowstorms closed NH-44 and the 11,578-foot Zojila Pass for up to six months annually. With the full commissioning of the 272-km Udhampur–Srinagar–Baramulla Rail Link (USBRL) anchored by the 359-meter Chenab Railway Arch Bridge — and the parallel construction of the 14.15-km Zojila Tunnel — India has permanently solved Himalayan logistics.</p>
        <table>
          <tr><th>Strategic Project</th><th>Capital Cost (INR / USD)</th><th>Core Technical Benchmark</th><th>Primary Strategic Impact</th></tr>
          <tr><td><strong>Chenab Rail Bridge</strong></td><td>₹1,486 Cr ($176M)</td><td>359m height, 1,315m length, 467m main arch</td><td>World's highest railway arch bridge</td></tr>
          <tr><td><strong>USBRL Full Corridor</strong></td><td>₹43,780 Cr ($5.2B)</td><td>272 km route, 36 tunnels (119 km), 943 bridges</td><td>Direct Kashmir–Kanyakumari all-weather rail</td></tr>
          <tr><td><strong>Anji Khad Bridge</strong></td><td>₹435 Cr ($52M)</td><td>India's first cable-stayed rail bridge (96 cables)</td><td>Crosses steep Himalayan gorge in Reasi</td></tr>
          <tr><td><strong>Zojila Tunnel</strong></td><td>₹6,809 Cr ($810M)</td><td>14.15 km at 11,578 ft (3,528 m) altitude</td><td>Cuts Srinagar–Ladakh pass time from 3.5h to 15 min</td></tr>
        </table>
        <div class="box"><strong>Global Engineering Benchmark:</strong> Built with 28,660 tonnes of fabricated steel and designed for a 120-year operational lifespan, the Chenab Bridge is engineered to withstand Seismic Zone-V earthquakes (up to Magnitude 8 equivalent), blast loads (40 tonnes TNT equivalent), and 266 km/h Himalayan gale winds.</div>
      </div>
      <div class="ftr"><span>Sources: Ministry of Railways, Konkan Railway Corp., NHIDCL, PIB</span><span>bharatlenshq.com</span></div>
    </section>

    <section class="page">
      <div>
        <div class="hdr"><span>BHARATLENS HQ • DOSSIER #10</span><span>PAGE 3 OF 6 • ENGINEERING ARCHITECTURE</span></div>
        <h2>2. Structural Engineering: Inside the 359m Chenab Steel Arch</h2>
        <p>Unlike conventional valley bridges constructed from bottom-up piers, the Chenab gorge features near-vertical fractured dolomite slopes that make river-bed foundations impossible. Engineers deployed two massive cable cranes spanning 915 meters across the gorge — among the longest in the world — to cantilever steel arch segments from both banks until final crown closure.</p>
        <h3>Key Structural Safeguards</h3>
        <p><strong>1. Redundancy &amp; Blast Resilience:</strong> Even if one of the eight foundation piers is disabled in an extreme event, the bridge is designed to remain standing and allow restricted 30 km/h train movement until repaired.</p>
        <p><strong>2. Temperature &amp; Corrosion Shield:</strong> Special Indian Railways-certified epoxy-polyurethane coatings protect the steel structure against extreme -20°C winter freezes and high-altitude UV degradation for 15+ years between repaint cycles.</p>
        <p><strong>3. High-Speed Geometry:</strong> Designed for 100 km/h passenger and Vande Bharat operations through 119 km of Himalayan tunnels including the 12.77-km T-50 (India's longest transportation railway tunnel).</p>
      </div>
      <div class="ftr"><span>BharatLens HQ Engineering Intelligence</span><span>bharatlenshq.com</span></div>
    </section>

    <section class="page">
      <div>
        <div class="hdr"><span>BHARATLENS HQ • DOSSIER #10</span><span>PAGE 4 OF 6 • ZOJILA &amp; LADAKH</span></div>
        <h2>3. Zojila Tunnel (14.15 km): Eliminating Six Months of Winter Isolation</h2>
        <p>Located at 11,578 feet on the Srinagar–Kargil–Leh National Highway (NH-1), the Zojila Pass traditionally shuts from November to April under 40-foot snowdrifts. Together with the 6.5-km Z-Morh (Sonamarg) Tunnel, the ₹6,809 Cr ($810M) Zojila Tunnel establishes an unbroken, heated, ventilated, all-weather highway straight into Kargil and Leh.</p>
        <table>
          <tr><th>Metric</th><th>Pre-Tunnel Zojila Pass</th><th>Post-Tunnel Zojila Corridor</th></tr>
          <tr><td>Annual Open Window</td><td>~6 Months (May–October)</td><td>12 Months (365 Days All-Weather)</td></tr>
          <tr><td>Crossing Duration</td><td>3 to 3.5 Hours (High Avalanche Risk)</td><td>15 Minutes (80 km/h Design Speed)</td></tr>
          <tr><td>Defense &amp; Civil Logistics</td><td>Expensive IAF Airlift Dependency</td><td>Continuous Heavy-Convoy &amp; Commercial Freight</td></tr>
        </table>
      </div>
      <div class="ftr"><span>Sources: MoRTH, NHIDCL, Border Roads Organisation (BRO)</span><span>bharatlenshq.com</span></div>
    </section>

    <section class="page">
      <div>
        <div class="hdr"><span>BHARATLENS HQ • DOSSIER #10</span><span>PAGE 5 OF 6 • ECONOMIC &amp; GEOPOLITICAL IMPACT</span></div>
        <h2>4. Economic Multiplier &amp; Northern Border Strategic Deterrence</h2>
        <p><strong>Horticulture &amp; Cold-Chain Export Surge:</strong> Jammu &amp; Kashmir produces over 75% of India's apples and 90% of its saffron. Previously, highway landslides caused ₹1,000+ Cr in annual spoilage. Direct refrigerated parcel trains from Srinagar to Delhi, Mumbai, and Chennai slash transit time by 40–50%.</p>
        <p><strong>Year-Round Tourism &amp; Real Estate Integration:</strong> Seamless Vande Bharat connectivity transforms Srinagar, Katra, and Sonamarg into year-round domestic and international destinations, accelerating local hospitality employment.</p>
        <p><strong>Defense Logistics Revolution:</strong> Along the Northern Borders, rapid movement of artillery, armored vehicles, and winter supplies via USBRL + Zojila dramatically compresses Indian Army mobilization timelines while lowering multi-hundred-crore air-maintenance costs.</p>
      </div>
      <div class="ftr"><span>BharatLens HQ Strategic Economics Desk</span><span>bharatlenshq.com</span></div>
    </section>

    <section class="page">
      <div>
        <div class="hdr"><span>BHARATLENS HQ • DOSSIER #10</span><span>PAGE 6 OF 6 • GLOBAL COMPARISON &amp; OUTLOOK</span></div>
        <h2>5. Global Infrastructure Comparison &amp; 2026–2030 Outlook</h2>
        <table>
          <tr><th>Landmark Bridge</th><th>Country</th><th>Height Above River</th><th>Bridge Type</th></tr>
          <tr><td><strong>Chenab Rail Bridge</strong></td><td>India</td><td><strong>359 meters</strong></td><td>Steel Railway Arch</td></tr>
          <tr><td>Beipanjiang Railway Bridge</td><td>China</td><td>275 meters</td><td>Concrete-Steel Arch</td></tr>
          <tr><td>Mala Rijeka Viaduct</td><td>Montenegro</td><td>200 meters</td><td>Steel Truss Rail</td></tr>
          <tr><td>Eiffel Tower (Reference)</td><td>France</td><td>324 meters (to tip)</td><td>Wrought-Iron Tower</td></tr>
        </table>
        <div class="box"><strong>Analyst Takeaway:</strong> India's simultaneous mastery of ultra-high-altitude rail arches (Chenab), long-span Himalayan tunneling (T-50 &amp; Zojila), and indigenous rolling stock (Vande Bharat Winter Edition) positions Indian infrastructure EPCs to export mountain-corridor engineering across Asia, Europe, and Latin America.</div>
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

    shutil.copy2(ig_png, os.path.join(WEB, "assets", "social", "d6l4_chenab_v3_cover.png"))
    shutil.copy2(pdf_path, os.path.join(WEB, "notes", pdf_name))

    articles = [
        {
            "id": "chenab-rail-bridge-359m-usbrl-kashmir-kanyakumari-rail-link-2026",
            "title": "359m Chenab Rail Bridge & ₹43,780 Cr ($5.2B) USBRL: How India Built the World's Highest Railway Arch",
            "category": "Infrastructure & Engineering",
            "date": "2026-12-27",
            "readTime": "6 min read",
            "cover": "/assets/covers/d6l4_chenab_bridge_cover.jpg",
            "excerpt": "Rising 35 meters higher than the Eiffel Tower, India's 359m Chenab Bridge and the 272-km USBRL corridor permanently integrate the Kashmir Valley into India's national all-weather rail grid.",
            "content": [
                "Standing 359 meters above the Chenab riverbed in Jammu & Kashmir's Reasi district — 35 meters taller than Paris's Eiffel Tower — the Chenab Rail Bridge represents one of the most formidable civil engineering achievements of the 21st century. As the centerpiece of the ₹43,780 Crore ($5.2 Billion) Udhampur–Srinagar–Baramulla Rail Link (USBRL), it completes India's first direct all-weather railway connection from Kashmir to Kanyakumari.",
                "Engineered with 28,660 tonnes of high-grade fabricated steel for a 120-year service life, the 1,315-meter-long bridge features a 467-meter main steel arch capable of withstanding 266 km/h Himalayan winds, Seismic Zone-V earthquakes, and severe blast loads. Construction required deploying two of the world's longest cable cranes (915m span) across steep dolomite cliffs where conventional bottom-up piers were impossible.",
                "Economically, the 272-km USBRL corridor — comprising 36 tunnels totaling 119 km (including India's longest 12.77-km T-50 transportation tunnel) and 943 bridges — eliminates winter highway blockages that previously cost Kashmir's apple and saffron exporters over ₹1,000 Crore ($120M) in seasonal spoilage.",
                "Strategically, high-capacity Vande Bharat and freight operations through the Pir Panjal range compress logistics timelines across Northern India, transforming regional commerce, year-round tourism, and national security infrastructure simultaneously."
            ],
            "sources": ["Ministry of Railways (PIB)", "Konkan Railway Corporation Ltd.", "Northern Railway USBRL Engineering Brief"]
        },
        {
            "id": "zojila-tunnel-14km-ladakh-all-weather-himalayan-corridor-2026",
            "title": "14.15 km Zojila Tunnel (₹6,809 Cr / $810M): Asia's Longest High-Altitude Corridor Ending Ladakh's Winter Isolation",
            "category": "Defense & Strategic Corridors",
            "date": "2026-12-27",
            "readTime": "5 min read",
            "cover": "/assets/covers/d6l4_zojila_tunnel_cover.jpg",
            "excerpt": "At 11,578 feet elevation, India's 14.15-km Zojila Tunnel cuts the treacherous 3.5-hour Srinagar–Ladakh mountain crossing to 15 minutes — opening 365-day commercial and defense connectivity.",
            "content": [
                "Situated at an unforgiving altitude of 11,578 feet (3,528 meters) on NH-1 between Sonamarg and Drass, the Zojila Pass has historically severed Ladakh from the Kashmir Valley for nearly six months every winter under 40-foot snowdrifts and sub-zero avalanches.",
                "India's ₹6,809 Crore ($810 Million) Zojila Tunnel — stretching 14.15 km as Asia's longest bi-directional high-altitude highway tunnel — permanently eliminates this seasonal chokepoint. Paired with the 6.5-km Z-Morh Tunnel, it creates an uninterrupted 365-day corridor from Srinagar to Kargil and Leh.",
                "Travel time across the pass drops from a hazardous 3–3.5 hours to just 15 minutes at an 80 km/h design speed, equipped with transverse ventilation, emergency lay-bys every 750 meters, automated fire-suppression, and real-time CCTV telemetry.",
                "Beyond transforming tourism, education, and winter commerce for Ladakh's residents, the Zojila corridor fundamentally upgrades India's Northern Border defense logistics — drastically reducing reliance on expensive winter airlifts."
            ],
            "sources": ["Ministry of Road Transport & Highways (MoRTH)", "NHIDCL Project Status", "PIB Defense & Infrastructure Releases"]
        }
    ]
    open(os.path.join(WORK, "web_articles_d6l4.json"), "w", encoding="utf-8").write(json.dumps(articles, indent=2, ensure_ascii=False))

    product = {
        "id": "note-d6l4-chenab-bridge-zojila-himalayan-corridor-2026",
        "category": "soft-digital",
        "badge": "GLOBAL DOSSIER #10 • 35% OFF",
        "title": "Chenab Rail Bridge (359m) & Zojila Tunnel (14.15 km) — 6-Page Global Engineering Dossier (PDF)",
        "shortTitle": "Chenab Bridge & Zojila Corridor Dossier (6-Page PDF)",
        "priceInr": 19,
        "mrpInr": 99,
        "format": "6-Page A4 Executive PDF • Dual INR/USD Metrics • Primary-Source Verified",
        "description": "Complete 6-page international intelligence dossier on India's ₹43,780 Cr ($5.2B) USBRL & 359m Chenab Arch Bridge plus the 14.15 km Zojila Ladakh Tunnel — engineering benchmarks, global bridge comparisons, and economic/defense impact.",
        "cover": "/assets/covers/d6l4_chenab_bridge_cover.jpg",
        "fileUrl": f"/notes/{pdf_name}",
        "previewUrl": f"/notes/{pdf_name}",
        "requiresShipping": False,
        "requiresBrief": False,
        "featured": True,
        "tags": ["Chenab Bridge", "USBRL", "Zojila Tunnel", "Himalayan Infrastructure"]
    }
    open(os.path.join(WORK, "store_product_d6l4.json"), "w", encoding="utf-8").write(json.dumps(product, indent=2, ensure_ascii=False))
    print(f"D6L4_ASSETS_ALL_OK | PDF={os.path.getsize(pdf_path)//1024} KB")


if __name__ == "__main__":
    main()
