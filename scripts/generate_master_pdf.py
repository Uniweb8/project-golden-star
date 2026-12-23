import os
import shutil
from playwright.sync_api import sync_playwright

DOCS_DIR = r"C:\Users\HP\.gemini\antigravity\scratch\Project-Golden-Star\docs"
ART_DIR = r"C:\Users\HP\.gemini\antigravity\brain\2a11192a-dfa4-417e-9ef2-9474ed1613dd"
os.makedirs(DOCS_DIR, exist_ok=True)

OUT_PDF = os.path.join(DOCS_DIR, "Project_Golden_Star_Master_Sheet.pdf")
ART_PDF = os.path.join(ART_DIR, "Project_Golden_Star_Master_Sheet.pdf")

HTML = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"/>
<title>Project Golden Star — Master Reference Sheet</title>
<style>
  @page { size: A4; margin: 14mm 15mm; }
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body {
    font-family: 'Segoe UI', Arial, sans-serif;
    color: #000000;
    background: #FFFFFF;
    font-size: 10.2pt;
    line-height: 1.42;
  }
  .doc-header {
    border-bottom: 2px solid #000000;
    padding-bottom: 8px;
    margin-bottom: 12px;
  }
  .doc-title {
    font-size: 16pt;
    font-weight: 700;
    letter-spacing: 0.03em;
    text-transform: uppercase;
  }
  .doc-meta {
    font-size: 9.5pt;
    margin-top: 4px;
  }
  h2 {
    font-size: 11.5pt;
    font-weight: 700;
    text-transform: uppercase;
    border-bottom: 1px solid #000000;
    padding-bottom: 3px;
    margin-top: 13px;
    margin-bottom: 7px;
  }
  table {
    width: 100%;
    border-collapse: collapse;
    margin-bottom: 8px;
    font-size: 9.3pt;
  }
  th, td {
    border: 1px solid #000000;
    padding: 5px 7px;
    text-align: left;
    vertical-align: top;
    word-break: break-word;
  }
  th {
    font-weight: 700;
    background: #F2F2F2;
  }
  ul {
    margin-left: 18px;
    margin-bottom: 6px;
  }
  li {
    margin-bottom: 3px;
  }
  .mono {
    font-family: Consolas, 'Courier New', monospace;
    font-size: 8.7pt;
  }
  .footer {
    margin-top: 12px;
    border-top: 1px solid #000000;
    padding-top: 6px;
    font-size: 8.5pt;
    display: flex;
    justify-content: space-between;
  }
</style>
</head>
<body>
  <div class="doc-header">
    <div class="doc-title">Project Golden Star — Master Reference Sheet</div>
    <div class="doc-meta">
      <strong>Brand Name:</strong> Bharat Lens &nbsp;|&nbsp;
      <strong>Unified Handle:</strong> @BharatLens_HQ &nbsp;|&nbsp;
      <strong>Governing Body:</strong> Human (Umang) &nbsp;|&nbsp;
      <strong>Assistant:</strong> Antigravity &nbsp;|&nbsp;
      <strong>Date:</strong> 23 Dec 2026
    </div>
  </div>

  <h2>1. Combined Platform Directory (4 Active Platforms)</h2>
  <table>
    <thead>
      <tr>
        <th style="width:15%;">Platform</th>
        <th style="width:20%;">Name &amp; Handle</th>
        <th style="width:39%;">Official URL / Management Link</th>
        <th style="width:26%;">Verified Setup &amp; Status</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>YouTube</strong></td>
        <td>Bharat Lens<br><span class="mono">@BharatLens_HQ</span></td>
        <td class="mono">https://www.youtube.com/@BharatLens_HQ<br>Studio: studio.youtube.com/channel/UCWS6E9LTivyIf6Zz8FM8BaQ</td>
        <td>Logo &amp; Banner Published; Country: India; Category: Education; Language: Hindi; 9 SEO Keywords Saved.</td>
      </tr>
      <tr>
        <td><strong>X (Twitter)</strong></td>
        <td>Bharat Lens<br><span class="mono">@BharatLens_HQ</span></td>
        <td class="mono">https://x.com/BharatLens_HQ</td>
        <td>Account Active; Official Bio Live.</td>
      </tr>
      <tr>
        <td><strong>Instagram</strong></td>
        <td>Bharat Lens<br><span class="mono">@bharatlens_hq</span></td>
        <td class="mono">https://www.instagram.com/bharatlens_hq/</td>
        <td>Creator Account Active; Linked with Bharat Lens Facebook Page.</td>
      </tr>
      <tr>
        <td><strong>Facebook Page</strong></td>
        <td>Bharat Lens<br>(Education Page)</td>
        <td class="mono">https://www.facebook.com/profile.php?id=61598009308530<br>Suite: https://business.facebook.com</td>
        <td>Logo, Banner &amp; Bio Live; Linked to Instagram for combined Reels/Posts.</td>
      </tr>
    </tbody>
  </table>

  <h2>2. Project Golden Star — 4 Website Portals &amp; GitHub Links</h2>
  <table>
    <thead>
      <tr>
        <th style="width:24%;">Portal / Resource</th>
        <th style="width:13%;">Hosting</th>
        <th style="width:43%;">Live URL / Local Path</th>
        <th style="width:20%;">Primary Function</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>Master Command Hub</strong><br>(Step 3.45 &amp; Step 14)</td>
        <td>GitHub Pages</td>
        <td class="mono">https://uniweb8.github.io/project-golden-star/</td>
        <td>3 Portal Buttons, Daily Upload Register, History Logger, Print PDF.</td>
      </tr>
      <tr>
        <td><strong>Progress Report Action Portal</strong></td>
        <td>GitHub Pages</td>
        <td class="mono">https://uniweb8.github.io/project-golden-star/portals/progress-report-portal/</td>
        <td>Step 3 &amp; 3.4 Reports, Live 23-Ch Rule Book, 14-Step Workflow Order.</td>
      </tr>
      <tr>
        <td><strong>Administrative Portal</strong></td>
        <td>GitHub Pages</td>
        <td class="mono">https://uniweb8.github.io/project-golden-star/portals/administrative-portal/</td>
        <td>Issues/Alerts, Antigravity Proposals, Instructions vs Severe Orders.</td>
      </tr>
      <tr>
        <td><strong>Content Review Portal</strong></td>
        <td>Local (Offline)</td>
        <td class="mono">C:\Users\HP\.gemini\antigravity\scratch\Project-Golden-Star\portals\review-portal\index.html</td>
        <td>Local HD Video/Image Preview (Zero GitHub bloat), Accept/Reject/Mark.</td>
      </tr>
      <tr>
        <td><strong>GitHub Repository</strong></td>
        <td>GitHub (Uniweb8)</td>
        <td class="mono">https://github.com/Uniweb8/project-golden-star</td>
        <td>Backup of docs, code &amp; portals (heavy video/audio excluded).</td>
      </tr>
    </tbody>
  </table>

  <h2>3. Core Architecture, Folders, Tools &amp; Backup Rules</h2>
  <table>
    <thead>
      <tr>
        <th style="width:26%;">Component</th>
        <th style="width:74%;">Details &amp; Location</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>Project Root Folder</strong></td>
        <td class="mono">C:\Users\HP\.gemini\antigravity\scratch\Project-Golden-Star</td>
      </tr>
      <tr>
        <td><strong>Content Studio Engine</strong></td>
        <td class="mono">C:\Users\HP\.gemini\antigravity\scratch\content-studio</td>
      </tr>
      <tr>
        <td><strong>Master Documents</strong></td>
        <td><strong>RULE_BOOK.md</strong> (23 Active Chapters, expandable to 25), <strong>WORKFLOW_ORDER.md</strong> (14 Steps / 20+ Sub-steps), <strong>HANDOFF.md</strong> (Mandatory session continuity).</td>
      </tr>
      <tr>
        <td><strong>Storage &amp; Backup Rule</strong></td>
        <td><strong>GitHub:</strong> Lightweight docs, portals, reports &amp; scripts only (via strict <span class="mono">.gitignore</span>).<br><strong>5 TB Google Drive:</strong> Heavy videos, audio tracks, raw assets &amp; report archives. Keep local SSD light.</td>
      </tr>
      <tr>
        <td><strong>Voice &amp; Video Stack</strong></td>
        <td><strong>Voice:</strong> Google Colab Free T4 GPU — Coqui XTTS v2 (<em>Claribel Dervla</em> Expressive) + Spotify Pedalboard Mastering.<br><strong>Video &amp; Tools:</strong> Remotion, Playwright, FFmpeg, 30 Python tools (Faster-Whisper, PySubs2, Rembg, PySceneDetect, PyTrends, Python-PPTX) + Plugins (invideo, Zapier, Kling AI, Canva, Figma, Notion).</td>
      </tr>
      <tr>
        <td><strong>Brand Assets (Approved)</strong></td>
        <td>Logo: Option 1 Navy &amp; Gold Editorial (<span class="mono">BharatLens_Logo_Option1_NavyGold.png</span>, 2048x2048)<br>Banner: Official YouTube/X Banner (<span class="mono">BharatLens_YouTube_Banner.png</span>, 2560x1440)</td>
      </tr>
      <tr>
        <td><strong>Firebase Sync Status</strong></td>
        <td><strong>Connected (100% Free Spark Plan)</strong> &mdash; Project ID: <span class="mono">project-golden-star-2026</span> | Web App: <em>Golden Star Portals</em> (Text/Register/Admin sync only; zero heavy media).</td>
      </tr>
    </tbody>
  </table>

  <h2>4. Daily Execution Cycle (Quick Operational Summary)</h2>
  <ul>
    <li><strong>Steps 1–3.05 (Start):</strong> Read Rule Book &amp; Handoff &rarr; Backup &amp; Combined Platform Report Analysis &rarr; Receive <strong>1st Order</strong> from Governing Body (Umang).</li>
    <li><strong>Steps 3.1–3.4 (Production):</strong> Work Space (Daily: 1 YT Long + 1 YT Short, X Post + Visuals, IG &amp; FB Reel/Post + Human-like Comment Replies) &rarr; Hanger &rarr; Collectoral &rarr; Deep Legal/Viral Analysis &amp; Check.</li>
    <li><strong>Steps 3.45–7 (Review):</strong> Publish to 4 Portals &rarr; Governing Body reviews locally and gives <strong>"Done"</strong> or change instructions &rarr; Assistant Governing Body applies edits.</li>
    <li><strong>Steps 8–14 (Launch):</strong> Secretariat Collector &rarr; Last-Step Improvement &rarr; Finished Good &rarr; <strong>11.A Launch</strong> or <strong>11.B Schedule</strong> &rarr; Upload &rarr; Everything Checkup &rarr; Portal Confirmation Register.</li>
    <li><strong>Non-Negotiable Rules:</strong> 100% Original Visuals, Zero Wrong India Map (Survey of India compliant only), Zero Billing/Monetary Loss without approval, Constitutional &amp; Polite tone (CCS Conduct 1964 spirit), Daily Progress (8 &rarr; 8+ Units).</li>
  </ul>

  <div class="footer">
    <span>Project Golden Star • Bharat Lens (@BharatLens_HQ)</span>
    <span>Status: Pre-Launch Checkup Complete — Awaiting First Order (Step 3.05)</span>
  </div>
</body>
</html>
"""

with sync_playwright() as p:
    b = p.chromium.launch()
    page = b.new_page()
    page.set_content(HTML, wait_until="load")
    page.pdf(path=OUT_PDF, format="A4", print_background=True, margin={"top": "12mm", "bottom": "12mm", "left": "13mm", "right": "13mm"})
    b.close()

shutil.copy2(OUT_PDF, ART_PDF)
print("PDF generated successfully:", OUT_PDF)
print("Artifact copy:", ART_PDF)
