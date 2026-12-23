import json
import os
import shutil
from playwright.sync_api import sync_playwright

ROOT = r"C:\Users\HP\.gemini\antigravity\scratch\Project-Golden-Star"
STATE_PATH = os.path.join(ROOT, "data", "golden_star_state.json")
DOCS_DIR = os.path.join(ROOT, "docs")
ART_DIR = r"C:\Users\HP\.gemini\antigravity\brain\2a11192a-dfa4-417e-9ef2-9474ed1613dd"
os.makedirs(DOCS_DIR, exist_ok=True)

DESIGNED_PDF = os.path.join(DOCS_DIR, "Project_Golden_Star_Master_Reference_Designed.pdf")
SIMPLE_PDF = os.path.join(DOCS_DIR, "Project_Golden_Star_Master_Reference_Simple_BW.pdf")

with open(STATE_PATH, "r", encoding="utf-8") as f:
    state = json.load(f)

rule_rows = "\n".join(
    f"<tr><td style='width:12%;'><strong>{r['artNo']}</strong></td><td style='width:24%;'><strong>{r['title']}</strong><br><span class='chip'>{r['category']}</span></td><td>{r['content']}</td></tr>"
    for r in state["ruleBook"]
)

wf_rows = "\n".join(
    f"<tr><td style='width:12%;'><strong>{w['stepNo']}</strong></td><td style='width:18%;'><span class='chip'>{w['phase']}</span></td><td style='width:24%;'><strong>{w['title']}</strong></td><td>{w['description']}</td></tr>"
    for w in state["workflowOrder"]
)

def build_html(bw: bool = False) -> str:
    theme_css = """
      body { color: #000; background: #fff; }
      .hero { border: 2px solid #000; background: #fff; color: #000; }
      h2 { color: #000; border-bottom: 1.5px solid #000; }
      th { background: #F2F2F2; color: #000; }
      th, td { border: 1px solid #000; }
      .chip { border: 1px solid #000; background: #fff; color: #000; }
      .box { border: 1px solid #000; background: #fff; }
      svg * { filter: grayscale(100%); }
    """ if bw else """
      body { color: #0F172A; background: #FFFFFF; }
      .hero { border: 2px solid #2563EB; border-left: 8px solid #1E3A8A; background: #EFF6FF; color: #0F172A; }
      h2 { color: #1E3A8A; border-bottom: 2px solid #2563EB; }
      th { background: #EFF6FF; color: #1E3A8A; }
      th, td { border: 1px solid #CBD5E1; }
      .chip { background: #ECFDF5; color: #059669; border: 1px solid #A7F3D0; }
      .box { border: 1.5px solid #CBD5E1; border-top: 4px solid #2563EB; background: #F8FAFC; }
    """

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"/>
<title>Project Golden Star — Comprehensive Master Reference</title>
<style>
  @page {{ size: A4; margin: 12mm 13mm; }}
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{ font-family: 'Segoe UI', Arial, sans-serif; font-size: 9.2pt; line-height: 1.38; }}
  .page-break {{ page-break-before: always; }}
  .hero {{ border-radius: 10px; padding: 14px 18px; margin-bottom: 12px; }}
  .hero h1 {{ font-size: 16pt; font-weight: 800; letter-spacing: 0.02em; }}
  .hero .meta {{ font-size: 9pt; margin-top: 5px; }}
  h2 {{ font-size: 11pt; font-weight: 800; text-transform: uppercase; padding-bottom: 3px; margin: 11px 0 7px; }}
  table {{ width: 100%; border-collapse: collapse; margin-bottom: 8px; font-size: 8.4pt; }}
  th, td {{ padding: 4.5px 6px; text-align: left; vertical-align: top; word-break: break-word; }}
  th {{ font-weight: 700; }}
  .chip {{ display: inline-block; padding: 1px 6px; border-radius: 999px; font-size: 7.3pt; font-weight: 700; margin-top: 2px; }}
  .mono {{ font-family: Consolas, monospace; font-size: 8pt; }}
  .grid2 {{ display: grid; grid-template-columns: 1fr 1fr; gap: 12px; margin-bottom: 10px; }}
  .box {{ border-radius: 10px; padding: 10px 12px; }}
  .compact td, .compact th {{ padding: 2.2px 5px; font-size: 7.3pt; line-height: 1.24; }}
  .footer {{ margin-top: 8px; border-top: 1px solid #94A3B8; padding-top: 4px; font-size: 8pt; display: flex; justify-content: space-between; }}
  {theme_css}
</style>
</head>
<body>

  <!-- PAGE 1: EXECUTIVE OVERVIEW, PLATFORMS & PORTALS -->
  <div class="hero">
    <h1>PROJECT GOLDEN STAR — COMPREHENSIVE MASTER REFERENCE</h1>
    <div class="meta">
      <strong>Brand:</strong> Bharat Lens (@BharatLens_HQ) &nbsp;|&nbsp;
      <strong>Governing Body:</strong> Human (Umang) &nbsp;|&nbsp;
      <strong>Assistant:</strong> Antigravity &nbsp;|&nbsp;
      <strong>Firebase:</strong> project-golden-star-2026 (Spark Free) &nbsp;|&nbsp;
      <strong>Date:</strong> 23 Dec 2026
    </div>
  </div>

  <h2>1. Combined Platform Directory (4 Active Platforms)</h2>
  <table>
    <thead><tr><th style="width:14%;">Platform</th><th style="width:19%;">Brand &amp; Handle</th><th style="width:39%;">Official URL / Dashboard</th><th style="width:28%;">Verified Setup &amp; Daily Quota</th></tr></thead>
    <tbody>
      <tr><td><strong>YouTube</strong></td><td>Bharat Lens<br><span class="mono">@BharatLens_HQ</span></td><td class="mono">https://www.youtube.com/@BharatLens_HQ<br>studio.youtube.com/channel/UCWS6E9LTivyIf6Zz8FM8BaQ</td><td>Logo, Banner, India, Education, Hindi, 9 Keywords.<br><strong>Daily:</strong> 1 Long + 1 Short (Today: Test Short).</td></tr>
      <tr><td><strong>X (Twitter)</strong></td><td>Bharat Lens<br><span class="mono">@BharatLens_HQ</span></td><td class="mono">https://x.com/BharatLens_HQ</td><td>Active + Bio Live.<br><strong>Daily:</strong> Minimum 2–3 Posts with visuals.</td></tr>
      <tr><td><strong>Instagram</strong></td><td>Bharat Lens<br><span class="mono">@bharatlens_hq</span></td><td class="mono">https://www.instagram.com/bharatlens_hq/</td><td>Creator Account linked to FB Page.<br><strong>Daily:</strong> 1 Reel + 1 Infographic/Post.</td></tr>
      <tr><td><strong>Facebook Page</strong></td><td>Bharat Lens<br>(Education)</td><td class="mono">https://www.facebook.com/profile.php?id=61598009308530<br>Suite: https://business.facebook.com</td><td>Logo, Banner, Bio &amp; IG Linked.<br><strong>Daily:</strong> 1 Reel + 1 Post via Business Suite.</td></tr>
    </tbody>
  </table>

  <h2>2. Project Golden Star — 4 Standalone Installable PWA Portals</h2>
  <table>
    <thead><tr><th style="width:23%;">Portal / Repo</th><th style="width:14%;">Hosting &amp; PWA</th><th style="width:43%;">Live URL / Local Path</th><th style="width:20%;">Core Role</th></tr></thead>
    <tbody>
      <tr><td><strong>Master Command Hub</strong></td><td>GitHub Pages (PWA)</td><td class="mono">https://uniweb8.github.io/project-golden-star/</td><td>3 Portal Cards, Daily Register, History Logger, Dual PDF.</td></tr>
      <tr><td><strong>Progress Report &amp; Digital Constitution</strong></td><td>GitHub Pages (PWA)</td><td class="mono">https://uniweb8.github.io/project-golden-star/portals/progress-report-portal/</td><td>Editable 23-Article Rule Book, Editable 14-Step Workflow, Reports.</td></tr>
      <tr><td><strong>Administrative Portal</strong></td><td>GitHub Pages (PWA)</td><td class="mono">https://uniweb8.github.io/project-golden-star/portals/administrative-portal/</td><td>Orders, Instructions, Alerts &amp; Proposals Log.</td></tr>
      <tr><td><strong>Content Review Portal</strong></td><td>Local / Hybrid (PWA)</td><td class="mono">C:\\Users\\HP\\.gemini\\antigravity\\scratch\\Project-Golden-Star\\portals\\review-portal\\index.html</td><td>Local HD Video/Image Preview (Zero GitHub bloat).</td></tr>
      <tr><td><strong>GitHub Repository</strong></td><td>GitHub (Uniweb8)</td><td class="mono">https://github.com/Uniweb8/project-golden-star</td><td>Code, Docs, Rule Book &amp; Portals Backup.</td></tr>
    </tbody>
  </table>

  <h2>3. Strategic Focus Allocation &amp; System Architecture (Visual Charts)</h2>
  <div class="grid2">
    <div class="box" style="display:flex;align-items:center;gap:14px;">
      <svg width="115" height="115" viewBox="0 0 120 120">
        <circle cx="60" cy="60" r="42" fill="none" stroke="#E2E8F0" stroke-width="20"/>
        <circle cx="60" cy="60" r="42" fill="none" stroke="#2563EB" stroke-width="20" stroke-dasharray="145 264" transform="rotate(-90 60 60)"/>
        <circle cx="60" cy="60" r="42" fill="none" stroke="#059669" stroke-width="20" stroke-dasharray="66 264" stroke-dashoffset="-145" transform="rotate(-90 60 60)"/>
        <circle cx="60" cy="60" r="42" fill="none" stroke="#D97706" stroke-width="20" stroke-dasharray="53 264" stroke-dashoffset="-211" transform="rotate(-90 60 60)"/>
        <text x="60" y="64" text-anchor="middle" font-size="12" font-weight="700" fill="#0F172A">100%</text>
      </svg>
      <div style="font-size:8.3pt;">
        <strong>Platform Effort Split (Pie Chart)</strong><br/>
        • <strong>YouTube (55%):</strong> Core Watch-Time &amp; RPM<br/>
        • <strong>IG + FB Suite (25%):</strong> Discovery Reels<br/>
        • <strong>X / Twitter (20%):</strong> Min 2 Posts/Day Authority
      </div>
    </div>
    <div class="box" style="font-size:8.3pt;">
      <strong>Storage, Backup &amp; Voice Stack</strong><br/>
      • <strong>GitHub:</strong> Lightweight Docs, Portals &amp; JSON only.<br/>
      • <strong>5 TB Google Drive:</strong> Heavy Videos, Audio &amp; Archives.<br/>
      • <strong>Voice:</strong> Free Colab T4 GPU — XTTS v2 (<em>Claribel Dervla</em>) + Pedalboard.<br/>
      • <strong>Video Engine:</strong> Remotion, Playwright, FFmpeg, 30 Python Tools.<br/>
      • <strong>Firebase:</strong> <span class="mono">project-golden-star-2026</span> (100% Free Spark).
    </div>
  </div>
  <div class="footer"><span>Project Golden Star — Master Reference</span><span>Page 1 of 4 • Executive Overview</span></div>

  <!-- PAGE 2: COMPLETE 23-ARTICLE DIGITAL CONSTITUTION RULE BOOK -->
  <div class="page-break"></div>
  <h2>4. Complete Digital Constitution — Rule Book (Articles 1 to 23)</h2>
  <table class="compact">
    <thead><tr><th>Article</th><th>Title &amp; Category</th><th>Constitutional Mandate (Editable Remotely via Progress Portal)</th></tr></thead>
    <tbody>{rule_rows}</tbody>
  </table>
  <div class="footer"><span>Project Golden Star — Digital Constitution</span><span>Page 2 of 4 • Complete 23-Article Rule Book</span></div>

  <!-- PAGE 3: COMPLETE 14-STEP WORKFLOW ORDER + VISUAL DIAGRAM -->
  <div class="page-break"></div>
  <h2>5. Complete 14-Step Master Workflow Order (Step 1 to Step 14)</h2>
  <div class="box" style="margin-bottom:10px;text-align:center;">
    <svg width="100%" height="58" viewBox="0 0 760 58">
      <rect x="4" y="8" width="165" height="40" rx="8" fill="#EFF6FF" stroke="#2563EB" stroke-width="1.5"/>
      <text x="86" y="25" text-anchor="middle" font-size="10" font-weight="700" fill="#1E3A8A">Phase I: Steps 1–3.05</text>
      <text x="86" y="39" text-anchor="middle" font-size="8.5" fill="#475569">Sync, Report &amp; 1st Order</text>
      <line x1="169" y1="28" x2="195" y2="28" stroke="#0F172A" stroke-width="2"/>
      <rect x="195" y="8" width="175" height="40" rx="8" fill="#ECFDF5" stroke="#059669" stroke-width="1.5"/>
      <text x="282" y="25" text-anchor="middle" font-size="10" font-weight="700" fill="#065F46">Phase II: Steps 3.1–3.4</text>
      <text x="282" y="39" text-anchor="middle" font-size="8.5" fill="#475569">Work Space, Hanger &amp; Audit</text>
      <line x1="370" y1="28" x2="396" y2="28" stroke="#0F172A" stroke-width="2"/>
      <rect x="396" y="8" width="165" height="40" rx="8" fill="#FFFBEB" stroke="#D97706" stroke-width="1.5"/>
      <text x="478" y="25" text-anchor="middle" font-size="10" font-weight="700" fill="#92400E">Phase III: Steps 3.45–7</text>
      <text x="478" y="39" text-anchor="middle" font-size="8.5" fill="#475569">4 Portals &amp; "Done" Approval</text>
      <line x1="561" y1="28" x2="587" y2="28" stroke="#0F172A" stroke-width="2"/>
      <rect x="587" y="8" width="168" height="40" rx="8" fill="#FFF1F2" stroke="#E11D48" stroke-width="1.5"/>
      <text x="671" y="25" text-anchor="middle" font-size="10" font-weight="700" fill="#9F1239">Phase IV: Steps 8–14</text>
      <text x="671" y="39" text-anchor="middle" font-size="8.5" fill="#475569">Polish, Upload &amp; Confirm</text>
    </svg>
  </div>
  <table class="compact">
    <thead><tr><th>Step</th><th>Phase</th><th>Step Title</th><th>Operational Procedure</th></tr></thead>
    <tbody>{wf_rows}</tbody>
  </table>
  <div class="footer"><span>Project Golden Star — Workflow SOP</span><span>Page 3 of 4 • Complete 14-Step Workflow Order</span></div>

  <!-- PAGE 4: TEST CYCLE LOCK, GRAP MATRIX & GOVERNANCE CHECKLIST -->
  <div class="page-break"></div>
  <h2>6. Today's Test Cycle Lock (23 Dec 2026) vs Regular Daily Schedule</h2>
  <table>
    <thead><tr><th style="width:20%;">Platform</th><th style="width:40%;">Test Cycle Lock (Today — 23 Dec 2026)</th><th style="width:40%;">Regular Daily Format (Next Day Onward — Editable)</th></tr></thead>
    <tbody>
      <tr><td><strong>YouTube</strong></td><td>1 Test Short Video (60s Vertical) / Sample</td><td>1 Long Video (16:9) + 1 Short Video (9:16)</td></tr>
      <tr><td><strong>X (Twitter)</strong></td><td><strong>Minimum 2 Posts</strong> (2–3 crisp posts + infographics)</td><td><strong>Minimum 2–3 Posts/day</strong> (3–4 lines + visuals)</td></tr>
      <tr><td><strong>Instagram</strong></td><td>1 Reel + 1 Infographic Post</td><td>1 Reel + 1 Post / Carousel</td></tr>
      <tr><td><strong>Facebook Page</strong></td><td>1 Reel + 1 Infographic Post (via Meta Business Suite)</td><td>1 Reel + 1 Post (via Meta Business Suite)</td></tr>
    </tbody>
  </table>

  <h2>7. GRAP Escalation Matrix &amp; Growth Targets</h2>
  <table>
    <thead><tr><th style="width:16%;">Stage</th><th style="width:32%;">Trigger Condition</th><th style="width:52%;">Mandatory Corrective Action</th></tr></thead>
    <tbody>
      <tr><td><strong>Stage 0 (Normal)</strong></td><td>CTR &ge; 5.5%, 30s Retention &ge; 65%</td><td>Maintain regular daily upload rhythm and continuous daily improvement (8 &rarr; 8+ units).</td></tr>
      <tr><td><strong>GRAP-1 (Alert)</strong></td><td>24h CTR &lt; 4% or views 40% below avg</td><td>Immediate 24h Title + Thumbnail A/B replacement &amp; tighter 10-second opening hook.</td></tr>
      <tr><td><strong>GRAP-2 (Turbo)</strong></td><td>Monthly growth milestone missed</td><td>Shift to 24–48h Breaking/Trending topics, Shorts Blitz, rapid cross-platform seeding.</td></tr>
      <tr><td><strong>GRAP-3 (Pivot)</strong></td><td>Sustained 60–90 day stagnation</td><td>Full format audit, retire bottom-performing formats, double-down on top 20% winners.</td></tr>
    </tbody>
  </table>

  <h2>8. Pre-Launch Legal, Sync &amp; Quality Checklist</h2>
  <div class="box">
    <ul style="margin-left:18px;font-size:8.6pt;line-height:1.55;">
      <li><strong>Remote Rule Book Sync Mandate:</strong> Before starting any step, Antigravity checks for remote Digital Constitution / Workflow edits and syncs them into local files, History Logger, and GitHub backup.</li>
      <li><strong>India Map Compliance:</strong> Zero AI-generated India maps. Only Governing-Body-approved Survey of India compliant Master SVG Map allowed.</li>
      <li><strong>Zero Billing Guarantee:</strong> Strictly no paid API calls, subscriptions, or financial spend without explicit Governing Body approval (Article 17).</li>
      <li><strong>100% Original Assets:</strong> All visuals, charts, animations, and voiceovers are 100% original — zero copyright strike or reused content risk.</li>
      <li><strong>PWA Mobile Access:</strong> All 4 portals are installable individually as standalone Web Apps on Mobile, Tablet, and Desktop with Light Theme &amp; Dual PDF Print.</li>
    </ul>
  </div>
  <div class="footer"><span>Project Golden Star • Bharat Lens (@BharatLens_HQ)</span><span>Page 4 of 4 • Ready for First Order (Step 3.05)</span></div>

</body>
</html>"""

with sync_playwright() as p:
    b = p.chromium.launch()
    page = b.new_page()
    for out_path, bw in [(DESIGNED_PDF, False), (SIMPLE_PDF, True)]:
        page.set_content(build_html(bw=bw), wait_until="load")
        page.pdf(path=out_path, format="A4", print_background=True, margin={"top": "11mm", "bottom": "11mm", "left": "12mm", "right": "12mm"})
        shutil.copy2(out_path, os.path.join(ART_DIR, os.path.basename(out_path)))
        print("Generated:", out_path)
    b.close()
