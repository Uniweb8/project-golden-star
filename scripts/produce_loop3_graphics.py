import os
from playwright.sync_api import sync_playwright

OUT_DIR = r"C:\Users\HP\.gemini\antigravity\scratch\Project-Golden-Star\workspace\05_finished_good\loop3_2026_12_23"
os.makedirs(OUT_DIR, exist_ok=True)

FLAG_IN = '<svg width="42" height="28" viewBox="0 0 27 18" style="border-radius:4px;border:1.5px solid #fff;"><rect width="27" height="6" fill="#FF9933"/><rect y="6" width="27" height="6" fill="#FFF"/><rect y="12" width="27" height="6" fill="#138808"/><circle cx="13.5" cy="9" r="2.1" fill="none" stroke="#000080" stroke-width="0.9"/></svg>'
FLAG_RU = '<svg width="36" height="24" viewBox="0 0 27 18" style="border-radius:3px;"><rect width="27" height="6" fill="#FFF"/><rect y="6" width="27" height="6" fill="#0039A6"/><rect y="12" width="27" height="6" fill="#D52B1E"/></svg>'
FLAG_US = '<svg width="36" height="24" viewBox="0 0 27 18" style="border-radius:3px;"><rect width="27" height="18" fill="#B22234"/><path d="M0 3H27M0 7H27M0 11H27M0 15H27" stroke="#FFF" stroke-width="1.8"/><rect width="12" height="10" fill="#3C3B6E"/></svg>'
FLAG_CN = '<svg width="36" height="24" viewBox="0 0 27 18" style="border-radius:3px;"><rect width="27" height="18" fill="#DE2910"/><circle cx="6" cy="5.5" r="2.2" fill="#FFDE00"/></svg>'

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
    print("Saved Loop 3 graphic:", out_path)

# 1. X Card #1 (16:9 1600x900) — 8,000+ Tests & Elite 4-Nation Club
X1 = f"""<!DOCTYPE html><html><head><meta charset="UTF-8"/>
<link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@700;800&family=Poppins:wght@700;800;900&display=swap" rel="stylesheet">
<style>*{{box-sizing:border-box;margin:0;padding:0;}}body{{width:1600px;height:900px;background:#0B1120;color:#F8FAFC;font-family:'Poppins',sans-serif;padding:54px 64px;position:relative;overflow:hidden;}}
.grid{{position:absolute;inset:0;background-image:linear-gradient(rgba(56,189,248,.07) 1.5px,transparent 1.5px),linear-gradient(90deg,rgba(56,189,248,.07) 1.5px,transparent 1.5px);background-size:48px 48px;}}
.orb{{position:absolute;right:-140px;bottom:-220px;width:720px;height:720px;border-radius:50%;border:2px dashed rgba(56,189,248,.22);background:radial-gradient(circle,rgba(56,189,248,.12),transparent 65%);}}
.box{{background:rgba(15,23,42,.92);border:2.5px solid #38BDF8;border-radius:24px;padding:28px 34px;}}
</style></head><body><div class="grid"></div><div class="orb"></div>
<div style="position:relative;z-index:2;display:flex;justify-content:space-between;align-items:center;border-bottom:2px solid rgba(148,163,184,.2);padding-bottom:16px;">
  <div style="font-family:'JetBrains Mono';font-size:22px;font-weight:800;color:#FACC15;display:flex;align-items:center;gap:12px;">{FLAG_IN} BHARAT LENS • SPACE INTELLIGENCE</div>
  <div style="font-family:'JetBrains Mono';font-size:20px;color:#38BDF8;font-weight:800;">ISRO GAGANYAAN • DEC 2026 UPDATE</div>
</div>
<div style="position:relative;z-index:2;margin-top:34px;display:grid;grid-template-columns:1.1fr .9fr;gap:38px;align-items:center;">
  <div>
    <div style="font-family:'JetBrains Mono';font-size:20px;color:#34D399;font-weight:800;margin-bottom:10px;">8,000+ QUALIFICATION TESTS COMPLETED</div>
    <h1 style="font-size:74px;font-weight:900;line-height:1.02;">ONLY <span style="color:#FACC15;">3 NATIONS</span><br>DID IT. INDIA IS <span style="color:#10B981;">#4.</span></h1>
    <p style="font-size:25px;color:#CBD5E1;margin-top:18px;line-height:1.4;">ISRO passed two critical sea-recovery &amp; parachute safety validations in Dec 2026 ahead of the Q1 2027 G1 launch.</p>
    <div style="font-family:'JetBrains Mono';font-size:15px;color:#64748B;margin-top:24px;">Data: ISRO / Lok Sabha Space Dept Reply (Dec 2026)</div>
  </div>
  <div style="display:flex;flex-direction:column;gap:18px;">
    <div class="box" style="border-color:#F59E0B;display:flex;justify-content:space-between;align-items:center;">
      <div><div style="font-size:19px;color:#94A3B8;font-weight:700;">UNCREWED G1 MISSION</div><div style="font-size:28px;font-weight:900;margin-top:2px;">HLVM3 + Humanoid</div></div>
      <div style="font-family:'JetBrains Mono';font-size:52px;font-weight:800;color:#FACC15;">Q1 2027</div>
    </div>
    <div class="box" style="border-color:#10B981;display:flex;justify-content:space-between;align-items:center;">
      <div><div style="font-size:19px;color:#94A3B8;font-weight:700;">MAIDEN CREWED H1</div><div style="font-size:28px;font-weight:900;margin-top:2px;">Indian Astronauts</div></div>
      <div style="font-family:'JetBrains Mono';font-size:50px;font-weight:800;color:#10B981;">NOV 2028</div>
    </div>
    <div class="box" style="border-color:#38BDF8;display:flex;justify-content:space-between;align-items:center;">
      <div><div style="font-size:19px;color:#94A3B8;font-weight:700;">HUMAN SPACEFLIGHT CLUB</div><div style="font-size:24px;font-weight:800;margin-top:6px;display:flex;align-items:center;gap:10px;">{FLAG_RU} {FLAG_US} {FLAG_CN} <span style="color:#FACC15;">→</span> {FLAG_IN}</div></div>
      <div style="font-family:'JetBrains Mono';font-size:48px;font-weight:800;color:#38BDF8;">#4</div>
    </div>
  </div>
</div>
</body></html>"""
render_img(X1, 1600, 900, os.path.join(OUT_DIR, "X_Gaganyaan_Card1_16x9.png"))

# 2. X Card #2 (16:9 1600x900) — Dec 2026 Critical Safety Milestones
X2 = f"""<!DOCTYPE html><html><head><meta charset="UTF-8"/>
<link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@700;800&family=Poppins:wght@700;800;900&display=swap" rel="stylesheet">
<style>*{{box-sizing:border-box;margin:0;padding:0;}}body{{width:1600px;height:900px;background:#0B1120;color:#F8FAFC;font-family:'Poppins',sans-serif;padding:54px 64px;position:relative;overflow:hidden;}}
.grid{{position:absolute;inset:0;background-image:linear-gradient(rgba(56,189,248,.07) 1.5px,transparent 1.5px),linear-gradient(90deg,rgba(56,189,248,.07) 1.5px,transparent 1.5px);background-size:48px 48px;}}
.c{{background:rgba(15,23,42,.92);border:2px solid rgba(148,163,184,.28);border-radius:24px;padding:30px;}}
</style></head><body><div class="grid"></div>
<div style="position:relative;z-index:2;display:flex;justify-content:space-between;align-items:center;border-bottom:2px solid rgba(148,163,184,.2);padding-bottom:16px;">
  <div style="font-family:'JetBrains Mono';font-size:22px;font-weight:800;color:#FACC15;display:flex;align-items:center;gap:12px;">{FLAG_IN} BHARAT LENS • SAFETY ENGINEERING</div>
  <div style="font-family:'JetBrains Mono';font-size:20px;color:#34D399;font-weight:800;">DEC 2026 VALIDATIONS PASSED</div>
</div>
<h2 style="position:relative;z-index:2;font-size:50px;font-weight:900;margin:26px 0 24px;">3 Critical Systems Cleared Before Human Launch</h2>
<div style="position:relative;z-index:2;display:grid;grid-template-columns:repeat(3,1fr);gap:24px;">
  <div class="c" style="border-top:8px solid #F59E0B;">
    <div style="font-family:'JetBrains Mono';font-size:18px;color:#FACC15;font-weight:800;">15 DEC 2026 • SHEOPUR, MP</div>
    <div style="font-size:32px;font-weight:900;margin-top:8px;">2-Stage Parachute</div>
    <div style="font-size:21px;color:#CBD5E1;margin-top:10px;">Validated with DRDO, IAF &amp; Army to cut structural loads &amp; slow sea splashdown safely.</div>
  </div>
  <div class="c" style="border-top:8px solid #38BDF8;">
    <div style="font-family:'JetBrains Mono';font-size:18px;color:#38BDF8;font-weight:800;">18 DEC 2026 • LPSC KERALA</div>
    <div style="font-size:32px;font-weight:900;margin-top:8px;">CMUS Uprighting</div>
    <div style="font-size:21px;color:#CBD5E1;margin-top:10px;">High-pressure floats keep the 6-tonne crew capsule upright in rough ocean waters.</div>
  </div>
  <div class="c" style="border-top:8px solid #10B981;">
    <div style="font-family:'JetBrains Mono';font-size:18px;color:#34D399;font-weight:800;">INTEGRATION COMPLETE</div>
    <div style="font-size:32px;font-weight:900;margin-top:8px;">HLVM3 + Escape</div>
    <div style="font-size:21px;color:#CBD5E1;margin-top:10px;">Human-Rated HS200 boosters, L110 core, C32 cryogenic stage &amp; Crew Escape System ready.</div>
  </div>
</div>
<div style="position:relative;z-index:2;margin-top:26px;background:rgba(16,185,129,.14);border:2px solid #10B981;border-radius:18px;padding:18px 26px;display:flex;justify-content:space-between;align-items:center;">
  <span style="font-size:25px;font-weight:800;">3 Uncrewed Flights (G1 → G2 → G3) Before Astronauts Board H1</span>
  <span style="font-family:'JetBrains Mono';font-size:17px;color:#94A3B8;">Data: ISRO Official Release (Dec 2026)</span>
</div>
</body></html>"""
render_img(X2, 1600, 900, os.path.join(OUT_DIR, "X_Gaganyaan_Card2_16x9.png"))

# 3. X Card #3 (16:9 1600x900) — Roadmap 2027 -> 2028
X3 = f"""<!DOCTYPE html><html><head><meta charset="UTF-8"/>
<link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@700;800&family=Poppins:wght@700;800;900&display=swap" rel="stylesheet">
<style>*{{box-sizing:border-box;margin:0;padding:0;}}body{{width:1600px;height:900px;background:#0B1120;color:#F8FAFC;font-family:'Poppins',sans-serif;padding:54px 64px;position:relative;overflow:hidden;}}
.grid{{position:absolute;inset:0;background-image:linear-gradient(rgba(56,189,248,.07) 1.5px,transparent 1.5px),linear-gradient(90deg,rgba(56,189,248,.07) 1.5px,transparent 1.5px);background-size:48px 48px;}}
</style></head><body><div class="grid"></div>
<div style="position:relative;z-index:2;display:flex;justify-content:space-between;align-items:center;border-bottom:2px solid rgba(148,163,184,.2);padding-bottom:16px;">
  <div style="font-family:'JetBrains Mono';font-size:22px;font-weight:800;color:#FACC15;display:flex;align-items:center;gap:12px;">{FLAG_IN} BHARAT LENS • MISSION ROADMAP</div>
  <div style="font-family:'JetBrains Mono';font-size:20px;color:#38BDF8;font-weight:800;">SAFETY FIRST vs SPEED DEBATE</div>
</div>
<h2 style="position:relative;z-index:2;font-size:50px;font-weight:900;margin:28px 0 32px;">Gaganyaan Official Launch Sequence (2026–2028)</h2>
<div style="position:relative;z-index:2;display:grid;grid-template-columns:repeat(4,1fr);gap:20px;">
  <div style="background:rgba(15,23,42,.92);border:2px solid #34D399;border-radius:22px;padding:28px;"><div style="font-family:'JetBrains Mono';font-size:20px;color:#34D399;font-weight:800;">DEC 2026 ✓</div><div style="font-size:28px;font-weight:900;margin-top:8px;">8,000+ Tests</div><div style="font-size:19px;color:#CBD5E1;margin-top:8px;">Parachute + CMUS recovery validated.</div></div>
  <div style="background:rgba(15,23,42,.92);border:2px solid #F59E0B;border-radius:22px;padding:28px;"><div style="font-family:'JetBrains Mono';font-size:20px;color:#FACC15;font-weight:800;">Q1 2027</div><div style="font-size:28px;font-weight:900;margin-top:8px;">G1 Uncrewed</div><div style="font-size:19px;color:#CBD5E1;margin-top:8px;">First orbital test flight with humanoid payload.</div></div>
  <div style="background:rgba(15,23,42,.92);border:2px solid #38BDF8;border-radius:22px;padding:28px;"><div style="font-family:'JetBrains Mono';font-size:20px;color:#38BDF8;font-weight:800;">2027–2028</div><div style="font-size:28px;font-weight:900;margin-top:8px;">G2 &amp; G3 Tests</div><div style="font-size:19px;color:#CBD5E1;margin-top:8px;">Full life-support &amp; re-entry reliability trials.</div></div>
  <div style="background:rgba(16,185,129,.18);border:2.5px solid #10B981;border-radius:22px;padding:28px;"><div style="font-family:'JetBrains Mono';font-size:20px;color:#34D399;font-weight:800;">NOV 2028 ★</div><div style="font-size:28px;font-weight:900;margin-top:8px;">H1 Crewed</div><div style="font-size:19px;color:#FFFFFF;margin-top:8px;">Indian astronauts orbit Earth independently!</div></div>
</div>
<div style="position:relative;z-index:2;margin-top:30px;font-family:'JetBrains Mono';font-size:16px;color:#64748B;">Data: ISRO / Dept. of Space Lok Sabha Statement (Dec 2026)</div>
</body></html>"""
render_img(X3, 1600, 900, os.path.join(OUT_DIR, "X_Gaganyaan_Card3_16x9.png"))

# 4. IG Custom Grid-Safe Reel Cover (1080x1920 — ALL text centered inside 1080x1350!)
IG_COV = f"""<!DOCTYPE html><html><head><meta charset="UTF-8"/>
<link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@700;800&family=Noto+Sans+Devanagari:wght@800;900&family=Poppins:wght@800;900&display=swap" rel="stylesheet">
<style>*{{box-sizing:border-box;margin:0;padding:0;}}body{{width:1080px;height:1920px;background:#0B1120;color:#FFF;font-family:'Poppins','Noto Sans Devanagari',sans-serif;display:flex;align-items:center;justify-content:center;position:relative;overflow:hidden;}}
.grid{{position:absolute;inset:0;background-image:linear-gradient(rgba(56,189,248,.08) 1.5px,transparent 1.5px),linear-gradient(90deg,rgba(56,189,248,.08) 1.5px,transparent 1.5px);background-size:44px 44px;}}
.box{{width:940px;height:1220px;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;gap:26px;position:relative;z-index:2;padding:24px;}}
</style></head><body><div class="grid"></div>
<div class="box">
  <div style="display:flex;gap:14px;align-items:center;">{FLAG_IN}<span style="font-family:'JetBrains Mono';font-size:28px;color:#38BDF8;font-weight:800;">ISRO GAGANYAAN</span></div>
  <div style="background:#FACC15;color:#0F172A;font-family:'JetBrains Mono';font-size:32px;font-weight:900;padding:12px 30px;border-radius:999px;">8,000+ TESTS PASSED!</div>
  <h1 style="font-size:102px;font-weight:900;line-height:0.98;">INDIA IS <span style="color:#10B981;">#4</span><br>IN SPACE!</h1>
  <div style="font-size:44px;font-weight:900;color:#FACC15;">अंतरिक्ष में भारतीय यात्री</div>
  <div style="background:rgba(15,23,42,.92);border:3px solid #38BDF8;border-radius:24px;padding:22px 38px;font-size:34px;font-weight:800;">G1: Q1 2027 &nbsp;•&nbsp; H1 Crewed: Nov 2028</div>
</div>
</body></html>"""
render_img(IG_COV, 1080, 1920, os.path.join(OUT_DIR, "IG_Cover_Gaganyaan_1080x1920.png"))

# 5. IG & FB Infographic Post (4:5 1080x1350 Dark Cinematic Editorial)
IG_POST = f"""<!DOCTYPE html><html><head><meta charset="UTF-8"/>
<link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@700;800&family=Noto+Sans+Devanagari:wght@700;800;900&family=Poppins:wght@700;800;900&display=swap" rel="stylesheet">
<style>*{{box-sizing:border-box;margin:0;padding:0;}}body{{width:1080px;height:1350px;background:#0B1120;color:#F8FAFC;font-family:'Poppins','Noto Sans Devanagari',sans-serif;padding:50px;position:relative;overflow:hidden;}}
.grid{{position:absolute;inset:0;background-image:linear-gradient(rgba(56,189,248,.07) 1.5px,transparent 1.5px),linear-gradient(90deg,rgba(56,189,248,.07) 1.5px,transparent 1.5px);background-size:42px 42px;}}
.card{{background:rgba(15,23,42,.92);border:2px solid rgba(148,163,184,.28);border-radius:22px;padding:24px 28px;margin-bottom:18px;}}
</style></head><body><div class="grid"></div>
<div style="position:relative;z-index:2;">
  <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:18px;">
    <div style="display:flex;align-items:center;gap:12px;font-family:'JetBrains Mono';font-size:21px;font-weight:800;color:#FACC15;">{FLAG_IN} BHARAT LENS • SPACE BRIEF</div>
    <div style="background:#38BDF8;color:#082F49;padding:6px 16px;border-radius:999px;font-family:'JetBrains Mono';font-size:18px;font-weight:800;">DEC 2026</div>
  </div>
  <h1 style="font-size:56px;font-weight:900;line-height:1.08;">ISRO <span style="color:#10B981;">गगनयान</span> मिशन अपडेट</h1>
  <p style="font-size:26px;color:#38BDF8;font-weight:700;margin:8px 0 24px;">8,000+ टेस्ट पूरे • दुनिया का चौथा ह्यूमन स्पेसफ्लाइट देश बनने की तैयारी!</p>
  <div class="card" style="border-left:10px solid #F59E0B;">
    <div style="font-size:29px;font-weight:900;color:#FACC15;">15 Dec 2026 • नया 2-Stage पैराशूट टेस्ट सफल</div>
    <div style="font-size:23px;color:#E2E8F0;margin-top:6px;">मध्य प्रदेश के श्योपुर में DRDO, IAF और Army के साथ सुरक्षित लैंडिंग ट्रायल पूरा।</div>
  </div>
  <div class="card" style="border-left:10px solid #38BDF8;">
    <div style="font-size:29px;font-weight:900;color:#38BDF8;">18 Dec 2026 • 6-टन कैप्सूल CMUS रिकवरी पास</div>
    <div style="font-size:23px;color:#E2E8F0;margin-top:6px;">समुद्र में लैंडिंग के बाद कैप्सूल को सीधा रखने वाला सिस्टम LPSC में वेरिफाई हुआ।</div>
  </div>
  <div class="card" style="border-left:10px solid #10B981;">
    <div style="font-size:29px;font-weight:900;color:#34D399;">आधिकारिक टाइमलाइन (लोकसभा उत्तर)</div>
    <div style="font-size:23px;color:#E2E8F0;margin-top:6px;">G1 (बिना क्रू): Q1 2027 &nbsp;→&nbsp; G2 &amp; G3 ट्रायल्स &nbsp;→&nbsp; H1 (भारतीय यात्री): Nov 2028!</div>
  </div>
  <div style="background:#FACC15;color:#0F172A;border-radius:18px;padding:18px 24px;display:flex;justify-content:space-between;align-items:center;font-size:23px;font-weight:900;">
    <span>Data: ISRO / Dept. of Space (Dec 2026)</span>
    <span>Save &amp; Share • @BharatLens_HQ</span>
  </div>
</div>
</body></html>"""
render_img(IG_POST, 1080, 1350, os.path.join(OUT_DIR, "IG_FB_Gaganyaan_4x5.png"))
