import os
from playwright.sync_api import sync_playwright

OUT_DIR = r"C:\Users\HP\.gemini\antigravity\scratch\Project-Golden-Star\workspace\05_finished_good\loop2_2026_12_23"
os.makedirs(OUT_DIR, exist_ok=True)

COMMON_SVG_FLAGS = {
    "IN": '<svg width="42" height="28" viewBox="0 0 27 18" style="border-radius:4px;border:1.5px solid #fff;"><rect width="27" height="6" fill="#FF9933"/><rect y="6" width="27" height="6" fill="#FFF"/><rect y="12" width="27" height="6" fill="#138808"/><circle cx="13.5" cy="9" r="2.1" fill="none" stroke="#000080" stroke-width="0.9"/></svg>',
    "EU": '<svg width="42" height="28" viewBox="0 0 27 18" style="border-radius:4px;border:1.5px solid #fff;"><rect width="27" height="18" fill="#003399"/><circle cx="13.5" cy="9" r="5" fill="none" stroke="#FFCC00" stroke-width="1.4" stroke-dasharray="1.4 2.1"/></svg>',
    "CA": '<svg width="42" height="28" viewBox="0 0 27 18" style="border-radius:4px;border:1.5px solid #fff;"><rect width="7" height="18" fill="#D80621"/><rect x="7" width="13" height="18" fill="#FFF"/><rect x="20" width="7" height="18" fill="#D80621"/><circle cx="13.5" cy="9" r="3" fill="#D80621"/></svg>',
    "US": '<svg width="42" height="28" viewBox="0 0 27 18" style="border-radius:4px;border:1.5px solid #fff;"><rect width="27" height="18" fill="#B22234"/><path d="M0 3H27M0 7H27M0 11H27M0 15H27" stroke="#FFF" stroke-width="1.8"/><rect width="12" height="10" fill="#3C3B6E"/></svg>',
}

def render_img(html: str, width: int, height: int, out_path: str):
    tmp = out_path + ".html"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(html)
    with sync_playwright() as p:
        b = p.chromium.launch()
        page = b.new_page(viewport={"width": width, "height": height}, device_scale_factor=1)
        page.goto("file:///" + tmp.replace("\\", "/"), wait_until="networkidle")
        page.evaluate("() => document.fonts.ready")
        page.screenshot(path=out_path, type="png")
        b.close()
    os.remove(tmp)
    print("Saved graphic:", out_path)

# 1. X Thread Card #1 (16:9 1600x900) — Dark Navy 1-Second Shock Visual
X_CARD1_HTML = f"""<!DOCTYPE html><html><head><meta charset="UTF-8"/>
<link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@700;800&family=Poppins:wght@700;800;900&display=swap" rel="stylesheet">
<style>*{{box-sizing:border-box;margin:0;padding:0;}}body{{width:1600px;height:900px;background:#0B1120;color:#F8FAFC;font-family:'Poppins',sans-serif;padding:54px 64px;position:relative;overflow:hidden;}}
.grid{{position:absolute;inset:0;background-image:linear-gradient(rgba(56,189,248,.07) 1.5px,transparent 1.5px),linear-gradient(90deg,rgba(56,189,248,.07) 1.5px,transparent 1.5px);background-size:48px 48px;}}
.top{{position:relative;z-index:2;display:flex;justify-content:space-between;align-items:center;border-bottom:2px solid rgba(148,163,184,.2);padding-bottom:18px;}}
.brand{{font-family:'JetBrains Mono';font-size:22px;font-weight:800;color:#FACC15;letter-spacing:.08em;display:flex;align-items:center;gap:12px;}}
.main{{position:relative;z-index:2;margin-top:34px;display:grid;grid-template-columns:1.1fr .9fr;gap:38px;align-items:center;}}
.big-stat{{background:rgba(15,23,42,.92);border:2.5px solid #F59E0B;border-radius:26px;padding:34px;box-shadow:0 0 50px rgba(245,158,11,.18);}}
</style></head><body><div class="grid"></div>
<div class="top">
  <div class="brand">{COMMON_SVG_FLAGS['IN']} BHARAT LENS • GLOBAL DATA BRIEF</div>
  <div style="font-family:'JetBrains Mono';font-size:20px;color:#38BDF8;font-weight:800;">DEC 2026 TRADE HAT-TRICK</div>
</div>
<div class="main">
  <div>
    <div style="font-family:'JetBrains Mono';font-size:20px;color:#34D399;font-weight:800;margin-bottom:10px;">12–16 DECEMBER 2026 • G7 BREAKTHROUGH</div>
    <h1 style="font-size:74px;font-weight:900;line-height:1.02;letter-spacing:-0.02em;">2 BILLION PEOPLE.<br><span style="color:#FACC15;">99% DUTY-FREE</span> EXPORTS.</h1>
    <p style="font-size:26px;color:#CBD5E1;margin-top:20px;line-height:1.4;">The world's 4th largest economy just locked trade frameworks across all G7 markets in 5 days.</p>
    <div style="display:flex;gap:14px;margin-top:28px;align-items:center;">
      {COMMON_SVG_FLAGS['IN']} <span style="font-size:24px;color:#64748B;">→</span> {COMMON_SVG_FLAGS['EU']} {COMMON_SVG_FLAGS['CA']} {COMMON_SVG_FLAGS['US']}
      <span style="font-family:'JetBrains Mono';font-size:20px;color:#FACC15;margin-left:8px;">EU FTA + CANADA CEPA + US PACT</span>
    </div>
  </div>
  <div style="display:flex;flex-direction:column;gap:20px;">
    <div class="big-stat" style="display:flex;justify-content:space-between;align-items:center;">
      <div><div style="font-size:22px;color:#94A3B8;font-weight:700;">INDIA–EU FTA</div><div style="font-size:30px;font-weight:900;margin-top:4px;">Combined GDP</div></div>
      <div style="font-family:'JetBrains Mono';font-size:66px;font-weight:800;color:#FACC15;">$24T</div>
    </div>
    <div class="big-stat" style="border-color:#10B981;display:flex;justify-content:space-between;align-items:center;">
      <div><div style="font-size:22px;color:#94A3B8;font-weight:700;">PREFERENTIAL ACCESS</div><div style="font-size:30px;font-weight:900;margin-top:4px;">Indian Exports</div></div>
      <div style="font-family:'JetBrains Mono';font-size:66px;font-weight:800;color:#10B981;">99%+</div>
    </div>
    <div class="big-stat" style="border-color:#38BDF8;display:flex;justify-content:space-between;align-items:center;">
      <div><div style="font-size:22px;color:#94A3B8;font-weight:700;">DOMESTIC SAFEGUARD</div><div style="font-size:30px;font-weight:900;margin-top:4px;">Dairy &amp; Cereals</div></div>
      <div style="font-family:'JetBrains Mono';font-size:48px;font-weight:800;color:#38BDF8;">100% SAFE</div>
    </div>
  </div>
</div>
</body></html>"""
render_img(X_CARD1_HTML, 1600, 900, os.path.join(OUT_DIR, "X_Trade_ShockCard_16x9.png"))

# 2. X Thread Card #2 (16:9 1600x900) — Sector Winners & 4th Economy Contrast
X_CARD2_HTML = f"""<!DOCTYPE html><html><head><meta charset="UTF-8"/>
<link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@700;800&family=Poppins:wght@700;800;900&display=swap" rel="stylesheet">
<style>*{{box-sizing:border-box;margin:0;padding:0;}}body{{width:1600px;height:900px;background:#0B1120;color:#F8FAFC;font-family:'Poppins',sans-serif;padding:54px 64px;position:relative;overflow:hidden;}}
.grid{{position:absolute;inset:0;background-image:linear-gradient(rgba(56,189,248,.07) 1.5px,transparent 1.5px),linear-gradient(90deg,rgba(56,189,248,.07) 1.5px,transparent 1.5px);background-size:48px 48px;}}
.box{{background:rgba(15,23,42,.92);border:2px solid rgba(148,163,184,.25);border-radius:24px;padding:30px;}}
</style></head><body><div class="grid"></div>
<div style="position:relative;z-index:2;display:flex;justify-content:space-between;align-items:center;border-bottom:2px solid rgba(148,163,184,.2);padding-bottom:18px;">
  <div style="font-family:'JetBrains Mono';font-size:22px;font-weight:800;color:#FACC15;display:flex;align-items:center;gap:12px;">{COMMON_SVG_FLAGS['IN']} BHARAT LENS • SECTOR IMPACT</div>
  <div style="font-family:'JetBrains Mono';font-size:20px;color:#34D399;font-weight:800;">0% EU TARIFF WINNERS</div>
</div>
<h2 style="position:relative;z-index:2;font-size:52px;font-weight:900;margin:28px 0 24px;">Zero-Tariff Entry vs Protected Domestic Core</h2>
<div style="position:relative;z-index:2;display:grid;grid-template-columns:repeat(4,1fr);gap:22px;">
  <div class="box" style="border-top:8px solid #F59E0B;"><div style="font-size:32px;font-weight:900;color:#FACC15;">Textiles</div><div style="font-size:20px;color:#CBD5E1;margin-top:10px;">Immediate duty edge vs regional rivals in 27 EU nations.</div></div>
  <div class="box" style="border-top:8px solid #38BDF8;"><div style="font-size:32px;font-weight:900;color:#38BDF8;">Leather</div><div style="font-size:20px;color:#CBD5E1;margin-top:10px;">Duty elimination across European retail hubs.</div></div>
  <div class="box" style="border-top:8px solid #10B981;"><div style="font-size:32px;font-weight:900;color:#10B981;">Gems</div><div style="font-size:20px;color:#CBD5E1;margin-top:10px;">Surat &amp; Mumbai jewellery tariff barriers slashed.</div></div>
  <div class="box" style="border-top:8px solid #F43F5E;"><div style="font-size:32px;font-weight:900;color:#FB7185;">Engineering</div><div style="font-size:20px;color:#CBD5E1;margin-top:10px;">Scale boost for Make in India industrial chains.</div></div>
</div>
<div class="box" style="position:relative;z-index:2;margin-top:26px;border-color:#10B981;display:flex;justify-content:space-between;align-items:center;">
  <div style="font-size:28px;font-weight:800;">Nominal Economy Rank: <span style="color:#10B981;">#4 (Surpassed Japan)</span> • PPP Rank: <span style="color:#FACC15;">#3</span></div>
  <div style="font-family:'JetBrains Mono';font-size:22px;color:#38BDF8;">Source: PIB / IMF 2026</div>
</div>
</body></html>"""
render_img(X_CARD2_HTML, 1600, 900, os.path.join(OUT_DIR, "X_Trade_SectorsCard_16x9.png"))

# 3. Custom Instagram Grid-Safe Reel Cover (1080x1920 with ALL key text strictly centered in 1080x1350!)
IG_COVER_HTML = f"""<!DOCTYPE html><html><head><meta charset="UTF-8"/>
<link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@700;800&family=Noto+Sans+Devanagari:wght@800;900&family=Poppins:wght@800;900&display=swap" rel="stylesheet">
<style>*{{box-sizing:border-box;margin:0;padding:0;}}body{{width:1080px;height:1920px;background:#0B1120;color:#FFFFFF;font-family:'Poppins','Noto Sans Devanagari',sans-serif;display:flex;align-items:center;justify-content:center;position:relative;overflow:hidden;}}
.grid{{position:absolute;inset:0;background-image:linear-gradient(rgba(56,189,248,.08) 1.5px,transparent 1.5px),linear-gradient(90deg,rgba(56,189,248,.08) 1.5px,transparent 1.5px);background-size:44px 44px;}}
/* Exact 1080x1350 4:5 Profile Grid Safe Center Box */
.center-box{{width:940px;height:1220px;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;gap:28px;position:relative;z-index:2;padding:30px;}}
</style></head><body><div class="grid"></div>
<div class="center-box">
  <div style="display:flex;gap:16px;align-items:center;">{COMMON_SVG_FLAGS['IN']}{COMMON_SVG_FLAGS['EU']}{COMMON_SVG_FLAGS['CA']}{COMMON_SVG_FLAGS['US']}</div>
  <div style="background:#FACC15;color:#0F172A;font-family:'JetBrains Mono';font-size:32px;font-weight:900;padding:12px 30px;border-radius:999px;">DEC 2026 TRADE HAT-TRICK</div>
  <h1 style="font-size:108px;font-weight:900;line-height:0.98;color:#FFFFFF;">99% EXPORTS<br><span style="color:#10B981;">TAX FREE!</span></h1>
  <div style="font-size:46px;font-weight:900;color:#FACC15;">2 अरब लोगों का बाज़ार</div>
  <div style="background:rgba(15,23,42,.92);border:3px solid #38BDF8;border-radius:26px;padding:24px 40px;font-size:36px;font-weight:800;color:#E2E8F0;">
    EU FTA + Canada CEPA + US Pact
  </div>
</div>
</body></html>"""
render_img(IG_COVER_HTML, 1080, 1920, os.path.join(OUT_DIR, "IG_Reel_Cover_TradeDeals_1080x1920.png"))

# 4. IG & FB Infographic Post (4:5 1080x1350 Dark Cinematic Editorial)
IG_FB_POST_HTML = f"""<!DOCTYPE html><html><head><meta charset="UTF-8"/>
<link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@700;800&family=Noto+Sans+Devanagari:wght@700;800;900&family=Poppins:wght@700;800;900&display=swap" rel="stylesheet">
<style>*{{box-sizing:border-box;margin:0;padding:0;}}body{{width:1080px;height:1350px;background:#0B1120;color:#F8FAFC;font-family:'Poppins','Noto Sans Devanagari',sans-serif;padding:52px;position:relative;overflow:hidden;}}
.grid{{position:absolute;inset:0;background-image:linear-gradient(rgba(56,189,248,.07) 1.5px,transparent 1.5px),linear-gradient(90deg,rgba(56,189,248,.07) 1.5px,transparent 1.5px);background-size:42px 42px;}}
.card{{background:rgba(15,23,42,.92);border:2px solid rgba(148,163,184,.28);border-radius:22px;padding:24px 28px;margin-bottom:18px;}}
</style></head><body><div class="grid"></div>
<div style="position:relative;z-index:2;">
  <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:22px;">
    <div style="display:flex;align-items:center;gap:12px;font-family:'JetBrains Mono';font-size:22px;font-weight:800;color:#FACC15;">{COMMON_SVG_FLAGS['IN']} BHARAT LENS • INFOGRAPHIC</div>
    <div style="background:#10B981;color:#022C22;padding:6px 16px;border-radius:999px;font-family:'JetBrains Mono';font-size:19px;font-weight:800;">DEC 2026</div>
  </div>
  <h1 style="font-size:58px;font-weight:900;line-height:1.08;">भारत की <span style="color:#FACC15;">ऐतिहासिक ट्रेड हैट्रिक</span></h1>
  <p style="font-size:27px;color:#38BDF8;font-weight:700;margin:8px 0 26px;">12–16 Dec 2026 • सभी G7 देशों के साथ ट्रेड सेतु तैयार!</p>
  <div class="card" style="border-left:10px solid #F59E0B;">
    <div style="font-size:30px;font-weight:900;color:#FACC15;">1. India–EU FTA (16 Dec • Brussels)</div>
    <div style="font-size:24px;color:#E2E8F0;margin-top:6px;">99%+ भारतीय निर्यात को यूरोप में प्राथमिकता/शून्य टैक्स • 2 अरब लोगों व $24T GDP का बाज़ार।</div>
  </div>
  <div class="card" style="border-left:10px solid #38BDF8;">
    <div style="font-size:30px;font-weight:900;color:#38BDF8;">2. India–Canada CEPA (12 Dec • Ottawa)</div>
    <div style="font-size:24px;color:#E2E8F0;margin-top:6px;">कनाडा के साथ व्यापक आर्थिक साझेदारी पूरी — सप्लाई चेन और टेक्नोलॉजी बूस्ट।</div>
  </div>
  <div class="card" style="border-left:10px solid #10B981;">
    <div style="font-size:30px;font-weight:900;color:#34D399;">3. India–US Interim Trade Agreement</div>
    <div style="font-size:24px;color:#E2E8F0;margin-top:6px;">टारगेटेड टैरिफ़ कटौती से IT, मैन्युफैक्चरिंग और चौथी सबसे बड़ी अर्थव्यवस्था को नई रफ़्तार।</div>
  </div>
  <div style="background:rgba(15,23,42,.92);border:2px solid rgba(148,163,184,.28);border-radius:22px;padding:24px 28px;margin-bottom:20px;display:grid;grid-template-columns:1fr 1fr;gap:14px;">
    <div style="background:#0F172A;border:1.5px solid #F59E0B;border-radius:14px;padding:14px 18px;">
      <div style="font-size:20px;color:#94A3B8;font-weight:700;">INDIA ECONOMY RANK</div>
      <div style="font-size:34px;font-weight:900;color:#10B981;">#4 Nominal • #3 PPP</div>
    </div>
    <div style="background:#0F172A;border:1.5px solid #38BDF8;border-radius:14px;padding:14px 18px;">
      <div style="font-size:20px;color:#94A3B8;font-weight:700;">0% EU TARIFF WINNERS</div>
      <div style="font-size:25px;font-weight:900;color:#FACC15;">Textiles • Leather • Gems</div>
    </div>
  </div>
  <div style="background:#FACC15;color:#0F172A;border-radius:18px;padding:20px 26px;display:flex;justify-content:space-between;align-items:center;font-size:25px;font-weight:900;">
    <span>🛡️ Dairy &amp; Agriculture 100% सुरक्षित</span>
    <span>Save &amp; Share • @BharatLens_HQ</span>
  </div>
</div>
</body></html>"""
render_img(IG_FB_POST_HTML, 1080, 1350, os.path.join(OUT_DIR, "IG_FB_TradeHatTrick_4x5.png"))

# 5. X Thread Card #3 (16:9 1600x900) — G7 Connection + Debate Hook
X_CARD3_HTML = f"""<!DOCTYPE html><html><head><meta charset="UTF-8"/>
<link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@700;800&family=Poppins:wght@700;800;900&display=swap" rel="stylesheet">
<style>*{{box-sizing:border-box;margin:0;padding:0;}}body{{width:1600px;height:900px;background:#0B1120;color:#F8FAFC;font-family:'Poppins',sans-serif;padding:54px 64px;position:relative;overflow:hidden;}}
.grid{{position:absolute;inset:0;background-image:linear-gradient(rgba(56,189,248,.07) 1.5px,transparent 1.5px),linear-gradient(90deg,rgba(56,189,248,.07) 1.5px,transparent 1.5px);background-size:48px 48px;}}
</style></head><body><div class="grid"></div>
<div style="position:relative;z-index:2;display:flex;justify-content:space-between;align-items:center;border-bottom:2px solid rgba(148,163,184,.2);padding-bottom:18px;">
  <div style="font-family:'JetBrains Mono';font-size:22px;font-weight:800;color:#FACC15;display:flex;align-items:center;gap:12px;">{COMMON_SVG_FLAGS['IN']} BHARAT LENS • G7 TRADE MATRIX</div>
  <div style="font-family:'JetBrains Mono';font-size:20px;color:#38BDF8;font-weight:800;">STRATEGIC OUTLOOK 2027</div>
</div>
<div style="position:relative;z-index:2;margin-top:46px;display:grid;grid-template-columns:1fr 1fr;gap:34px;align-items:center;">
  <div style="background:rgba(15,23,42,.92);border:2.5px solid #10B981;border-radius:26px;padding:40px;text-align:center;">
    <div style="font-family:'JetBrains Mono';font-size:120px;font-weight:800;color:#10B981;line-height:1;">7/7</div>
    <div style="font-size:34px;font-weight:900;margin-top:10px;">G7 Trade Architecture Locked</div>
    <div style="font-size:22px;color:#CBD5E1;margin-top:12px;">EU FTA (Dec 16) + Canada CEPA (Dec 12) + US Interim Pact + UK/Japan Ties</div>
  </div>
  <div style="display:flex;flex-direction:column;gap:22px;">
    <div style="background:rgba(245,158,11,.14);border:2px solid #F59E0B;border-radius:22px;padding:28px;">
      <div style="font-family:'JetBrains Mono';font-size:18px;color:#FACC15;font-weight:800;">IMPLEMENTATION TIMELINE</div>
      <div style="font-size:30px;font-weight:900;margin-top:6px;">EU FTA Effective Mid-2027</div>
      <div style="font-size:21px;color:#E2E8F0;margin-top:6px;">90%+ tariff lines drop to zero immediately on entry into force.</div>
    </div>
    <div style="background:rgba(56,189,248,.12);border:2px solid #38BDF8;border-radius:22px;padding:28px;">
      <div style="font-family:'JetBrains Mono';font-size:18px;color:#38BDF8;font-weight:800;">THE 2027 QUESTION</div>
      <div style="font-size:30px;font-weight:900;margin-top:6px;">Next Global Manufacturing Hub?</div>
      <div style="font-size:21px;color:#E2E8F0;margin-top:6px;">India balances Western market access with domestic farm protection.</div>
    </div>
  </div>
</div>
</body></html>"""
render_img(X_CARD3_HTML, 1600, 900, os.path.join(OUT_DIR, "X_Trade_DebateCard_16x9.png"))
