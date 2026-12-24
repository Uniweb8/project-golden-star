import os
import shutil
from playwright.sync_api import sync_playwright

OUT_DIR = r"C:\Users\HP\.gemini\antigravity\scratch\Project-Golden-Star\workspace\05_finished_good\test_cycle_2026_12_23"
ART_DIR = r"C:\Users\HP\.gemini\antigravity\brain\2a11192a-dfa4-417e-9ef2-9474ed1613dd"
os.makedirs(OUT_DIR, exist_ok=True)

ASSETS = [
    ("YT_Thumbnail_UNSC_9th_Bid.png", 1280, 720, """<!DOCTYPE html><html><head>
    <link href="https://fonts.googleapis.com/css2?family=Noto+Sans+Devanagari:wght@700;800&family=Playfair+Display:ital,wght@0,800;1,700&family=Poppins:wght@700;800;900&display=swap" rel="stylesheet">
    <style>*{margin:0;padding:0;box-sizing:border-box;} body{width:1280px;height:720px;background:#FFFFFF;font-family:'Poppins','Noto Sans Devanagari',sans-serif;overflow:hidden;position:relative;}</style>
    </head><body>
      <div style="position:absolute;inset:0;background:radial-gradient(#CBD5E1 1.4px,transparent 1.4px);background-size:28px 28px;"></div>
      <div style="position:absolute;top:0;left:0;right:0;height:14px;background:linear-gradient(90deg,#F97316 33%,#FFFFFF 33%,#FFFFFF 66%,#059669 66%);"></div>
      <div style="position:relative;z-index:2;display:grid;grid-template-columns:1.18fr 0.82fr;height:100%;padding:54px 56px;align-items:center;gap:30px;">
        <div>
          <div style="display:inline-block;background:#0F172A;color:#fff;padding:10px 22px;border-radius:999px;font-size:20px;font-weight:800;letter-spacing:.05em;margin-bottom:22px;">BHARAT LENS • GEOPOLITICS</div>
          <div style="font-size:88px;font-weight:900;line-height:0.98;color:#0F172A;letter-spacing:-0.03em;">INDIA'S <span style="color:#2563EB;">9TH</span><br>UNSC BID!</div>
          <div style="font-size:38px;font-weight:800;color:#E11D48;margin-top:18px;">2028–29 में क्यों है इतना बड़ा दांव?</div>
          <div style="display:flex;gap:14px;margin-top:26px;">
            <span style="background:#EFF6FF;border:2.5px solid #2563EB;color:#1E3A8A;padding:10px 22px;border-radius:14px;font-size:24px;font-weight:800;">8 Prior Terms</span>
            <span style="background:#ECFDF5;border:2.5px solid #059669;color:#065F46;padding:10px 22px;border-radius:14px;font-size:24px;font-weight:800;">184 / 192 Votes</span>
          </div>
        </div>
        <div style="background:#0F172A;border-radius:28px;padding:34px;color:#fff;text-align:center;box-shadow:0 22px 48px rgba(15,23,42,.24);border:4px solid #2563EB;">
          <div style="font-size:20px;font-weight:700;color:#38BDF8;letter-spacing:.08em;">UNSC STRUCTURE</div>
          <svg width="290" height="290" viewBox="0 0 300 300" style="margin:14px auto;display:block;">
            <circle cx="150" cy="150" r="102" fill="none" stroke="#1E293B" stroke-width="44"/>
            <circle cx="150" cy="150" r="102" fill="none" stroke="#3B82F6" stroke-width="44" stroke-dasharray="427 641" transform="rotate(-90 150 150)"/>
            <circle cx="150" cy="150" r="102" fill="none" stroke="#F43F5E" stroke-width="48" stroke-dasharray="214 641" stroke-dashoffset="-427" transform="rotate(-90 150 150)"/>
            <text x="150" y="148" text-anchor="middle" font-size="56" font-weight="900" fill="#FFFFFF">15</text>
            <text x="150" y="182" text-anchor="middle" font-size="18" font-weight="700" fill="#CBD5E1">SEATS</text>
          </svg>
          <div style="font-size:24px;font-weight:800;color:#34D399;">5 P5 (Veto) • 10 Elected</div>
        </div>
      </div>
    </body></html>"""),

    ("IG_FB_Infographic_UNSC_9th_Bid.png", 1080, 1350, """<!DOCTYPE html><html><head>
    <link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@700&family=Noto+Sans+Devanagari:wght@600;700;800&family=Playfair+Display:ital,wght@0,800;1,700&family=Poppins:wght@600;700;800;900&display=swap" rel="stylesheet">
    <style>*{margin:0;padding:0;box-sizing:border-box;} body{width:1080px;height:1350px;background:#FFFFFF;font-family:'Poppins','Noto Sans Devanagari',sans-serif;padding:54px;display:flex;flex-direction:column;justify-content:space-between;position:relative;}</style>
    </head><body>
      <div style="position:absolute;inset:0;background:radial-gradient(#CBD5E1 1.4px,transparent 1.4px);background-size:28px 28px;z-index:0;"></div>
      <div style="position:relative;z-index:2;display:flex;justify-content:space-between;align-items:center;border-bottom:3px solid #E2E8F0;padding-bottom:18px;">
        <span style="background:#0F172A;color:#fff;padding:10px 24px;border-radius:999px;font-size:20px;font-weight:800;">BHARAT LENS • DATA CARD</span>
        <span style="font-family:'JetBrains Mono',monospace;font-size:20px;font-weight:700;color:#2563EB;">@BharatLens_HQ</span>
      </div>
      <div style="position:relative;z-index:2;margin-top:16px;">
        <div style="font-family:'JetBrains Mono',monospace;font-size:20px;font-weight:700;color:#E11D48;">GEOPOLITICS EXPLAINER • 2028–29</div>
        <h1 style="font-size:66px;font-weight:900;line-height:1.05;color:#0F172A;margin-top:8px;">INDIA'S <span style="color:#2563EB;">9TH UNSC</span> TERM BID</h1>
        <p style="font-size:28px;font-weight:700;color:#475569;margin-top:8px;">संयुक्त राष्ट्र सुरक्षा परिषद में भारत की मज़बूत दावेदारी क्यों अहम है?</p>
      </div>
      <div style="position:relative;z-index:2;display:grid;grid-template-columns:1fr 1fr;gap:22px;margin:18px 0;">
        <div style="background:#EFF6FF;border:2.5px solid #93C5FD;border-radius:22px;padding:24px;">
          <div style="font-family:'JetBrains Mono',monospace;font-size:52px;font-weight:800;color:#2563EB;">8 → 9</div>
          <div style="font-size:22px;font-weight:700;color:#1E3A8A;margin-top:6px;">Previous Terms (1950–2022)<br>Now Bidding for 2028–29</div>
        </div>
        <div style="background:#ECFDF5;border:2.5px solid #6EE7B7;border-radius:22px;padding:24px;">
          <div style="font-family:'JetBrains Mono',monospace;font-size:52px;font-weight:800;color:#059669;">184/192</div>
          <div style="font-size:22px;font-weight:700;color:#065F46;margin-top:6px;">Historic Votes Won in<br>2021–22 UNSC Election</div>
        </div>
      </div>
      <div style="position:relative;z-index:2;display:flex;flex-direction:column;gap:18px;">
        <div style="background:#fff;border:2px solid #E2E8F0;border-left:10px solid #2563EB;border-radius:18px;padding:22px 26px;box-shadow:0 8px 20px rgba(15,23,42,.05);">
          <div style="font-size:26px;font-weight:800;color:#2563EB;">01. Global Leadership &amp; Scale</div>
          <div style="font-size:22px;color:#334155;margin-top:4px;">दुनिया की सबसे बड़ी आबादी (#1) और 5वीं सबसे बड़ी अर्थव्यवस्था का प्रतिनिधित्व।</div>
        </div>
        <div style="background:#fff;border:2px solid #E2E8F0;border-left:10px solid #059669;border-radius:18px;padding:22px 26px;box-shadow:0 8px 20px rgba(15,23,42,.05);">
          <div style="font-size:26px;font-weight:800;color:#059669;">02. UNSC Reform &amp; Global South</div>
          <div style="font-size:22px;color:#334155;margin-top:4px;">1945 के पुराने ढांचे में बदलाव और विकासशील देशों की मज़बूत आवाज़।</div>
        </div>
        <div style="background:#fff;border:2px solid #E2E8F0;border-left:10px solid #E11D48;border-radius:18px;padding:22px 26px;box-shadow:0 8px 20px rgba(15,23,42,.05);">
          <div style="font-size:26px;font-weight:800;color:#E11D48;">03. Counter-Terrorism &amp; Indo-Pacific</div>
          <div style="font-size:22px;color:#334155;margin-top:4px;">आतंकवाद के खिलाफ ज़ीरो टॉलरेंस और हिंद-प्रशांत क्षेत्र में शांति।</div>
        </div>
      </div>
      <div style="position:relative;z-index:2;background:#0F172A;color:#fff;border-radius:18px;padding:22px 28px;display:flex;justify-content:space-between;align-items:center;">
        <span style="font-family:'Playfair Display',Georgia,serif;font-style:italic;font-size:28px;font-weight:800;">“21st Century Diplomatic Power”</span>
        <span style="font-family:'JetBrains Mono',monospace;font-size:18px;color:#34D399;font-weight:700;">SAVE &amp; SHARE</span>
      </div>
    </body></html>"""),

    ("X_Post1_UNSC_FactCard.png", 1200, 675, """<!DOCTYPE html><html><head>
    <link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@700&family=Poppins:wght@600;700;800;900&display=swap" rel="stylesheet">
    <style>*{margin:0;padding:0;box-sizing:border-box;} body{width:1200px;height:675px;background:#FFFFFF;font-family:'Poppins',sans-serif;padding:48px 54px;display:flex;flex-direction:column;justify-content:space-between;position:relative;}</style>
    </head><body>
      <div style="position:absolute;inset:0;background:radial-gradient(#CBD5E1 1.2px,transparent 1.2px);background-size:26px 26px;z-index:0;"></div>
      <div style="position:relative;z-index:2;display:flex;justify-content:space-between;align-items:center;">
        <span style="background:#0F172A;color:#fff;padding:8px 20px;border-radius:999px;font-size:16px;font-weight:800;">BHARAT LENS • FACT CARD</span>
        <span style="font-family:'JetBrains Mono',monospace;font-size:17px;color:#2563EB;font-weight:700;">@BharatLens_HQ</span>
      </div>
      <div style="position:relative;z-index:2;">
        <div style="font-size:58px;font-weight:900;color:#0F172A;line-height:1.05;">INDIA'S <span style="color:#2563EB;">9TH UNSC</span> TERM BID (2028–29)</div>
        <div style="font-size:22px;color:#475569;margin-top:8px;">From 1950–51 to 2028–29: India's unbroken diplomatic trust at the UN Security Council.</div>
      </div>
      <div style="position:relative;z-index:2;display:grid;grid-template-columns:repeat(3,1fr);gap:20px;">
        <div style="background:#EFF6FF;border:2px solid #93C5FD;border-radius:18px;padding:24px;">
          <div style="font-family:'JetBrains Mono',monospace;font-size:48px;font-weight:800;color:#2563EB;">8 Terms</div>
          <div style="font-size:18px;font-weight:700;color:#1E3A8A;margin-top:6px;">Completed Since 1950</div>
        </div>
        <div style="background:#ECFDF5;border:2px solid #6EE7B7;border-radius:18px;padding:24px;">
          <div style="font-family:'JetBrains Mono',monospace;font-size:48px;font-weight:800;color:#059669;">184 / 192</div>
          <div style="font-size:18px;font-weight:700;color:#065F46;margin-top:6px;">Votes in 2021–22 Term</div>
        </div>
        <div style="background:#FFFBEB;border:2px solid #FCD34D;border-radius:18px;padding:24px;">
          <div style="font-family:'JetBrains Mono',monospace;font-size:48px;font-weight:800;color:#D97706;">2028–29</div>
          <div style="font-size:18px;font-weight:700;color:#92400E;margin-top:6px;">Asia-Pacific Seat Bid</div>
        </div>
      </div>
      <div style="position:relative;z-index:2;border-top:2px solid #E2E8F0;padding-top:14px;display:flex;justify-content:space-between;font-family:'JetBrains Mono',monospace;font-size:15px;color:#475569;">
        <span>Source: MEA / United Nations Records</span>
        <span>YouTube &amp; X: @BharatLens_HQ</span>
      </div>
    </body></html>"""),

    ("X_Post2_UNSC_ReformChart.png", 1200, 675, """<!DOCTYPE html><html><head>
    <link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@700&family=Poppins:wght@600;700;800;900&display=swap" rel="stylesheet">
    <style>*{margin:0;padding:0;box-sizing:border-box;} body{width:1200px;height:675px;background:#FFFFFF;font-family:'Poppins',sans-serif;padding:48px 54px;display:flex;flex-direction:column;justify-content:space-between;position:relative;}</style>
    </head><body>
      <div style="position:absolute;inset:0;background:radial-gradient(#CBD5E1 1.2px,transparent 1.2px);background-size:26px 26px;z-index:0;"></div>
      <div style="position:relative;z-index:2;display:flex;justify-content:space-between;align-items:center;">
        <span style="background:#0F172A;color:#fff;padding:8px 20px;border-radius:999px;font-size:16px;font-weight:800;">BHARAT LENS • DATA VISUAL</span>
        <span style="font-family:'JetBrains Mono',monospace;font-size:17px;color:#059669;font-weight:700;">UNSC REFORM • @BharatLens_HQ</span>
      </div>
      <div style="position:relative;z-index:2;display:grid;grid-template-columns:1.1fr 0.9fr;gap:36px;align-items:center;">
        <div>
          <div style="font-size:48px;font-weight:900;color:#0F172A;line-height:1.08;">Why <span style="color:#E11D48;">1945 UNSC</span> Needs 21st Century Reform</div>
          <p style="font-size:20px;color:#475569;margin-top:14px;line-height:1.5;">Only 5 nations hold permanent veto power while the Global South — including the world's #1 population &amp; 5th largest economy — pushes for equitable representation.</p>
          <div style="margin-top:20px;display:flex;gap:14px;">
            <span style="background:#FFF1F2;border:2px solid #FDA4AF;color:#9F1239;padding:8px 16px;border-radius:10px;font-weight:700;">5 Permanent (33%)</span>
            <span style="background:#EFF6FF;border:2px solid #93C5FD;color:#1E3A8A;padding:8px 16px;border-radius:10px;font-weight:700;">10 Elected (67%)</span>
          </div>
        </div>
        <div style="text-align:center;">
          <svg width="310" height="310" viewBox="0 0 320 320">
            <circle cx="160" cy="160" r="110" fill="none" stroke="#E2E8F0" stroke-width="48"/>
            <circle cx="160" cy="160" r="110" fill="none" stroke="#2563EB" stroke-width="48" stroke-dasharray="461 691" transform="rotate(-90 160 160)"/>
            <circle cx="160" cy="160" r="110" fill="none" stroke="#E11D48" stroke-width="52" stroke-dasharray="230 691" stroke-dashoffset="-461" transform="rotate(-90 160 160)"/>
            <text x="160" y="158" text-anchor="middle" font-family="JetBrains Mono" font-size="56" font-weight="800" fill="#0F172A">15</text>
            <text x="160" y="192" text-anchor="middle" font-size="18" font-weight="700" fill="#475569">UNSC SEATS</text>
          </svg>
        </div>
      </div>
      <div style="position:relative;z-index:2;border-top:2px solid #E2E8F0;padding-top:14px;display:flex;justify-content:space-between;font-family:'JetBrains Mono',monospace;font-size:15px;color:#475569;">
        <span>P5: US, UK, France, Russia, China</span>
        <span>Follow @BharatLens_HQ for Daily Data</span>
      </div>
    </body></html>""")
]

with sync_playwright() as p:
    b = p.chromium.launch()
    for fname, w, h, html in ASSETS:
        page = b.new_page(viewport={"width": w, "height": h}, device_scale_factor=1)
        page.set_content(html, wait_until="networkidle")
        page.evaluate("() => document.fonts.ready")
        out_p = os.path.join(OUT_DIR, fname)
        page.screenshot(path=out_p, type="png")
        shutil.copy2(out_p, os.path.join(ART_DIR, fname))
        page.close()
        print("Saved:", out_p)
    b.close()
