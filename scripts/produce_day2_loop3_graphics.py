"""
Day 2 Loop 3 (Cycle 7) — INDIA POWER • PART 1: AMCA 5th-Gen Stealth Fighter
Produces 4:5 Dark Navy Infographic (IG_FB_AMCA_4x5.png) for Zero-Click Meta API!
"""
import base64
import os
from playwright.sync_api import sync_playwright

BASE = r"C:\Users\HP\.gemini\antigravity\scratch\Project-Golden-Star"
BROLL_DIR = os.path.join(BASE, "workspace", "02_hanger", "day2_loop3_broll")
OUT_DIR = os.path.join(BASE, "workspace", "05_finished_good", "day2_loop3_2026_12_24")
os.makedirs(OUT_DIR, exist_ok=True)


def b64_img(fname: str) -> str:
    with open(os.path.join(BROLL_DIR, fname), "rb") as f:
        return "data:image/jpeg;base64," + base64.b64encode(f.read()).decode("ascii")


FONTS = """
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@600;800;900&family=Noto+Sans+Devanagari:wght@600;800;900&display=swap" rel="stylesheet">
"""
FLAG_SVG = """<svg width="24" height="16" viewBox="0 0 24 16" style="border-radius:3px;vertical-align:middle;margin-right:8px;"><rect width="24" height="5.33" fill="#FF9933"/><rect y="5.33" width="24" height="5.33" fill="#FFFFFF"/><rect y="10.66" width="24" height="5.34" fill="#138808"/><circle cx="12" cy="8" r="2" fill="none" stroke="#000080" stroke-width="0.9"/></svg>"""


def infographic_4x5(bg_b64: str) -> str:
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8">{FONTS}<style>
    *{{box-sizing:border-box;margin:0;padding:0;}}
    body{{width:1080px;height:1350px;overflow:hidden;font-family:'Inter','Noto Sans Devanagari',sans-serif;background:#070D19;color:#F8FAFC;position:relative;}}
    .bg{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:0.35;}}
    .ov{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(7,13,25,0.88) 0%,rgba(7,13,25,0.78) 50%,rgba(7,13,25,0.95) 100%);}}
    .wrap{{position:relative;z-index:2;height:100%;padding:52px 56px;display:flex;flex-direction:column;justify-content:space-between;}}
    .row{{background:rgba(15,23,42,0.88);border-left:6px solid #FACC15;border-radius:16px;padding:22px 26px;display:flex;justify-content:space-between;align-items:center;}}
    </style></head><body>
    <img class="bg" src="{bg_b64}"/><div class="ov"></div>
    <div class="wrap">
      <div style="display:flex;justify-content:space-between;align-items:center;">
        <div style="font-size:24px;font-weight:800;display:flex;align-items:center;">{FLAG_SVG}@BharatLens_HQ</div>
        <div style="background:rgba(250,204,21,0.16);border:1.5px solid #FACC15;color:#FACC15;padding:8px 20px;border-radius:99px;font-size:17px;font-weight:900;">INDIA POWER • PART 1</div>
      </div>
      <div>
        <div style="font-size:52px;font-weight:900;line-height:1.15;color:#FACC15;">AMCA 5th-Gen Stealth Jet!</div>
        <div style="font-size:30px;font-weight:800;color:#FFFFFF;margin-top:10px;">दुश्मन के राडार को धोखा देने वाला भारत का अदृश्य फाइटर</div>
      </div>
      <div style="display:flex;flex-direction:column;gap:16px;">
        <div class="row" style="border-left-color:#FB923C;">
          <div><div style="font-size:25px;font-weight:900;">1. CCS Approved ₹15,000 Cr Program</div><div style="font-size:18px;color:#CBD5E1;margin-top:4px;">ADA + DRDO + HAL द्वारा 100% स्वदेशी 5th-Gen डिज़ाइन</div></div>
          <div style="font-size:32px;font-weight:900;color:#FB923C;">₹15K Cr</div>
        </div>
        <div class="row" style="border-left-color:#38BDF8;">
          <div><div style="font-size:25px;font-weight:900;">2. Internal Weapons Bay + RAM Coating</div><div style="font-size:18px;color:#CBD5E1;margin-top:4px;">मिसाइलें अंदर छिपीं + दुश्मन के राडार पर अदृश्य</div></div>
          <div style="font-size:32px;font-weight:900;color:#38BDF8;">STEALTH</div>
        </div>
        <div class="row" style="border-left-color:#22C55E;">
          <div><div style="font-size:25px;font-weight:900;">3. Mach 2.15 Supercruise + AI Co-Pilot</div><div style="font-size:18px;color:#CBD5E1;margin-top:4px;">2,600 km/h स्पीड + Uttam AESA राडार + AI इलेक्ट्रॉनिक पायलट</div></div>
          <div style="font-size:32px;font-weight:900;color:#4ADE80;">MACH 2.15</div>
        </div>
        <div class="row" style="border-left-color:#FACC15;">
          <div><div style="font-size:25px;font-weight:900;">4. Exclusive 4-Nation Stealth Club</div><div style="font-size:18px;color:#CBD5E1;margin-top:4px;">USA (F-35), Russia (Su-57), China (J-20) के बाद चौथा देश भारत</div></div>
          <div style="font-size:32px;font-weight:900;color:#FACC15;">#4 🇮🇳</div>
        </div>
      </div>
      <div style="text-align:center;background:rgba(34,197,94,0.16);border:1.5px solid #22C55E;border-radius:14px;padding:16px;font-size:22px;font-weight:800;color:#86EFAC;">
        भारत को देसी AMCA बनाना चाहिए या विदेशी F-35 खरीदना चाहिए? कमेंट करें! 👇
      </div>
      <div style="display:flex;justify-content:space-between;font-size:16px;color:#94A3B8;font-weight:600;">
        <span>Source: DRDO / ADA / Ministry of Defence</span><span>SAVE & SHARE</span>
      </div>
    </div></body></html>"""


def main():
    b_hero = b64_img("shot1_hero.jpg")
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1080, "height": 1350}, device_scale_factor=1)
        page.set_content(infographic_4x5(b_hero), wait_until="networkidle")
        page.wait_for_timeout(400)
        out_path = os.path.join(OUT_DIR, "IG_FB_AMCA_4x5.png")
        page.screenshot(path=out_path, type="png")
        browser.close()
        print(f"[GRAPHIC READY] IG_FB_AMCA_4x5.png -> {out_path}")


if __name__ == "__main__":
    main()
