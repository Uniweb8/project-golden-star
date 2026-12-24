import os
from playwright.sync_api import sync_playwright

OUT_DIR = r"C:\Users\HP\.gemini\antigravity\scratch\Project-Golden-Star\workspace\05_finished_good\loop4_2026_12_23"
os.makedirs(OUT_DIR, exist_ok=True)

FLAG_IN = '<svg width="42" height="28" viewBox="0 0 27 18" style="border-radius:4px;border:1.5px solid #fff;"><rect width="27" height="6" fill="#FF9933"/><rect y="6" width="27" height="6" fill="#FFF"/><rect y="12" width="27" height="6" fill="#138808"/><circle cx="13.5" cy="9" r="2.1" fill="none" stroke="#000080" stroke-width="0.9"/></svg>'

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
    print("Saved Loop 4 graphic:", out_path)

# 1. X Card #1 (16:9 1600x900)
X1 = f"""<!DOCTYPE html><html><head><meta charset="UTF-8"/>
<link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@700;800&family=Poppins:wght@700;800;900&display=swap" rel="stylesheet">
<style>*{{box-sizing:border-box;margin:0;padding:0;}}body{{width:1600px;height:900px;background:#070D19;color:#F8FAFC;font-family:'Poppins',sans-serif;padding:54px 64px;position:relative;overflow:hidden;}}
.grid{{position:absolute;inset:0;background-image:linear-gradient(rgba(56,189,248,.07) 1.5px,transparent 1.5px),linear-gradient(90deg,rgba(56,189,248,.07) 1.5px,transparent 1.5px);background-size:48px 48px;}}
.box{{background:rgba(15,23,42,.92);border:2.5px solid #38BDF8;border-radius:24px;padding:28px 34px;}}
</style></head><body><div class="grid"></div>
<div style="position:relative;z-index:2;display:flex;justify-content:space-between;align-items:center;border-bottom:2px solid rgba(148,163,184,.2);padding-bottom:16px;">
  <div style="font-family:'JetBrains Mono';font-size:22px;font-weight:800;color:#FACC15;display:flex;align-items:center;gap:12px;">{FLAG_IN} BHARAT LENS • GAGANYAAN PART 2</div>
  <div style="font-family:'JetBrains Mono';font-size:20px;color:#38BDF8;font-weight:800;">ISRO VYOMMITRA AI ROBOT</div>
</div>
<div style="position:relative;z-index:2;margin-top:34px;display:grid;grid-template-columns:1.1fr .9fr;gap:38px;align-items:center;">
  <div>
    <div style="font-family:'JetBrains Mono';font-size:20px;color:#34D399;font-weight:800;margin-bottom:10px;">ZERO ANIMALS • 100% AI HUMANOID TEST</div>
    <h1 style="font-size:74px;font-weight:900;line-height:1.02;">MEET <span style="color:#FACC15;">VYOMMITRA</span>:<br>INDIA'S <span style="color:#38BDF8;">SPACE ROBOT.</span></h1>
    <p style="font-size:25px;color:#CBD5E1;margin-top:18px;line-height:1.4;">Before Indian astronauts board Gaganyaan in 2028, ISRO's bilingual half-humanoid robot will fly solo on G1 in Q1 2027.</p>
    <div style="font-family:'JetBrains Mono';font-size:15px;color:#64748B;margin-top:24px;">Data: ISRO / VSSC &amp; IISU Official Specifications</div>
  </div>
  <div style="display:flex;flex-direction:column;gap:18px;">
    <div class="box" style="border-color:#F59E0B;display:flex;justify-content:space-between;align-items:center;">
      <div><div style="font-size:19px;color:#94A3B8;font-weight:700;">DESIGN ARCHITECTURE</div><div style="font-size:28px;font-weight:900;margin-top:2px;">Half-Humanoid (0 Legs)</div></div>
      <div style="font-family:'JetBrains Mono';font-size:44px;font-weight:800;color:#FACC15;">0-G</div>
    </div>
    <div class="box" style="border-color:#10B981;display:flex;justify-content:space-between;align-items:center;">
      <div><div style="font-size:19px;color:#94A3B8;font-weight:700;">COMMUNICATION</div><div style="font-size:28px;font-weight:900;margin-top:2px;">Hindi &amp; English AI</div></div>
      <div style="font-family:'JetBrains Mono';font-size:42px;font-weight:800;color:#10B981;">2 LANG</div>
    </div>
    <div class="box" style="border-color:#38BDF8;display:flex;justify-content:space-between;align-items:center;">
      <div><div style="font-size:19px;color:#94A3B8;font-weight:700;">FIRST ORBITAL FLIGHT</div><div style="font-size:28px;font-weight:900;margin-top:2px;">Gaganyaan G1</div></div>
      <div style="font-family:'JetBrains Mono';font-size:44px;font-weight:800;color:#38BDF8;">Q1 2027</div>
    </div>
  </div>
</div>
</body></html>"""
render_img(X1, 1600, 900, os.path.join(OUT_DIR, "X_Vyommitra_Card1_16x9.png"))

# 2. X Card #2 (16:9 1600x900)
X2 = f"""<!DOCTYPE html><html><head><meta charset="UTF-8"/>
<link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@700;800&family=Poppins:wght@700;800;900&display=swap" rel="stylesheet">
<style>*{{box-sizing:border-box;margin:0;padding:0;}}body{{width:1600px;height:900px;background:#070D19;color:#F8FAFC;font-family:'Poppins',sans-serif;padding:54px 64px;position:relative;overflow:hidden;}}
.grid{{position:absolute;inset:0;background-image:linear-gradient(rgba(56,189,248,.07) 1.5px,transparent 1.5px),linear-gradient(90deg,rgba(56,189,248,.07) 1.5px,transparent 1.5px);background-size:48px 48px;}}
.c{{background:rgba(15,23,42,.92);border:2px solid rgba(148,163,184,.28);border-radius:24px;padding:30px;}}
</style></head><body><div class="grid"></div>
<div style="position:relative;z-index:2;display:flex;justify-content:space-between;align-items:center;border-bottom:2px solid rgba(148,163,184,.2);padding-bottom:16px;">
  <div style="font-family:'JetBrains Mono';font-size:22px;font-weight:800;color:#FACC15;display:flex;align-items:center;gap:12px;">{FLAG_IN} BHARAT LENS • CAPABILITIES</div>
  <div style="font-family:'JetBrains Mono';font-size:20px;color:#34D399;font-weight:800;">WHAT VYOMMITRA DOES IN ORBIT</div>
</div>
<h2 style="position:relative;z-index:2;font-size:50px;font-weight:900;margin:26px 0 24px;">3 Critical Jobs Inside the Crew Capsule</h2>
<div style="position:relative;z-index:2;display:grid;grid-template-columns:repeat(3,1fr);gap:24px;">
  <div class="c" style="border-top:8px solid #F59E0B;">
    <div style="font-family:'JetBrains Mono';font-size:18px;color:#FACC15;font-weight:800;">01 • CABIN CONTROLS</div>
    <div style="font-size:32px;font-weight:900;margin-top:8px;">Switch Panels</div>
    <div style="font-size:21px;color:#CBD5E1;margin-top:10px;">Bends forward &amp; sideways to operate cockpit switches and execute mission commands.</div>
  </div>
  <div class="c" style="border-top:8px solid #38BDF8;">
    <div style="font-family:'JetBrains Mono';font-size:18px;color:#38BDF8;font-weight:800;">02 • LIFE SUPPORT</div>
    <div style="font-size:32px;font-weight:900;margin-top:8px;">Oxygen &amp; Temp</div>
    <div style="font-size:21px;color:#CBD5E1;margin-top:10px;">Monitors cabin air pressure, oxygen levels, radiation &amp; thermal safety in real time.</div>
  </div>
  <div class="c" style="border-top:8px solid #10B981;">
    <div style="font-family:'JetBrains Mono';font-size:18px;color:#34D399;font-weight:800;">03 • BUILT FOR LAUNCH</div>
    <div style="font-size:32px;font-weight:900;margin-top:8px;">Heat-Proof Alloy</div>
    <div style="font-size:21px;color:#CBD5E1;margin-top:10px;">Lightweight aluminum alloy engineered to survive intense rocket vibration &amp; G-forces.</div>
  </div>
</div>
<div style="position:relative;z-index:2;margin-top:26px;background:rgba(56,189,248,.14);border:2px solid #38BDF8;border-radius:18px;padding:18px 26px;display:flex;justify-content:space-between;align-items:center;">
  <span style="font-size:25px;font-weight:800;">Built by Vikram Sarabhai Space Centre (VSSC) &amp; IISU</span>
  <span style="font-family:'JetBrains Mono';font-size:17px;color:#94A3B8;">Data: ISRO Gaganyaan Program</span>
</div>
</body></html>"""
render_img(X2, 1600, 900, os.path.join(OUT_DIR, "X_Vyommitra_Card2_16x9.png"))

# 3. X Card #3 (16:9 1600x900)
X3 = f"""<!DOCTYPE html><html><head><meta charset="UTF-8"/>
<link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@700;800&family=Poppins:wght@700;800;900&display=swap" rel="stylesheet">
<style>*{{box-sizing:border-box;margin:0;padding:0;}}body{{width:1600px;height:900px;background:#070D19;color:#F8FAFC;font-family:'Poppins',sans-serif;padding:54px 64px;position:relative;overflow:hidden;}}
.grid{{position:absolute;inset:0;background-image:linear-gradient(rgba(56,189,248,.07) 1.5px,transparent 1.5px),linear-gradient(90deg,rgba(56,189,248,.07) 1.5px,transparent 1.5px);background-size:48px 48px;}}
</style></head><body><div class="grid"></div>
<div style="position:relative;z-index:2;display:flex;justify-content:space-between;align-items:center;border-bottom:2px solid rgba(148,163,184,.2);padding-bottom:16px;">
  <div style="font-family:'JetBrains Mono';font-size:22px;font-weight:800;color:#FACC15;display:flex;align-items:center;gap:12px;">{FLAG_IN} BHARAT LENS • FUTURE OF SPACE</div>
  <div style="font-family:'JetBrains Mono';font-size:20px;color:#38BDF8;font-weight:800;">AI ROBOTS vs HUMAN ASTRONAUTS</div>
</div>
<div style="position:relative;z-index:2;margin-top:46px;display:grid;grid-template-columns:1fr 1fr;gap:34px;align-items:center;">
  <div style="background:rgba(15,23,42,.92);border:2.5px solid #F59E0B;border-radius:26px;padding:42px;text-align:center;">
    <div style="font-family:'JetBrains Mono';font-size:88px;font-weight:800;color:#FACC15;line-height:1.05;">NO ANIMALS</div>
    <div style="font-size:32px;font-weight:900;margin-top:12px;">Ethical AI Testing Era</div>
    <div style="font-size:22px;color:#CBD5E1;margin-top:12px;">Unlike 1950s–60s animal flights, India tests human safety using an AI half-humanoid.</div>
  </div>
  <div style="display:flex;flex-direction:column;gap:22px;">
    <div style="background:rgba(16,185,129,.14);border:2px solid #10B981;border-radius:22px;padding:28px;">
      <div style="font-family:'JetBrains Mono';font-size:18px;color:#34D399;font-weight:800;">NEXT IN SERIES (PART 3)</div>
      <div style="font-size:30px;font-weight:900;margin-top:6px;">4 Indian Astronauts' Extreme Training</div>
      <div style="font-size:21px;color:#E2E8F0;margin-top:6px;">Follow @BharatLens_HQ for Part 3 of our Gaganyaan Deep Dive.</div>
    </div>
    <div style="background:rgba(56,189,248,.12);border:2px solid #38BDF8;border-radius:22px;padding:28px;">
      <div style="font-family:'JetBrains Mono';font-size:18px;color:#38BDF8;font-weight:800;">THE BIG DEBATE</div>
      <div style="font-size:30px;font-weight:900;margin-top:6px;">Will AI Robots Replace Astronauts?</div>
      <div style="font-size:21px;color:#E2E8F0;margin-top:6px;">Or will humans always lead deep-space exploration?</div>
    </div>
  </div>
</div>
</body></html>"""
render_img(X3, 1600, 900, os.path.join(OUT_DIR, "X_Vyommitra_Card3_16x9.png"))

# 4. IG Custom Grid-Safe Reel Cover (1080x1920 — centered inside 1080x1350!)
IG_COV = f"""<!DOCTYPE html><html><head><meta charset="UTF-8"/>
<link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@700;800&family=Noto+Sans+Devanagari:wght@800;900&family=Poppins:wght@800;900&display=swap" rel="stylesheet">
<style>*{{box-sizing:border-box;margin:0;padding:0;}}body{{width:1080px;height:1920px;background:#070D19;color:#FFF;font-family:'Poppins','Noto Sans Devanagari',sans-serif;display:flex;align-items:center;justify-content:center;position:relative;overflow:hidden;}}
.grid{{position:absolute;inset:0;background-image:linear-gradient(rgba(56,189,248,.08) 1.5px,transparent 1.5px),linear-gradient(90deg,rgba(56,189,248,.08) 1.5px,transparent 1.5px);background-size:44px 44px;}}
.box{{width:940px;height:1220px;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;gap:26px;position:relative;z-index:2;padding:24px;}}
</style></head><body><div class="grid"></div>
<div class="box">
  <div style="display:flex;gap:14px;align-items:center;">{FLAG_IN}<span style="font-family:'JetBrains Mono';font-size:28px;color:#38BDF8;font-weight:800;">GAGANYAAN PART 2</span></div>
  <div style="background:#FACC15;color:#0F172A;font-family:'JetBrains Mono';font-size:32px;font-weight:900;padding:12px 30px;border-radius:999px;">ISRO AI SPACE ROBOT</div>
  <h1 style="font-size:100px;font-weight:900;line-height:0.98;">VYOMMITRA<br><span style="color:#10B981;">IN SPACE!</span></h1>
  <div style="font-size:44px;font-weight:900;color:#FACC15;">इंसानों से पहले अंतरिक्ष में!</div>
  <div style="background:rgba(15,23,42,.92);border:3px solid #38BDF8;border-radius:24px;padding:22px 38px;font-size:34px;font-weight:800;">0 Legs &nbsp;•&nbsp; Hindi + English AI &nbsp;•&nbsp; Q1 2027</div>
</div>
</body></html>"""
render_img(IG_COV, 1080, 1920, os.path.join(OUT_DIR, "IG_Cover_Vyommitra_1080x1920.png"))

# 5. IG & FB Infographic Post (4:5 1080x1350)
IG_POST = f"""<!DOCTYPE html><html><head><meta charset="UTF-8"/>
<link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@700;800&family=Noto+Sans+Devanagari:wght@700;800;900&family=Poppins:wght@700;800;900&display=swap" rel="stylesheet">
<style>*{{box-sizing:border-box;margin:0;padding:0;}}body{{width:1080px;height:1350px;background:#070D19;color:#F8FAFC;font-family:'Poppins','Noto Sans Devanagari',sans-serif;padding:50px;position:relative;overflow:hidden;}}
.grid{{position:absolute;inset:0;background-image:linear-gradient(rgba(56,189,248,.07) 1.5px,transparent 1.5px),linear-gradient(90deg,rgba(56,189,248,.07) 1.5px,transparent 1.5px);background-size:42px 42px;}}
.card{{background:rgba(15,23,42,.92);border:2px solid rgba(148,163,184,.28);border-radius:22px;padding:24px 28px;margin-bottom:18px;}}
</style></head><body><div class="grid"></div>
<div style="position:relative;z-index:2;">
  <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:18px;">
    <div style="display:flex;align-items:center;gap:12px;font-family:'JetBrains Mono';font-size:21px;font-weight:800;color:#FACC15;">{FLAG_IN} BHARAT LENS • GAGANYAAN PART 2</div>
    <div style="background:#38BDF8;color:#082F49;padding:6px 16px;border-radius:999px;font-family:'JetBrains Mono';font-size:18px;font-weight:800;">Q1 2027</div>
  </div>
  <h1 style="font-size:56px;font-weight:900;line-height:1.08;">ISRO की <span style="color:#FACC15;">व्योममित्र</span> AI रोबोट</h1>
  <p style="font-size:26px;color:#38BDF8;font-weight:700;margin:8px 0 24px;">इंसानों से पहले अंतरिक्ष में जाने वाली भारत की हाफ़-ह्यूमनॉइड रोबोट!</p>
  <div class="card" style="border-left:10px solid #F59E0B;">
    <div style="font-size:29px;font-weight:900;color:#FACC15;">1. इसके पैर क्यों नहीं हैं? (Zero Gravity)</div>
    <div style="font-size:23px;color:#E2E8F0;margin-top:6px;">अंतरिक्ष में चलने की ज़रूरत नहीं होती — इसलिए यह सिर्फ़ सिर, धड़ और हाथों वाली हाफ़-ह्यूमनॉइड है।</div>
  </div>
  <div class="card" style="border-left:10px solid #38BDF8;">
    <div style="font-size:29px;font-weight:900;color:#38BDF8;">2. हिंदी + अंग्रेज़ी AI और स्विच पैनल कंट्रोल</div>
    <div style="font-size:23px;color:#E2E8F0;margin-top:6px;">इंसानों की तरह कॉकपिट स्विच चलाती है और ऑक्सीजन, तापमान व एयर प्रेशर की निगरानी करती है।</div>
  </div>
  <div class="card" style="border-left:10px solid #10B981;">
    <div style="font-size:29px;font-weight:900;color:#34D399;">3. जानवरों की जगह 100% AI सुरक्षा टेस्ट</div>
    <div style="font-size:23px;color:#E2E8F0;margin-top:6px;">Q1 2027 में गगनयान G1 पर उड़ान भरकर 2028 के भारतीय अंतरिक्ष यात्रियों का रास्ता सुरक्षित करेगी।</div>
  </div>
  <div style="background:#FACC15;color:#0F172A;border-radius:18px;padding:18px 24px;display:flex;justify-content:space-between;align-items:center;font-size:23px;font-weight:900;">
    <span>Data: ISRO / VSSC &amp; IISU</span>
    <span>Save &amp; Share • @BharatLens_HQ</span>
  </div>
</div>
</body></html>"""
render_img(IG_POST, 1080, 1350, os.path.join(OUT_DIR, "IG_FB_Vyommitra_4x5.png"))
