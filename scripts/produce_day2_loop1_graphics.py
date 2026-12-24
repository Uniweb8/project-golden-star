"""
Day 2 Loop 1 (Cycle 5) — ISRO Gaganyaan Part 3 (1,600°C Re-Entry & 10-Parachute Survival)
Produces all 5 Dark Navy static graphics:
- X_Reentry_Card1_16x9.png
- X_Reentry_Card2_16x9.png
- X_Reentry_Card3_16x9.png
- IG_Cover_Reentry_1080x1920.png (Grid-Safe Custom Cover using real glowing re-entry B-Roll!)
- IG_FB_Reentry_4x5.png (1080x1350 Infographic)
"""
import base64
import os
from playwright.sync_api import sync_playwright

BASE = r"C:\Users\HP\.gemini\antigravity\scratch\Project-Golden-Star"
BROLL_DIR = os.path.join(BASE, "workspace", "02_hanger", "day2_loop1_broll")
OUT_DIR = os.path.join(BASE, "workspace", "05_finished_good", "day2_loop1_2026_12_24")
os.makedirs(OUT_DIR, exist_ok=True)


def b64_img(fname: str) -> str:
    with open(os.path.join(BROLL_DIR, fname), "rb") as f:
        return "data:image/jpeg;base64," + base64.b64encode(f.read()).decode("ascii")


FONTS = """
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@600;800;900&family=Noto+Sans+Devanagari:wght@600;800;900&display=swap" rel="stylesheet">
"""

FLAG_SVG = """<svg width="24" height="16" viewBox="0 0 24 16" style="border-radius:3px;vertical-align:middle;margin-right:8px;"><rect width="24" height="5.33" fill="#FF9933"/><rect y="5.33" width="24" height="5.33" fill="#FFFFFF"/><rect y="10.66" width="24" height="5.34" fill="#138808"/><circle cx="12" cy="8" r="2" fill="none" stroke="#000080" stroke-width="0.9"/></svg>"""


def card_16x9(bg_b64: str, kicker: str, headline: str, sub: str, stats: list, source: str) -> str:
    stats_html = "".join(
        f"""<div style="flex:1;background:rgba(15,23,42,0.86);border:1.5px solid rgba(250,204,21,0.35);border-radius:16px;padding:18px 20px;">
            <div style="font-size:38px;font-weight:900;color:{col};line-height:1.1;">{val}</div>
            <div style="font-size:17px;font-weight:700;color:#CBD5E1;margin-top:6px;">{lbl}</div>
        </div>"""
        for val, lbl, col in stats
    )
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8">{FONTS}<style>
    *{{box-sizing:border-box;margin:0;padding:0;}}
    body{{width:1200px;height:675px;overflow:hidden;font-family:'Inter','Noto Sans Devanagari',sans-serif;background:#070D19;color:#F8FAFC;position:relative;}}
    .bg{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:0.42;filter:saturate(1.15);}}
    .ov{{position:absolute;inset:0;background:linear-gradient(125deg,rgba(7,13,25,0.92) 0%,rgba(7,13,25,0.72) 55%,rgba(7,13,25,0.88) 100%);}}
    .wrap{{position:relative;z-index:2;height:100%;padding:42px 52px;display:flex;flex-direction:column;justify-content:space-between;}}
    </style></head><body>
    <img class="bg" src="{bg_b64}"/><div class="ov"></div>
    <div class="wrap">
      <div style="display:flex;justify-content:space-between;align-items:center;">
        <div style="display:flex;align-items:center;font-size:20px;font-weight:800;letter-spacing:0.5px;">{FLAG_SVG}@BharatLens_HQ</div>
        <div style="background:rgba(250,204,21,0.16);border:1.5px solid #FACC15;color:#FACC15;padding:7px 18px;border-radius:99px;font-size:15px;font-weight:900;letter-spacing:1.2px;">{kicker}</div>
      </div>
      <div>
        <div style="font-size:50px;font-weight:900;line-height:1.16;letter-spacing:-0.5px;margin-bottom:14px;">{headline}</div>
        <div style="font-size:22px;font-weight:600;color:#CBD5E1;max-width:960px;line-height:1.4;">{sub}</div>
      </div>
      <div style="display:flex;gap:18px;">{stats_html}</div>
      <div style="display:flex;justify-content:space-between;font-size:15px;color:#94A3B8;font-weight:600;">
        <span>{source}</span><span>GAGANYAAN SERIES • PART 3</span>
      </div>
    </div></body></html>"""


def ig_cover_9x16(bg_b64: str) -> str:
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8">{FONTS}<style>
    *{{box-sizing:border-box;margin:0;padding:0;}}
    body{{width:1080px;height:1920px;overflow:hidden;font-family:'Inter','Noto Sans Devanagari',sans-serif;background:#070D19;color:#fff;position:relative;}}
    .bg{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:0.78;}}
    .ov{{position:absolute;inset:0;background:radial-gradient(circle at 50% 45%, rgba(7,13,25,0.28) 0%, rgba(7,13,25,0.88) 85%);}}
    .safe{{position:absolute;left:70px;right:70px;top:410px;bottom:410px;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;z-index:2;}}
    </style></head><body>
    <img class="bg" src="{bg_b64}"/><div class="ov"></div>
    <div class="safe">
      <div style="background:rgba(249,115,22,0.22);border:2px solid #FB923C;color:#FDBA74;padding:10px 26px;border-radius:99px;font-size:24px;font-weight:900;letter-spacing:2px;margin-bottom:28px;">GAGANYAAN • PART 3</div>
      <div style="font-size:112px;font-weight:900;color:#FACC15;line-height:1.0;text-shadow:0 8px 34px rgba(0,0,0,0.95);letter-spacing:-2px;">1,600°C आग!</div>
      <div style="font-size:52px;font-weight:900;color:#FFFFFF;margin-top:22px;line-height:1.22;text-shadow:0 6px 24px rgba(0,0,0,0.95);">अंतरिक्ष से कैसे बचेंगे<br/>भारतीय एस्ट्रोनॉट्स?</div>
      <div style="margin-top:36px;background:rgba(15,23,42,0.86);border:2px solid #22C55E;border-radius:18px;padding:16px 34px;font-size:30px;font-weight:800;color:#4ADE80;">Heat Shield + 10 Parachutes + Navy</div>
      <div style="margin-top:34px;font-size:24px;font-weight:800;color:#E2E8F0;display:flex;align-items:center;">{FLAG_SVG}@BharatLens_HQ</div>
    </div></body></html>"""


def infographic_4x5(bg_b64: str) -> str:
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8">{FONTS}<style>
    *{{box-sizing:border-box;margin:0;padding:0;}}
    body{{width:1080px;height:1350px;overflow:hidden;font-family:'Inter','Noto Sans Devanagari',sans-serif;background:#070D19;color:#F8FAFC;position:relative;}}
    .bg{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:0.32;}}
    .ov{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(7,13,25,0.88) 0%,rgba(7,13,25,0.78) 50%,rgba(7,13,25,0.95) 100%);}}
    .wrap{{position:relative;z-index:2;height:100%;padding:52px 56px;display:flex;flex-direction:column;justify-content:space-between;}}
    .row{{background:rgba(15,23,42,0.88);border-left:6px solid #FACC15;border-radius:16px;padding:22px 26px;display:flex;justify-content:space-between;align-items:center;}}
    </style></head><body>
    <img class="bg" src="{bg_b64}"/><div class="ov"></div>
    <div class="wrap">
      <div style="display:flex;justify-content:space-between;align-items:center;">
        <div style="font-size:24px;font-weight:800;display:flex;align-items:center;">{FLAG_SVG}@BharatLens_HQ</div>
        <div style="background:rgba(250,204,21,0.16);border:1.5px solid #FACC15;color:#FACC15;padding:8px 20px;border-radius:99px;font-size:17px;font-weight:900;">GAGANYAAN • PART 3</div>
      </div>
      <div>
        <div style="font-size:56px;font-weight:900;line-height:1.15;color:#FACC15;">1,600°C की आग से वापसी!</div>
        <div style="font-size:32px;font-weight:800;color:#FFFFFF;margin-top:10px;">ISRO का 4-स्टेप एस्ट्रोनॉट सर्वाइवल सिस्टम</div>
      </div>
      <div style="display:flex;flex-direction:column;gap:18px;">
        <div class="row" style="border-left-color:#FB923C;">
          <div><div style="font-size:26px;font-weight:900;">1. Carbon-Phenolic Heat Shield</div><div style="font-size:19px;color:#CBD5E1;margin-top:4px;">बाहर 1,600°C आग, अंदर केबिन सिर्फ़ 25°C</div></div>
          <div style="font-size:34px;font-weight:900;color:#FB923C;">25°C</div>
        </div>
        <div class="row" style="border-left-color:#38BDF8;">
          <div><div style="font-size:26px;font-weight:900;">2. 10-Parachute Braking System</div><div style="font-size:19px;color:#CBD5E1;margin-top:4px;">28,000 km/h से सीधे 28 km/h सुरक्षित लैंडिंग</div></div>
          <div style="font-size:34px;font-weight:900;color:#38BDF8;">10 पैराशूट</div>
        </div>
        <div class="row" style="border-left-color:#22C55E;">
          <div><div style="font-size:26px;font-weight:900;">3. Bay of Bengal Splashdown</div><div style="font-size:19px;color:#CBD5E1;margin-top:4px;">Indian Navy जहाज़ व हेलीकॉप्टर से तुरंत रेस्क्यू</div></div>
          <div style="font-size:34px;font-weight:900;color:#4ADE80;">NAVY</div>
        </div>
        <div class="row" style="border-left-color:#FACC15;">
          <div><div style="font-size:26px;font-weight:900;">4. 100% Swadeshi Cost Edge</div><div style="font-size:19px;color:#CBD5E1;margin-top:4px;">SpaceX से कई गुना कम लागत में ह्यूमन-रेटेड सेफ़्टी</div></div>
          <div style="font-size:34px;font-weight:900;color:#FACC15;">ISRO 🇮🇳</div>
        </div>
      </div>
      <div style="text-align:center;background:rgba(34,197,94,0.16);border:1.5px solid #22C55E;border-radius:14px;padding:16px;font-size:22px;font-weight:800;color:#86EFAC;">
        ISRO का सस्ता सिस्टम बेहतर है या SpaceX का महंगा कैप्सूल? कमेंट करें! 👇
      </div>
      <div style="display:flex;justify-content:space-between;font-size:16px;color:#94A3B8;font-weight:600;">
        <span>Source: ISRO / VSSC / ADRDE Agra</span><span>SAVE & SHARE</span>
      </div>
    </div></body></html>"""


def main():
    b_reentry = b64_img("shot1_reentry.jpg")
    b_para = b64_img("shot3_parachutes.jpg")
    b_navy = b64_img("shot4_navy.jpg")

    items = [
        ("X_Reentry_Card1_16x9.png", 1200, 675, card_16x9(
            b_reentry, "ISRO RE-ENTRY PHYSICS",
            "1,600°C की आग में कैसे बचेंगे<br/><span style='color:#FACC15;'>भारतीय एस्ट्रोनॉट्स?</span>",
            "28,000 km/h पर वायुमंडल में प्रवेश करते समय बाहर लोहा भी पिघल सकता है — पर VSSC की कार्बन-फिनॉलिक हीट शील्ड केबिन को सुरक्षित रखती है।",
            [("1,600°C", "बाहरी प्लाज़्मा तापमान", "#FB923C"), ("25°C", "अंदर केबिन का तापमान", "#4ADE80"), ("28,000", "km/h Re-Entry स्पीड", "#38BDF8")],
            "Source: ISRO / VSSC Heat Shield Data"
        )),
        ("X_Reentry_Card2_16x9.png", 1200, 675, card_16x9(
            b_para, "ADRDE + ISRO RECOVERY",
            "1 नहीं, पूरे <span style='color:#38BDF8;'>10 पैराशूट</span> का<br/>सटीक ब्रेकिंग सीक्वेंस!",
            "रॉकेट की रफ़्तार से गिरते क्रू मॉड्यूल को ड्रोग और 3 विशाल मेन पैराशूट मिलकर सुरक्षित स्प्लैशडाउन स्पीड तक लाते हैं।",
            [("10", "कुल रिकवरी पैराशूट्स", "#FACC15"), ("3 Main", "25m व्यास के मुख्य पैराशूट", "#38BDF8"), ("~28 km/h", "सुरक्षित टचडाउन स्पीड", "#4ADE80")],
            "Source: ISRO / ADRDE Agra Parachute Trials"
        )),
        ("X_Reentry_Card3_16x9.png", 1200, 675, card_16x9(
            b_navy, "INDIAN NAVY + COST EDGE",
            "बंगाल की खाड़ी में स्प्लैशडाउन —<br/><span style='color:#4ADE80;'>मिनटों में Indian Navy रेस्क्यू!</span>",
            "समुद्र में उतरते ही नौसेना के जहाज़ और हेलीकॉप्टर क्रू मॉड्यूल को सुरक्षित निकाल लेंगे — 100% स्वदेशी और किफ़ायती मिशन।",
            [("Bay of Bengal", "प्रमुख स्प्लैशडाउन ज़ोन", "#38BDF8"), ("100%", "स्वदेशी सेफ़्टी सिस्टम", "#4ADE80"), ("~₹9,023 Cr", "कुल गगनयान बजट", "#FACC15")],
            "Source: ISRO / PIB / Indian Navy Recovery Trials"
        )),
        ("IG_Cover_Reentry_1080x1920.png", 1080, 1920, ig_cover_9x16(b_reentry)),
        ("IG_FB_Reentry_4x5.png", 1080, 1350, infographic_4x5(b_reentry)),
    ]

    with sync_playwright() as p:
        browser = p.chromium.launch()
        for fname, w, h, html in items:
            page = browser.new_page(viewport={"width": w, "height": h}, device_scale_factor=1)
            page.set_content(html, wait_until="networkidle")
            page.wait_for_timeout(450)
            out_path = os.path.join(OUT_DIR, fname)
            page.screenshot(path=out_path, type="png")
            page.close()
            print(f"[GRAPHIC READY] {fname} ({w}x{h})")
        browser.close()


if __name__ == "__main__":
    main()
