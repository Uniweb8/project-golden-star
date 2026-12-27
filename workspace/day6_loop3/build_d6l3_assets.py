"""
Build Day 6 Loop 3 Complete Global Assets (Cycle #24):
  1) 16:9 Website Covers for Articles #39 (Jewar Noida International Airport) & #40 (Bharat 6G Vision)
  2) V3 Newsroom IG/FB Cover (1080x1350) + V3 X 16:9 Editorial Split Card (1600x900)
  3) 6-Page Global Intelligence Store PDF #09 (₹19 Launch Offer / MRP ₹99 — 100% International English!)
  4) web_articles_d6l3.json & store_product_d6l3.json
"""
import base64, json, os, shutil
from PIL import Image
from playwright.sync_api import sync_playwright

PROJ = r"C:\Users\HP\.gemini\antigravity\scratch\Project-Golden-Star"
WEB = r"C:\Users\HP\.gemini\antigravity\scratch\BharatLens-Web"
WORK = os.path.join(PROJ, "workspace", "day6_loop3")
PROD = os.path.join(WORK, "prod_v4")
OUT = os.path.join(PROJ, "workspace", "05_finished_good", "day6_loop3")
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
    bg6 = os.path.join(PROD, "bg_6.jpg")

    make_16x9(bg1, os.path.join(WEB, "assets", "covers", "d6l3_jewar_airport_cover.jpg"))
    make_16x9(bg6, os.path.join(WEB, "assets", "covers", "d6l3_bharat_6g_vision_cover.jpg"))

    fonts = '<link href="https://fonts.googleapis.com/css2?family=Newsreader:wght@700;800&family=Baloo+2:wght@700;800&family=Poppins:wght@700;800;900&family=Outfit:wght@700;800;900&family=Noto+Sans:wght@400;600;700;800&family=Noto+Sans+Devanagari:wght@600;700;800;900&display=swap" rel="stylesheet"/>'

    # 1. V3 Newsroom IG/FB Cover
    ig_html = os.path.join(WORK, "igfb_v3_d6l3.html")
    ig_png = os.path.join(OUT, "Jewar-Airport-V3-Newsroom-IG-FB-Cover.png")
    open(ig_html, "w", encoding="utf-8").write(f"""<!DOCTYPE html><html lang="hi"><head><meta charset="UTF-8"/>{fonts}<style>
    *{{box-sizing:border-box;margin:0;padding:0;}} body{{width:1080px;height:1350px;background:#080D1A;color:#FFF;font-family:'Poppins','Baloo 2','Noto Sans Devanagari',sans-serif;position:relative;overflow:hidden;}}
    .photo{{position:absolute;inset:0;background:url('{b64(bg1)}') center/cover no-repeat;filter:brightness(1.04) contrast(1.08) saturate(1.16);}}
    .grad{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,0.22) 0%,rgba(0,0,0,0.02) 34%,rgba(8,13,26,0.72) 64%,rgba(8,13,26,0.98) 86%,#080D1A 100%);}}
    .top-tag{{position:absolute;top:44px;left:48px;background:rgba(10,14,26,0.78);padding:10px 20px;border-radius:10px;border-left:5px solid #FACC15;font-size:22px;font-weight:900;letter-spacing:2px;}}
    .bottom{{position:absolute;left:52px;right:52px;bottom:52px;}}
    .kicker{{font-size:23px;font-weight:900;color:#FACC15;letter-spacing:2px;margin-bottom:14px;}}
    h1{{font-size:60px;font-weight:900;line-height:1.16;text-shadow:0 4px 18px rgba(0,0,0,0.88);}}
    .hl{{background:#FACC15;color:#0B1120;padding:2px 14px;border-radius:8px;display:inline-block;}}
    .sub{{font-size:27px;font-weight:700;color:#E2E8F0;margin-top:16px;line-height:1.4;}}
    .meta{{display:flex;justify-content:space-between;margin-top:26px;padding-top:18px;border-top:1.5px solid rgba(255,255,255,0.22);font-size:21px;font-weight:800;color:#CBD5E1;}}
    </style></head><body>
    <div class="photo"></div><div class="grad"></div><div class="top-tag">BHARAT LENS</div>
    <div class="bottom">
      <div class="kicker">INDIA AVIATION &amp; TELECOM • 2026</div>
      <h1>एशिया का सबसे बड़ा हब! <span class="hl">₹29,560 Cr</span> Jewar Noida Airport शुरू</h1>
      <div class="sub">6 रनवे व 70 Million यात्री/वर्ष क्षमता वाला मेगा हब लाइव — साथ में Bharat 6G Vision का 10% ग्लोबल पेटेंट लक्ष्य!</div>
      <div class="meta"><span>Source: PIB / MoCA / DoT (2026)</span><span style="color:#FACC15;">@BharatLens_HQ</span></div>
    </div></body></html>""")

    # 2. V3 X 16:9 Editorial Split Card
    x_html = os.path.join(WORK, "x_card_v3_d6l3.html")
    x_png = os.path.join(OUT, "Jewar-Airport-V3-Editorial-X-Card.png")
    open(x_html, "w", encoding="utf-8").write(f"""<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"/>{fonts}<style>
    *{{box-sizing:border-box;margin:0;padding:0;}} body{{width:1600px;height:900px;background:#FAF8F5;color:#0F172A;font-family:'Outfit','Noto Sans',sans-serif;display:flex;overflow:hidden;}}
    .left{{width:45%;height:100%;background:url('{b64(bg1)}') center/cover no-repeat;position:relative;}}
    .lgrad{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,0.12) 0%,rgba(0,0,0,0) 45%,rgba(9,14,28,0.86) 100%);}}
    .lcap{{position:absolute;bottom:38px;left:40px;right:40px;color:#FFF;}}
    .ltag{{display:inline-block;background:#F59E0B;color:#0F172A;font-size:17px;font-weight:900;padding:6px 14px;border-radius:6px;letter-spacing:1.5px;margin-bottom:10px;}}
    .ltxt{{font-size:24px;font-weight:800;line-height:1.3;}}
    .right{{width:55%;height:100%;padding:50px 58px 42px;display:flex;flex-direction:column;justify-content:space-between;}}
    .rtop{{display:flex;justify-content:space-between;border-bottom:3px solid #0F172A;padding-bottom:14px;}}
    .brand{{font-size:21px;font-weight:900;letter-spacing:2.5px;}} .dt{{font-size:18px;font-weight:800;color:#B45309;letter-spacing:1.5px;}}
    h1{{font-family:'Newsreader','Outfit',serif;font-size:56px;font-weight:800;line-height:1.06;margin:20px 0 24px;}} h1 span{{color:#B45309;}}
    .bars{{display:flex;flex-direction:column;gap:20px;margin-bottom:24px;}}
    .bm{{display:flex;justify-content:space-between;align-items:baseline;font-size:23px;font-weight:800;margin-bottom:8px;}}
    .trk{{width:100%;height:46px;background:#E2E8F0;border-radius:10px;display:flex;align-items:center;overflow:hidden;}}
    .f1{{width:24%;height:100%;background:#0284C7;border-radius:10px;}} .f2{{width:100%;height:100%;background:#D97706;border-radius:10px;}}
    .strip{{display:flex;justify-content:space-between;border-top:2px solid #CBD5E1;border-bottom:2px solid #CBD5E1;padding:18px 0;}}
    .sv{{font-size:35px;font-weight:900;line-height:1;}} .sl{{font-size:15px;font-weight:800;color:#64748B;margin-top:4px;letter-spacing:1px;}}
    .rfoot{{display:flex;justify-content:space-between;font-size:17px;font-weight:700;color:#64748B;}}
    </style></head><body>
    <div class="left"><div class="lgrad"></div><div class="lcap"><div class="ltag">AVIATION MEGA-HUB • 2026</div><div class="ltxt">Commercial flights live since June 2026 — scaling from 12M to 70M passengers/year across 6 runways.</div></div></div>
    <div class="right">
      <div>
        <div class="rtop"><span class="brand">BHARAT LENS HQ</span><span class="dt">AVIATION &amp; 6G BRIEFING</span></div>
        <h1>India's <span>$3.5B</span> Jewar Hub scales to 6 runways</h1>
        <div class="bars">
          <div><div class="bm"><span style="color:#0369A1;">Phase-1 Live Capacity (2026)</span><span style="color:#0369A1;font-size:30px;">12M Pax/Yr</span></div><div class="trk"><div class="f1"></div></div></div>
          <div><div class="bm"><span>Master Plan Ultimate Capacity</span><span style="color:#B45309;font-size:34px;">70M Pax/Yr</span></div><div class="trk"><div class="f2"></div></div></div>
        </div>
        <div class="strip">
          <div><div class="sv">₹29,560 Cr</div><div class="sl">~$3.5B MASTER PLAN</div></div>
          <div><div class="sv">6 Runways</div><div class="sl">MULTI-HUB DESIGN</div></div>
          <div><div class="sv">10% 6G</div><div class="sl">GLOBAL PATENT GOAL</div></div>
        </div>
      </div>
      <div class="rfoot"><span>Source: PIB / MoCA / DoT (2026)</span><span style="color:#0F172A;font-weight:900;">@BharatLens_HQ</span></div>
    </div></body></html>""")

    # 3. 6-Page Global Intelligence Store PDF #09 (₹19 Launch Offer / MRP ₹99)
    pdf_html = os.path.join(WORK, "global_dossier_d6l3.html")
    pdf_out = os.path.join(OUT, "BharatLens_D6L3_Jewar_Airport_Bharat_6G_Vision_2026.pdf")
    pdf_web = os.path.join(WEB, "notes", "BharatLens_D6L3_Jewar_Airport_Bharat_6G_Vision_2026.pdf")
    open(pdf_html, "w", encoding="utf-8").write(f"""<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"/>{fonts}<style>
    @page{{size:A4;margin:0;}} *{{box-sizing:border-box;margin:0;padding:0;}}
    body{{font-family:'Noto Sans',sans-serif;color:#0F233C;background:#FFF;-webkit-print-color-adjust:exact;print-color-adjust:exact;}}
    .page{{width:210mm;height:297mm;padding:13mm 14mm 12mm;position:relative;page-break-after:always;overflow:hidden;display:flex;flex-direction:column;justify-content:space-between;}}
    .page:last-child{{page-break-after:auto;}}
    .page.cover{{padding:0;background:#070D19;color:#FFF;}}
    .cbg{{position:absolute;inset:0;background:url('{b64(bg2)}') center/cover no-repeat;opacity:0.28;}}
    .cgrad{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(7,13,25,0.88) 0%,rgba(7,13,25,0.74) 45%,rgba(7,13,25,0.98) 100%);}}
    .cin{{position:relative;z-index:2;height:100%;padding:16mm 16mm 14mm;display:flex;flex-direction:column;justify-content:space-between;}}
    .cbar{{height:5px;background:linear-gradient(90deg,#FACC15,#38BDF8,#10B981);margin-bottom:10mm;border-radius:99px;}}
    .ctop{{display:flex;justify-content:space-between;align-items:center;}}
    .cbrand{{font-family:'Outfit',sans-serif;font-size:16pt;font-weight:900;letter-spacing:2px;color:#FACC15;}}
    .ced{{background:rgba(56,189,248,0.18);border:1.5px solid #38BDF8;color:#7DD3FC;padding:4px 12px;border-radius:99px;font-size:8.5pt;font-weight:800;}}
    .ckick{{font-size:10pt;font-weight:800;color:#38BDF8;letter-spacing:2px;margin-top:12mm;}}
    .ctitle{{font-family:'Outfit',sans-serif;font-size:26pt;font-weight:900;line-height:1.12;margin-top:4mm;}} .ctitle span{{color:#FACC15;}}
    .csub{{font-size:10.2pt;color:#CBD5E1;line-height:1.55;margin-top:5mm;}}
    .ckpis{{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin-top:9mm;}}
    .ckpi{{background:rgba(15,23,42,0.88);border:1.5px solid rgba(250,204,21,0.5);border-radius:10px;padding:10px 8px;text-align:center;}}
    .ckpi .v{{font-family:'Outfit','Noto Sans',sans-serif;font-size:14pt;font-weight:900;color:#FACC15;}} .ckpi .l{{font-size:7.3pt;color:#CBD5E1;font-weight:700;margin-top:3px;}}
    .cins{{background:rgba(15,23,42,0.86);border:1.5px solid rgba(56,189,248,0.4);border-radius:12px;padding:14px 16px;margin-top:9mm;}}
    .cinh{{font-family:'Outfit',sans-serif;font-size:11pt;font-weight:900;color:#38BDF8;letter-spacing:1.2px;margin-bottom:8px;}}
    .cing{{display:grid;grid-template-columns:1fr 1fr;gap:7px 14px;font-size:8.8pt;color:#E2E8F0;line-height:1.4;}} .cing strong{{color:#FACC15;}}
    .cfoot{{display:flex;justify-content:space-between;align-items:flex-end;border-top:1px solid rgba(148,163,184,0.3);padding-top:8px;font-size:8.5pt;color:#94A3B8;}}
    .rhead{{display:flex;justify-content:space-between;border-bottom:2px solid #0B2545;padding-bottom:5px;margin-bottom:8px;font-size:8pt;font-weight:800;color:#0B2545;letter-spacing:0.8px;}} .rhead span:last-child{{color:#D97706;}}
    .rfoot{{display:flex;justify-content:space-between;border-top:1px solid #CBD5E1;padding-top:5px;margin-top:6px;font-size:7.5pt;color:#64748B;font-weight:600;}}
    h2{{font-family:'Outfit',sans-serif;font-size:14.2pt;font-weight:900;color:#0B2545;margin-bottom:6px;}}
    h3{{font-family:'Outfit',sans-serif;font-size:10.8pt;font-weight:800;color:#0B2545;border-left:4px solid #D97706;padding-left:7px;margin:9px 0 5px;}}
    p{{font-size:8.8pt;line-height:1.48;color:#1E293B;margin-bottom:6px;}}
    .take{{background:#ECFDF5;border-left:4px solid #059669;border-radius:6px;padding:8px 11px;margin:6px 0 9px;font-size:8.5pt;color:#064E3B;line-height:1.45;}}
    .bbox{{background:#F8FAFC;border:1px solid #CBD5E1;border-radius:7px;padding:9px 11px;margin:7px 0;font-size:8.3pt;color:#0F233C;line-height:1.45;}}
    table{{width:100%;border-collapse:collapse;margin:6px 0 8px;font-size:8.2pt;}}
    th{{background:#0B2545;color:#FFF;padding:6px 8px;text-align:left;font-weight:800;}} td{{padding:5.5px 8px;border-bottom:1px solid #E2E8F0;}} tr:nth-child(even) td{{background:#F8FAFC;}}
    .grid2{{display:grid;grid-template-columns:1fr 1fr;gap:9px;margin:7px 0;}}
    .grid3{{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin:7px 0;}}
    .card{{background:#F8FAFC;border:1px solid #CBD5E1;border-top:3px solid #0B2545;border-radius:7px;padding:8px 10px;}}
    .card h4{{font-size:8.8pt;font-weight:800;color:#0B2545;margin-bottom:3px;}} .card p{{font-size:8pt;margin:0;color:#334155;}}
    .kgrid{{display:grid;grid-template-columns:repeat(4,1fr);gap:7px;margin:7px 0;}}
    .kbox{{background:#0B2545;color:#FFF;border-radius:7px;padding:8px;text-align:center;}} .kbox .kv{{font-family:'Outfit','Noto Sans',sans-serif;font-size:12pt;font-weight:900;color:#FACC15;}} .kbox .kl{{font-size:7pt;color:#CBD5E1;margin-top:2px;font-weight:700;}}
    </style></head><body>
    <div class="page cover"><div class="cbg"></div><div class="cgrad"></div><div class="cin"><div><div class="cbar"></div><div class="ctop"><span class="cbrand">BHARAT LENS HQ</span><span class="ced">GLOBAL INTELLIGENCE DOSSIER #09</span></div><div class="ckick">AVIATION INFRASTRUCTURE &amp; NEXT-GEN TELECOM • DEC 2026</div><div class="ctitle">Jewar <span>$3.5B</span> 6-Runway Mega Airport &amp; <span>Bharat 6G</span> Global Patent Push</div><div class="csub">An institutional brief analyzing Noida International Airport's 2026 commercial launch (12M → 70M passengers/year) alongside India's Bharat 6G Vision targeting 10% of global 6G patents &amp; satellite NTN networks.</div><div class="ckpis"><div class="ckpi"><div class="v">₹29,560 Cr</div><div class="l">~$3.5B JEWAR HUB</div></div><div class="ckpi"><div class="v">6 Runways</div><div class="l">70M PAX ULTIMATE</div></div><div class="ckpi"><div class="v">10% Share</div><div class="l">GLOBAL 6G PATENTS</div></div><div class="ckpi"><div class="v">THz + NTN</div><div class="l">SATELLITE 6G STACK</div></div></div><div class="cins"><div class="cinh">INSIDE THIS 6-PAGE GLOBAL BRIEFING</div><div class="cing"><div><strong>Page 2:</strong> Jewar Phase-1 Launch &amp; 6-Runway Expansion</div><div><strong>Page 3:</strong> Multi-Modal NCR Cargo &amp; Aviation Economics</div><div><strong>Page 4:</strong> Bharat 6G Vision, THz Testbeds &amp; Satellite NTN</div><div><strong>Page 5:</strong> Strategic Risk Radar &amp; 2026–2030 ROI Forecast</div><div><strong>Page 6:</strong> 12 Boardroom KPIs &amp; 5 Contrarian Insights</div><div><strong>Audience:</strong> Aviation, Telecom, Infra &amp; Global Policy Teams</div></div></div></div><div class="cfoot"><span>BharatLens HQ Research Desk • https://bharatlenshq.com</span><span>Edition: Dec 2026 • ₹19 Launch Offer</span></div></div></div>

    <div class="page"><div><div class="rhead"><span>BHARAT LENS HQ • GLOBAL INTELLIGENCE #09</span><span>AVIATION MEGA-HUB</span></div>
      <h2>1. Noida International Airport (Jewar): Dual-Hub Aviation Power for NCR</h2>
      <div class="take"><strong>Executive Takeaway:</strong> Inaugurated on March 28, 2026 with commercial flights launching June 15, 2026, Noida International Airport (Jewar) debuts with 12 million passengers/year capacity and scales across a ₹29,560 Cr (~$3.5B) master plan to 6 runways and 70M+ annual passengers — transforming Delhi NCR into a London/Tokyo-style multi-airport global transit hub.</div>
      <div class="bbox"><svg width="100%" height="118" viewBox="0 0 640 118"><rect width="640" height="118" rx="8" fill="#F8FAFC"/>
        <text x="16" y="24" font-size="12" font-weight="800" fill="#0B2545">Noida International Airport Capacity Scaling (Million Passengers / Year)</text>
        <text x="16" y="54" font-size="11" font-weight="700" fill="#0369A1">Phase 1 (Live June 2026)</text><rect x="200" y="41" width="76" height="20" rx="4" fill="#0284C7"/><text x="284" y="55" font-size="11" font-weight="800" fill="#0369A1">12M Pax/Yr (1 Runway)</text>
        <text x="16" y="88" font-size="11" font-weight="700" fill="#B45309">Full Master Plan (6 Runways)</text><rect x="200" y="75" width="340" height="20" rx="4" fill="#D97706"/><text x="548" y="89" font-size="11" font-weight="800" fill="#B45309">70M+ Pax/Yr</text>
      </svg></div>
      <table><thead><tr><th>Metric</th><th>Phase 1 (2026 Live)</th><th>Ultimate Master Plan</th></tr></thead><tbody>
        <tr><td><strong>Runways</strong></td><td>1 Operational Runway</td><td>6 Parallel/Independent Runways</td></tr>
        <tr><td><strong>Annual Passenger Capacity</strong></td><td>12 Million (MPPA)</td><td>70 Million+ (MPPA)</td></tr>
        <tr><td><strong>Project Master Cost</strong></td><td>~₹10,056 Cr Phase-1 Capex</td><td>~₹29,560 Cr (~$3.5B) Total Master Plan</td></tr>
      </tbody></table>
    </div><div class="rfoot"><span>Sources: PIB India, Ministry of Civil Aviation, Yamuna International Airport (2026)</span><span>Page 2 of 6</span></div></div>

    <div class="page"><div><div class="rhead"><span>BHARAT LENS HQ • GLOBAL INTELLIGENCE #09</span><span>CARGO &amp; LOGISTICS</span></div>
      <h2>2. Multi-Modal Freight &amp; North India Export Competitiveness</h2>
      <p>Directly integrated with the Yamuna Expressway, Eastern Peripheral Expressway, Delhi–Mumbai Industrial Corridor, and planned high-speed rail links, Jewar's multi-modal cargo hub cuts air-freight turnaround for Uttar Pradesh electronics, pharma, and apparel exporters.</p>
      <div class="grid2">
        <div class="card"><h4>Decongesting IGI Delhi</h4><p>Absorbs surging domestic &amp; international wide-body slots, unlocking higher airline fleet utilization across India's 1,000+ aircraft orderbook.</p></div>
        <div class="card"><h4>MRO &amp; Aerospace Ecosystem</h4><p>Dedicated Maintenance, Repair &amp; Overhaul (MRO) zones keep billions of dollars in aircraft servicing revenue inside India.</p></div>
      </div>
    </div><div class="rfoot"><span>BharatLens HQ • Multi-Modal Aviation Analysis</span><span>Page 3 of 6</span></div></div>

    <div class="page"><div><div class="rhead"><span>BHARAT LENS HQ • GLOBAL INTELLIGENCE #09</span><span>BHARAT 6G VISION</span></div>
      <h2>3. Bharat 6G Vision: 10% Global Patents &amp; Satellite Non-Terrestrial Networks</h2>
      <div class="take"><strong>Telecom Inflection:</strong> Having moved from 4G importer to the world's fastest 5G deployer, India's Bharat 6G Vision (DoT + Bharat 6G Alliance) targets at least 10% of global 6G patents, Terahertz (THz) spectrum leadership, and seamless satellite-terrestrial (NTN) ubiquitous connectivity by 2030.</div>
      <div class="grid3">
        <div class="card"><h4>10% Global 6G IPR</h4><p>Active Indian technical submissions to ITU &amp; 3GPP backed by IITs, startups &amp; Telecom Technology Development Fund (TTDF).</p></div>
        <div class="card"><h4>Terahertz (THz) Testbeds</h4><p>Indigenous 6G THz and advanced optical testbeds paving the way for ultra-low latency AI-native networks.</p></div>
        <div class="card"><h4>Satellite NTN Fusion</h4><p>Hybrid terrestrial-satellite constellations bring zero-dead-zone broadband to rural, Himalayan, and maritime corridors.</p></div>
      </div>
    </div><div class="rfoot"><span>Sources: Department of Telecommunications (DoT), Bharat 6G Alliance, PIB (2026)</span><span>Page 4 of 6</span></div></div>

    <div class="page"><div><div class="rhead"><span>BHARAT LENS HQ • GLOBAL INTELLIGENCE #09</span><span>RISK RADAR &amp; 2030 FORECAST</span></div>
      <h2>4. Strategic Risk Radar &amp; 2026–2030 Global ROI Forecast</h2>
      <table><thead><tr><th>Risk Vector</th><th>Severity</th><th>Operational / Policy Mitigation Signal</th></tr></thead><tbody>
        <tr><td><strong>Last-Mile Transit Bottlenecks (Jewar)</strong></td><td><strong>MEDIUM–HIGH</strong></td><td>Fast-tracked expressway interchanges + RRTS/high-speed rail corridor linking Noida, Greater Noida &amp; Delhi.</td></tr>
        <tr><td><strong>Global 6G Standard Fragmentation</strong></td><td><strong>MEDIUM</strong></td><td>India's Call to Action for 6G Leadership aligns B6GA with US, EU, Japan &amp; South Korea open-RAN alliances.</td></tr>
        <tr><td><strong>Airline Slot &amp; MRO Ramp-Up</strong></td><td><strong>LOW–MEDIUM</strong></td><td>Record Air India &amp; IndiGo fleet deliveries guarantee rapid Phase-1 to Phase-2 utilization.</td></tr>
      </tbody></table>
      <div class="bbox"><svg width="100%" height="114" viewBox="0 0 640 114"><rect width="640" height="114" rx="8" fill="#F8FAFC"/>
        <text x="16" y="22" font-size="11.5" font-weight="800" fill="#0B2545">Aviation &amp; 6G Sovereignty Roadmap (2026 → 2030)</text>
        <line x1="40" y1="64" x2="600" y2="64" stroke="#0B2545" stroke-width="3"/>
        <circle cx="95" cy="64" r="9" fill="#D97706"/><text x="65" y="46" font-size="10.5" font-weight="800" fill="#B45309">2026</text><text x="48" y="88" font-size="9.5" fill="#334155">Jewar Live (12M) &amp;</text><text x="48" y="101" font-size="9.5" fill="#334155">6G THz Testbeds</text>
        <circle cx="315" cy="64" r="9" fill="#0284C7"/><text x="285" y="46" font-size="10.5" font-weight="800" fill="#0369A1">2028</text><text x="262" y="88" font-size="9.5" fill="#334155">Jewar Phase-2 &amp;</text><text x="262" y="101" font-size="9.5" fill="#334155">3GPP 6G Standards</text>
        <circle cx="545" cy="64" r="9" fill="#059669"/><text x="518" y="46" font-size="10.5" font-weight="800" fill="#047857">2030</text><text x="492" y="88" font-size="9.5" fill="#334155">6G Commercial Launch</text><text x="492" y="101" font-size="9.5" fill="#334155">&amp; 70M NCR Hub</text>
      </svg></div>
    </div><div class="rfoot"><span>BharatLens HQ • Risk Radar &amp; Global Forecast</span><span>Page 5 of 6</span></div></div>

    <div class="page"><div><div class="rhead"><span>BHARAT LENS HQ • GLOBAL INTELLIGENCE #09</span><span>BOARDROOM CHEAT-SHEET</span></div>
      <h2>5. 12 Boardroom KPIs &amp; 5 Contrarian Insights</h2>
      <div class="kgrid">
        <div class="kbox"><div class="kv">₹29,560 Cr</div><div class="kl">JEWAR MASTER PLAN</div></div>
        <div class="kbox"><div class="kv">~$3.5B</div><div class="kl">USD EQUIVALENT</div></div>
        <div class="kbox"><div class="kv">6 Runways</div><div class="kl">ULTIMATE DESIGN</div></div>
        <div class="kbox"><div class="kv">12M Pax</div><div class="kl">PHASE-1 LIVE 2026</div></div>
        <div class="kbox"><div class="kv">70M+ Pax</div><div class="kl">ULTIMATE CAPACITY</div></div>
        <div class="kbox"><div class="kv">Jun 15, 2026</div><div class="kl">COMMERCIAL LAUNCH</div></div>
        <div class="kbox"><div class="kv">10%+</div><div class="kl">6G PATENT TARGET</div></div>
        <div class="kbox"><div class="kv">1,000x</div><div class="kl">PEAK SPEED VS 5G</div></div>
        <div class="kbox"><div class="kv">THz Band</div><div class="kl">SPECTRUM TESTBED</div></div>
        <div class="kbox"><div class="kv">NTN Sat</div><div class="kl">ZERO DEAD ZONES</div></div>
        <div class="kbox"><div class="kv">B6GA</div><div class="kl">INDUSTRY ALLIANCE</div></div>
        <div class="kbox"><div class="kv">2030</div><div class="kl">6G DEPLOY TARGET</div></div>
      </div>
      <h3>5 Contrarian Insights for Global Decision-Makers</h3>
      <div class="bbox">
        <strong>1. Cargo is Jewar's hidden profit engine:</strong> Located at the heart of Uttar Pradesh's electronics &amp; manufacturing belt, air-cargo yields will scale faster than passenger retail.<br/>
        <strong>2. Dual-airport NCR unlocks international long-haul hubs:</strong> India can finally reclaim Europe–Asia transit traffic currently captured by Dubai and Doha.<br/>
        <strong>3. 6G patent royalty reversal:</strong> Capturing 10% of global 6G IPR turns India from a net telecom royalty payer into a standard-essential patent earner.<br/>
        <strong>4. Satellite NTN solves last-mile geography permanently:</strong> Eliminates tower capex across Himalayan borders, islands, and rural districts.<br/>
        <strong>5. Aviation + 6G converge in smart logistics:</strong> Autonomous air-cargo yards and real-time digital-twin air traffic control require sub-millisecond 6G networks.
      </div>
      <div class="bbox"><strong>Verified Primary Sources:</strong> Press Information Bureau (PIB India) • Ministry of Civil Aviation (MoCA) • Department of Telecommunications (DoT) • Bharat 6G Alliance • BharatLens HQ (<a href="https://bharatlenshq.com">bharatlenshq.com</a>).</div>
    </div><div class="rfoot"><span>© 2026 BharatLens HQ — Single-User Non-Resale License</span><span>Page 6 of 6</span></div></div>
    </body></html>""")

    with sync_playwright() as p:
        b = p.chromium.launch()
        p1 = b.new_page(viewport={"width": 1080, "height": 1350})
        p1.goto("file:///" + ig_html.replace("\\", "/"), wait_until="networkidle")
        p1.screenshot(path=ig_png, type="png")
        shutil.copy2(ig_png, os.path.join(WEB, "assets", "social", "d6l3_jewar_v3_cover.png"))

        p2 = b.new_page(viewport={"width": 1600, "height": 900})
        p2.goto("file:///" + x_html.replace("\\", "/"), wait_until="networkidle")
        p2.screenshot(path=x_png, type="png")

        p3 = b.new_page()
        p3.goto("file:///" + pdf_html.replace("\\", "/"), wait_until="networkidle")
        p3.pdf(path=pdf_out, format="A4", print_background=True)
        shutil.copy2(pdf_out, pdf_web)
        b.close()

    # 100% Crisp International English Articles (#39 & #40)
    articles = [
        {
            "id": "noida-international-airport-jewar-29560-crore-6-runways-mega-hub-2026",
            "title": "Noida International Airport (Jewar) ₹29,560 Cr ($3.5B) Mega Hub: Inside India's 6-Runway, 70M-Passenger Aviation Gateway",
            "titleHi": "Noida International Airport (Jewar) — Global Aviation Hub Analysis",
            "category": "Infrastructure & Aviation",
            "series": "India Infrastructure Intelligence",
            "date": "2026-12-27",
            "readTime": "6 min read",
            "cover": "/assets/covers/d6l3_jewar_airport_cover.jpg",
            "summary": "Inaugurated on March 28, 2026 with commercial flights launching June 15, 2026, Noida International Airport (Jewar) debuts with 12M passenger capacity and scales to 6 runways and 70M+ passengers/year.",
            "keyStats": [
                {"value": "₹29,560 Cr", "label": "~$3.5B Master Plan"},
                {"value": "6 Runways", "label": "Multi-Hub Design"},
                {"value": "70M+ Pax", "label": "Ultimate Capacity/Yr"},
                {"value": "June 2026", "label": "Commercial Launch"}
            ],
            "sections": [
                {"heading": "Transforming Delhi NCR Into a Dual-Airport Global Hub", "body": "With India's airlines holding over 1,000 aircraft on order, Jewar relieves slot congestion at Delhi's IGI Airport and positions North India to capture Europe–Asia long-haul transit traffic."},
                {"heading": "Multi-Modal Cargo & Industrial Corridor Integration", "body": "Directly linked to the Yamuna Expressway and planned high-speed rail corridors, Jewar's integrated air-cargo and MRO hub accelerates electronics, pharmaceutical, and manufacturing exports across Uttar Pradesh."}
            ],
            "sources": ["PIB India (2026)", "Ministry of Civil Aviation (MoCA)"]
        },
        {
            "id": "bharat-6g-vision-india-10-percent-global-patents-satellite-ntn-2026",
            "title": "Bharat 6G Vision: How India Is Targeting 10% of Global 6G Patents, Terahertz Testbeds & Satellite Internet by 2030",
            "titleHi": "Bharat 6G Vision — Global Telecom Standards & Satellite NTN Analysis",
            "category": "Science & Deep Tech",
            "series": "Global Tech Intelligence",
            "date": "2026-12-27",
            "readTime": "5 min read",
            "cover": "/assets/covers/d6l3_bharat_6g_vision_cover.jpg",
            "summary": "Led by the Department of Telecommunications and the Bharat 6G Alliance, India is advancing Terahertz (THz) testbeds, ITU/3GPP standard submissions, and hybrid satellite-terrestrial Non-Terrestrial Networks (NTN).",
            "keyStats": [
                {"value": "10%+", "label": "Global 6G Patent Goal"},
                {"value": "THz Band", "label": "Indigenous Testbeds"},
                {"value": "NTN Sat", "label": "Ubiquitous Coverage"},
                {"value": "2030", "label": "Target Commercial Rollout"}
            ],
            "sections": [
                {"heading": "From Telecom Adopter to Global Standard-Setter", "body": "Funded through the Telecom Technology Development Fund (TTDF) and driven by IITs and domestic startups within the Bharat 6G Alliance, India is actively contributing Ubiquitous Connectivity frameworks to ITU and 3GPP."},
                {"heading": "Fusing Terrestrial Networks With Satellite Constellations", "body": "Hybrid 5G/6G Non-Terrestrial Networks (NTN) bridge rural, mountainous, and maritime dead zones where traditional fiber and tower rollouts remain uneconomical."}
            ],
            "sources": ["Department of Telecommunications (DoT)", "Bharat 6G Alliance / PIB (2026)"]
        }
    ]
    open(os.path.join(WORK, "web_articles_d6l3.json"), "w", encoding="utf-8").write(json.dumps(articles, ensure_ascii=False, indent=2))

    product = {
        "id": "note-d6l3-jewar-airport-bharat-6g-vision-2026",
        "title": "Jewar $3.5B 6-Runway Mega Airport & Bharat 6G Patent Push — Global Intelligence Dossier #09",
        "titleHi": "जेवर ₹29,560 Cr मेगा एयरपोर्ट व Bharat 6G विज़न — ग्लोबल डोसियर #09",
        "category": "soft-digital",
        "categoryName": "Soft Digital Products",
        "type": "Soft Digital PDF",
        "price": 19,
        "priceInr": 19,
        "mrp": 99,
        "mrpInr": 99,
        "badge": "🔥 35% OFF Launch Offer",
        "pages": "6 Pages • Global Research Dossier",
        "file": "/notes/BharatLens_D6L3_Jewar_Airport_Bharat_6G_Vision_2026.pdf",
        "fileUrl": "/notes/BharatLens_D6L3_Jewar_Airport_Bharat_6G_Vision_2026.pdf",
        "cover": "/assets/covers/d6l3_jewar_airport_cover.jpg",
        "articleId": "noida-international-airport-jewar-29560-crore-6-runways-mega-hub-2026",
        "date": "2026-12-27",
        "keywords": ["jewar airport", "noida international airport", "29560 crore", "6 runways", "70 million passengers", "bharat 6g vision", "6g patents india", "satellite internet ntn"],
        "summary": "6-page Economist/McKinsey-grade international research dossier analyzing Noida International Airport (Jewar) 6-runway hub and India's Bharat 6G Vision targeting 10% global 6G patents & satellite NTN."
    }
    open(os.path.join(WORK, "store_product_d6l3.json"), "w", encoding="utf-8").write(json.dumps(product, ensure_ascii=False, indent=2))
    print(f"D6L3_ASSETS_ALL_OK | PDF={os.path.getsize(pdf_out)//1024} KB", flush=True)


if __name__ == "__main__":
    main()
