"""
Day 2 Loop 2 (Cycle 6) — ISRO Gaganyaan • Part 4 (4 Indian Astronauts & 8G Training)
Produces all 5 Dark Navy static graphics:
- X_Astronauts_Card1_16x9.png
- X_Astronauts_Card2_16x9.png
- X_Astronauts_Card3_16x9.png
- IG_Cover_Astronauts_1080x1920.png
- IG_FB_Astronauts_4x5.png
"""
import base64
import os
from playwright.sync_api import sync_playwright

BASE = r"C:\Users\HP\.gemini\antigravity\scratch\Project-Golden-Star"
BROLL_DIR = os.path.join(BASE, "workspace", "02_hanger", "day2_loop2_broll")
OUT_DIR = os.path.join(BASE, "workspace", "05_finished_good", "day2_loop2_2026_12_24")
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
            <div style="font-size:36px;font-weight:900;color:{col};line-height:1.1;">{val}</div>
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
        <div style="display:flex;align-items:center;font-size:20px;font-weight:800;">{FLAG_SVG}@BharatLens_HQ</div>
        <div style="background:rgba(250,204,21,0.16);border:1.5px solid #FACC15;color:#FACC15;padding:7px 18px;border-radius:99px;font-size:15px;font-weight:900;letter-spacing:1.2px;">{kicker}</div>
      </div>
      <div>
        <div style="font-size:48px;font-weight:900;line-height:1.16;margin-bottom:14px;">{headline}</div>
        <div style="font-size:22px;font-weight:600;color:#CBD5E1;max-width:980px;line-height:1.4;">{sub}</div>
      </div>
      <div style="display:flex;gap:18px;">{stats_html}</div>
      <div style="display:flex;justify-content:space-between;font-size:15px;color:#94A3B8;font-weight:600;">
        <span>{source}</span><span>GAGANYAAN SERIES • PART 4 FINALE</span>
      </div>
    </div></body></html>"""


def ig_cover_9x16(bg_b64: str) -> str:
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8">{FONTS}<style>
    *{{box-sizing:border-box;margin:0;padding:0;}}
    body{{width:1080px;height:1920px;overflow:hidden;font-family:'Inter','Noto Sans Devanagari',sans-serif;background:#070D19;color:#fff;position:relative;}}
    .bg{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:0.76;}}
    .ov{{position:absolute;inset:0;background:radial-gradient(circle at 50% 45%, rgba(7,13,25,0.28) 0%, rgba(7,13,25,0.88) 85%);}}
    .safe{{position:absolute;left:70px;right:70px;top:410px;bottom:410px;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;z-index:2;}}
    </style></head><body>
    <img class="bg" src="{bg_b64}"/><div class="ov"></div>
    <div class="safe">
      <div style="background:rgba(250,204,21,0.20);border:2px solid #FACC15;color:#FACC15;padding:10px 26px;border-radius:99px;font-size:24px;font-weight:900;letter-spacing:2px;margin-bottom:26px;">GAGANYAAN • PART 4</div>
      <div style="font-size:108px;font-weight:900;color:#FACC15;line-height:1.0;text-shadow:0 8px 34px rgba(0,0,0,0.95);">8G • 560 KG!</div>
      <div style="font-size:50px;font-weight:900;color:#FFFFFF;margin-top:22px;line-height:1.22;text-shadow:0 6px 24px rgba(0,0,0,0.95);">भारत के 4 असली हीरो:<br/>ख़तरनाक स्पेस ट्रेनिंग!</div>
      <div style="margin-top:34px;background:rgba(15,23,42,0.88);border:2px solid #22C55E;border-radius:18px;padding:16px 32px;font-size:28px;font-weight:800;color:#4ADE80;">IAF Test Pilots → 4th Space Nation</div>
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
        <div style="background:rgba(250,204,21,0.16);border:1.5px solid #FACC15;color:#FACC15;padding:8px 20px;border-radius:99px;font-size:17px;font-weight:900;">GAGANYAAN • PART 4</div>
      </div>
      <div>
        <div style="font-size:52px;font-weight:900;line-height:1.15;color:#FACC15;">भारत के 4 गगनयात्री हीरो!</div>
        <div style="font-size:30px;font-weight:800;color:#FFFFFF;margin-top:10px;">60+ फाइटर पायलट्स में से चुने गए 4 IAF टेस्ट पायलट</div>
      </div>
      <div style="display:flex;flex-direction:column;gap:16px;">
        <div class="row" style="border-left-color:#FB923C;">
          <div><div style="font-size:25px;font-weight:900;">1. 8G Centrifuge Training (Russia)</div><div style="font-size:18px;color:#CBD5E1;margin-top:4px;">शरीर पर 8 गुना वज़न (~560 kg) झेलने की ट्रेनिंग</div></div>
          <div style="font-size:32px;font-weight:900;color:#FB923C;">8G</div>
        </div>
        <div class="row" style="border-left-color:#38BDF8;">
          <div><div style="font-size:25px;font-weight:900;">2. Zero-Gravity Parabolic Flights</div><div style="font-size:18px;color:#CBD5E1;margin-top:4px;">हवा में तैरकर स्पेसक्राफ्ट कंट्रोल करने का अभ्यास</div></div>
          <div style="font-size:32px;font-weight:900;color:#38BDF8;">0-G</div>
        </div>
        <div class="row" style="border-left-color:#22C55E;">
          <div><div style="font-size:25px;font-weight:900;">3. Extreme Survival (-20°C से +50°C)</div><div style="font-size:18px;color:#CBD5E1;margin-top:4px;">बर्फीले जंगल, रेगिस्तान और समंदर में सर्वाइवल ड्रिल</div></div>
          <div style="font-size:32px;font-weight:900;color:#4ADE80;">-20°C</div>
        </div>
        <div class="row" style="border-left-color:#FACC15;">
          <div><div style="font-size:25px;font-weight:900;">4. 400 km Orbit • 4th Space Nation</div><div style="font-size:18px;color:#CBD5E1;margin-top:4px;">USA, Russia, China के बाद भारत बनेगा चौथा देश</div></div>
          <div style="font-size:32px;font-weight:900;color:#FACC15;">#4 🇮🇳</div>
        </div>
      </div>
      <div style="text-align:center;background:rgba(34,197,94,0.16);border:1.5px solid #22C55E;border-radius:14px;padding:16px;font-size:22px;font-weight:800;color:#86EFAC;">
        भारत को पहले चाँद पर इंसान भेजना चाहिए या स्पेस स्टेशन बनाना चाहिए? 👇
      </div>
      <div style="display:flex;justify-content:space-between;font-size:16px;color:#94A3B8;font-weight:600;">
        <span>Source: ISRO / PIB / Indian Air Force</span><span>SAVE & SHARE</span>
      </div>
    </div></body></html>"""


def main():
    b_heroes = b64_img("shot1_heroes.jpg")
    b_cent = b64_img("shot2_centrifuge.jpg")
    b_orbit = b64_img("shot6_orbit.jpg")

    items = [
        ("X_Astronauts_Card1_16x9.png", 1200, 675, card_16x9(
            b_heroes, "IAF TEST PILOTS • GAGANYAAN",
            "60+ पायलट्स में से चुने गए<br/><span style='color:#FACC15;'>भारत के 4 गगनयात्री हीरो!</span>",
            "Gp Capt Prashanth Nair, Ajit Krishnan, Angad Pratap और Shubhanshu Shukla — भारत के पहले मानव अंतरिक्ष मिशन के योद्धा।",
            [("4 Heroes", "IAF एलीट टेस्ट पायलट्स", "#FACC15"), ("60+", "कैंडिडेट्स से चयन", "#38BDF8"), ("Nov 2028", "टारगेट ह्यूमन फ़्लाइट", "#4ADE80")],
            "Source: ISRO / PIB / Indian Air Force"
        )),
        ("X_Astronauts_Card2_16x9.png", 1200, 675, card_16x9(
            b_cent, "EXTREME HUMAN TRAINING",
            "<span style='color:#FB923C;'>8G Force (~560 kg)</span> से<br/>-20°C बर्फीले जंगल तक सर्वाइवल!",
            "रूस के Star City और ISRO बेंगलुरु में 8G सेंट्रीफ्यूज, ज़ीरो-ग्रेविटी फ़्लाइट्स और बर्फीले-रेगिस्तानी सर्वाइवल की कठोर ट्रेनिंग।",
            [("8G Force", "शरीर पर 8 गुना दबाव", "#FB923C"), ("-20°C", "बर्फीले जंगल सर्वाइवल", "#38BDF8"), ("+50°C", "रेगिस्तान व समंदर ड्रिल", "#FACC15")],
            "Source: ISRO / Gagarin Cosmonaut Training Center"
        )),
        ("X_Astronauts_Card3_16x9.png", 1200, 675, card_16x9(
            b_orbit, "HISTORIC GLOBAL CLUB",
            "भारत बनेगा दुनिया का सिर्फ़<br/><span style='color:#4ADE80;'>चौथा ह्यूमन स्पेसफ़्लाइट देश!</span>",
            "USA, Russia और China के बाद अपने स्वदेशी रॉकेट से 400 km ऑर्बिट में 3 दिन इंसान भेजने वाला चौथा राष्ट्र बनेगा भारत।",
            [("400 km", "Low Earth Orbit ऊँचाई", "#38BDF8"), ("3 Days", "ऑर्बिट मिशन अवधि", "#FACC15"), ("4th Nation", "दुनिया का चौथा देश 🇮🇳", "#4ADE80")],
            "Source: ISRO Gaganyaan Mission Profile"
        )),
        ("IG_Cover_Astronauts_1080x1920.png", 1080, 1920, ig_cover_9x16(b_heroes)),
        ("IG_FB_Astronauts_4x5.png", 1080, 1350, infographic_4x5(b_heroes)),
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
