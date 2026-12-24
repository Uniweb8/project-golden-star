"""
Generate Project Golden Star — Complete Master Reference Report v2 (10+ Pages, Pure B&W A4)
Same crisp B&W format as BharatLens_Website_Master_Backup.pdf — ZERO raw secrets/passwords!
"""
import json
import os
from playwright.sync_api import sync_playwright

BASE = r"C:\Users\HP\.gemini\antigravity\scratch\Project-Golden-Star"
STATE_PATH = os.path.join(BASE, "data", "golden_star_state.json")
OUT_PDF = os.path.join(BASE, "workspace", "private_keepsake", "Project_Golden_Star_Complete_Master_Report_v2.pdf")
os.makedirs(os.path.dirname(OUT_PDF), exist_ok=True)

with open(STATE_PATH, "r", encoding="utf-8") as f:
    state = json.load(f)

articles_rows = ""
for idx, r in enumerate(state.get("ruleBook", []), start=1):
    articles_rows += f"""
    <div class="art-block">
      <div class="art-head">{r['artNo']} — {r['title']} <span class="tag">[{r['category']}]</span></div>
      <p>{r['content']}</p>
    </div>"""

wf_rows = ""
for w in state.get("workflowOrder", []):
    wf_rows += f"<tr><td><strong>{w['stepNo']}</strong></td><td>{w['phase']}</td><td><strong>{w['title']}</strong></td><td>{w['description']}</td></tr>"

score_rows = ""
for s in state.get("scoreRegister", []):
    score_rows += f"<tr><td>{s['date']}</td><td><strong>{s['cycle']}</strong></td><td><strong>{s['combinedScore']} / 10</strong></td><td>{s['trend']}</td><td>{s['remarks']}</td></tr>"

daily_rows = ""
for d in state.get("dailyRegister", [])[:24]:
    daily_rows += f"<tr><td>{d['date']}</td><td><strong>{d['platform']}</strong></td><td>{d['title']}</td><td>{d['status']}</td></tr>"

HTML = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8" />
<style>
  @page {{
    size: A4;
    margin: 16mm 15mm 18mm 15mm;
    @bottom-left {{ content: "Project Golden Star — Bharat Lens Official Master Report v2"; font-family: 'Segoe UI', Arial, sans-serif; font-size: 8.5pt; color: #444; }}
    @bottom-right {{ content: "Page " counter(page) " of " counter(pages); font-family: 'Segoe UI', Arial, sans-serif; font-size: 8.5pt; color: #444; }}
  }}
  * {{ box-sizing: border-box; }}
  body {{ font-family: 'Segoe UI', Arial, sans-serif; color: #111; line-height: 1.48; font-size: 9.8pt; margin: 0; }}
  .pb {{ page-break-before: always; }}
  h1 {{ font-size: 19pt; border-bottom: 2.5px solid #000; padding-bottom: 6px; margin: 0 0 8px 0; letter-spacing: -0.2px; }}
  h2 {{ font-size: 13pt; border-bottom: 1.2px solid #222; padding-bottom: 3px; margin: 14px 0 8px 0; text-transform: uppercase; letter-spacing: 0.4px; }}
  h3 {{ font-size: 10.8pt; margin: 10px 0 4px 0; color: #000; }}
  p {{ margin: 4px 0 7px 0; }}
  table {{ width: 100%; border-collapse: collapse; margin: 8px 0 12px 0; font-size: 9pt; }}
  th, td {{ border: 1px solid #333; padding: 5.5px 7px; text-align: left; vertical-align: top; }}
  th {{ background: #ECECEC; font-weight: 700; }}
  ul, ol {{ margin: 4px 0 10px 18px; padding: 0; }}
  li {{ margin-bottom: 3.5px; }}
  .box {{ border: 1.5px solid #111; padding: 10px 12px; margin: 10px 0; background: #F9F9F9; }}
  .art-block {{ border-left: 3px solid #111; padding: 4px 0 4px 10px; margin: 7px 0; page-break-inside: avoid; }}
  .art-head {{ font-weight: 700; font-size: 9.8pt; }}
  .tag {{ font-weight: 400; color: #444; font-size: 8.8pt; }}
  .flow-grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 8px; margin: 10px 0; }}
  .flow-card {{ border: 1.2px solid #222; padding: 8px 10px; background: #FAFAFA; }}
  .muted {{ color: #444; font-size: 8.8pt; }}
</style>
</head>
<body>

  <!-- PAGE 1: COVER & EXECUTIVE OVERVIEW -->
  <h1>PROJECT GOLDEN STAR — COMPLETE MASTER REPORT (v2)</h1>
  <p><strong>Unified Media Brand:</strong> Bharat Lens (<strong>bharatlenshq.com</strong> | <strong>@BharatLens_HQ</strong>) &nbsp;|&nbsp; <strong>Edition:</strong> 25 Dec 2026</p>
  <p><strong>Sovereign Administrative Authority:</strong> Umang Kumar (Human) &nbsp;|&nbsp; <strong>Assistant Administrative Authority:</strong> Antigravity AI</p>

  <div class="box">
    <strong>EXECUTIVE PURPOSE OF THIS MASTER DOCUMENT</strong><br/>
    This permanent A4 keepsake consolidates the complete operational architecture, 5-Platform directory, custom website &amp; Cloudflare email infrastructure, Zero-Click Automated Publishing Engine, 31-Article Digital Constitution, 14-Step Workflow Order, Quality Blacklist Engineering Standards, and live Score Progression Register of <strong>Project Golden Star</strong>. Designed to ensure 100% continuity across chats, devices, and future expansion with zero raw credential exposure.
  </div>

  <h2>1. Brand Identity, Ownership &amp; Financial Mandates</h2>
  <table>
    <tr><th style="width:28%;">Parameter</th><th>Verified Official Detail</th></tr>
    <tr><td>Project Codename</td><td><strong>Project Golden Star</strong> (Multi-Platform Autonomous Media &amp; Knowledge Engine)</td></tr>
    <tr><td>Public Media Brand</td><td><strong>Bharat Lens</strong> — Independent Data, Space, Defense, Economy &amp; Geopolitics Brand</td></tr>
    <tr><td>Sovereign Legal Owner</td><td><strong>Umang Kumar</strong> (Final authority over domain, DNS, monetization, legal &amp; rules)</td></tr>
    <tr><td>Active Combined Platform (5)</td><td>1) YouTube &nbsp; 2) X (Twitter) &nbsp; 3) Instagram &nbsp; 4) Facebook Page &nbsp; 5) Official Website (bharatlenshq.com)</td></tr>
    <tr><td>Year-1 Capital Recovery Mandate</td><td><strong>₹15,000 Break-Even Benchmark</strong> (₹12,000 AI + ₹1,081 Domain + ₹2,000 Misc) — Tracked across all 5 platforms (Art. 4 &amp; 29)</td></tr>
    <tr><td>6-Month Corporate Trigger</td><td>At <strong>₹5,000+/month</strong> combined revenue within 6 months → Execute Govt. of India <strong>MSME/Udyam Registration (₹0)</strong> + <strong>Trademark &amp; Logo Claim</strong> (Class 41/35) under Umang Kumar</td></tr>
    <tr><td>Copyright &amp; Legal Protection</td><td><strong>Article 30:</strong> © 2026 Bharat Lens HQ (bharatlenshq.com). Protected under Indian Copyright Act, 1957 &amp; DMCA</td></tr>
    <tr><td>Cybersecurity Standard</td><td><strong>Article 31:</strong> Zero master-email exposure in public HTML/bios; 100% departmental aliases; gitignored <code>.secrets/</code></td></tr>
  </table>

  <h2>2. Live Management Portals (4 Standalone Light-Theme PWAs)</h2>
  <table>
    <tr><th>Portal Name</th><th>Hosting / Access</th><th>Primary Role</th></tr>
    <tr><td><strong>Master Command Hub</strong></td><td>GitHub Pages (Uniweb8/project-golden-star)</td><td>Central launcher, Permanent Score Register, Daily Register &amp; PDF exports</td></tr>
    <tr><td><strong>Progress Report Action Portal</strong></td><td>GitHub Pages + Firebase Spark</td><td>Live analytics reports, Digital Constitution editor &amp; 14-Step Workflow viewer</td></tr>
    <tr><td><strong>Administrative Portal</strong></td><td>GitHub Pages + Firebase Spark</td><td>Strategic approvals, GRAP alerts, History Logger &amp; governance logs</td></tr>
    <tr><td><strong>Local Review Portal</strong></td><td>Localhost (127.0.0.1:8765)</td><td>Pre-launch asset review (auto-synced under Art. 24 &amp; Art. 25 Full-Auto Mode)</td></tr>
  </table>

  <!-- PAGE 2: OFFICIAL WEBSITE, CLOUDFLARE & EMAILS -->
  <div class="pb"></div>
  <h1>SECTION 2: OFFICIAL WEBSITE &amp; CLOUDFLARE INFRASTRUCTURE</h1>
  <h2>2.1 Domain, Hosting, CDN &amp; SSL Security (₹0/Year Hosting)</h2>
  <table>
    <tr><th style="width:30%;">Infrastructure Layer</th><th>Exact Verified Configuration</th></tr>
    <tr><td>Official Public Website</td><td><strong>https://bharatlenshq.com</strong> (www.bharatlenshq.com)</td></tr>
    <tr><td>Domain Registrar</td><td>Hostinger India (hpanel.hostinger.com) — Registered 24 Dec 2026, Expires 24 Dec 2027</td></tr>
    <tr><td>Cost &amp; Billing Safety</td><td>Paid ₹1,081.40 (1-yr incl. GST) | <strong>Auto-Renewal = OFF</strong> | Free WHOIS Privacy = ON</td></tr>
    <tr><td>Source Code Repository</td><td><code>https://github.com/Uniweb8/bharatlens-web</code> (Local: <code>scratch/BharatLens-Web</code>)</td></tr>
    <tr><td>Global CDN &amp; DDoS Shield</td><td><strong>Cloudflare Free Plan ($0/month)</strong> — Unlimited Bandwidth, DDoS Mitigation, Active Zone</td></tr>
    <tr><td>Cloudflare Nameservers</td><td><code>carlane.ns.cloudflare.com</code> &nbsp;|&nbsp; <code>ruben.ns.cloudflare.com</code></td></tr>
    <tr><td>Origin DNS Records (Proxied)</td><td>4 × A (@): <code>185.199.108.153</code>, <code>109.153</code>, <code>110.153</code>, <code>111.153</code> | CNAME (www): <code>uniweb8.github.io</code></td></tr>
    <tr><td>HTTPS / SSL Configuration</td><td>Universal Edge SSL (<code>*.bharatlenshq.com</code>) Active | Mode: Flexible | Always Use HTTPS: ON | Auto Rewrites: ON</td></tr>
    <tr><td>Administrative Authority Admin Panel</td><td><strong>https://bharatlenshq.com/admin/</strong> — Client-side SHA-256 lock (zero hardcoded secrets in code)</td></tr>
    <tr><td>SEO &amp; AdSense Readiness</td><td><code>/sitemap.xml</code>, <code>/robots.txt</code>, JSON-LD <code>NewsMediaOrganization</code>, About, Editorial Policy, Privacy, Copyright &amp; Contact Us</td></tr>
  </table>

  <h2>2.2 Official Departmental Email System (₹0 Forever — Works in Gmail)</h2>
  <p>Powered by <strong>Cloudflare Email Routing (Enabled &amp; Locked)</strong> with Cloudflare MX (<code>route1/2/3.mx.cloudflare.net</code>), SPF, and DKIM authentication. All emails deliver silently to the Administrative Authority's private Gmail inbox while hiding the master login email from hackers and spammers (Article 31):</p>
  <table>
    <tr><th>Departmental Email Address</th><th>Department / Purpose</th><th>Status</th></tr>
    <tr><td><strong>contact@bharatlenshq.com</strong></td><td>General Reader Queries, Editorial Desk, Topic Suggestions &amp; Corrections</td><td><strong>Active &amp; Verified</strong></td></tr>
    <tr><td><strong>partnerships@bharatlenshq.com</strong></td><td>Brand Promotions, Sponsorships, EdTech Collaborations &amp; Media Inquiries</td><td><strong>Active &amp; Verified</strong></td></tr>
    <tr><td><strong>legal@bharatlenshq.com</strong></td><td>Copyright Claims, DMCA Takedowns, Licensing &amp; Regulatory Notices</td><td><strong>Active &amp; Verified</strong></td></tr>
  </table>

  <h2>2.3 Website Content &amp; Feature Architecture (Live v1)</h2>
  <ul>
    <li><strong>Hero Documentary Feature:</strong> Full-bleed dark editorial showcase with 4 live KPI cards and direct reader link.</li>
    <li><strong>8 Deep-Dive Bilingual Reports Live:</strong> BrahMos-2 Mach 8, AMCA 5th-Gen Stealth, Gaganyaan Parts 1–4, India Mega Trade Deals, UNSC 9th Bid — each with 16:9 documentary covers (56–123 KB Web-optimized), primary ISRO/DRDO/PIB citations, YouTube Short link, and Live Reader Debate Poll.</li>
    <li><strong>Series Hubs &amp; Discovery:</strong> Instant filtering by Series (<em>Gaganyaan 4-Part</em>, <em>India Power 2-Part</em>, <em>Economy</em>, <em>Geopolitics</em>), real-time search bar, Golden Reading Progress Bar, Breaking Ticker, and 1-Click WhatsApp/X share buttons.</li>
    <li><strong>Mandatory Daily Quota (Article 28 &amp; 29):</strong> <strong>2 deep-dive analytical articles per loop × 5 loops/day = 10 deep-dive articles/day</strong> combining Wikipedia-grade structured depth with <em>The Hindu</em>-style editorial rigor (auto-published via <code>scripts/website_publish_helper.py</code>).</li>
  </ul>

  <!-- PAGE 3: ALL 5 COMBINED PLATFORMS DIRECTORY -->
  <div class="pb"></div>
  <h1>SECTION 3: COMPLETE 5-PLATFORM DIRECTORY &amp; SEO TAGS</h1>
  <table>
    <tr><th>Platform</th><th>Handle / Name</th><th>Verified Account / Channel ID</th><th>Official URL &amp; Format</th></tr>
    <tr>
      <td><strong>1. YouTube</strong></td>
      <td>Bharat Lens<br/><code>@BharatLens_HQ</code></td>
      <td>Channel ID:<br/><code>UCWS6E9LTivyIf6Zz8FM8BaQ</code></td>
      <td><code>https://www.youtube.com/@BharatLens_HQ</code><br/>60fps 9:16 Shorts (15 Mbps, -14 LUFS) + Long Docs; <strong>Advanced Features ENABLED</strong></td>
    </tr>
    <tr>
      <td><strong>2. X (Twitter)</strong></td>
      <td>Bharat Lens<br/><code>@BharatLens_HQ</code></td>
      <td>Buffer Channel ID:<br/><code>6b2c9a8301be4a856cd673d4</code></td>
      <td><code>https://x.com/BharatLens_HQ</code><br/>0-Hashtag 5-Tweet Authority Threads + Pinned Flagship Thread (37+ posts live)</td>
    </tr>
    <tr>
      <td><strong>3. Instagram</strong></td>
      <td>Bharat Lens<br/><code>@bharatlens_hq</code></td>
      <td>IG Business ID:<br/><code>17841437524717606</code></td>
      <td><code>https://www.instagram.com/bharatlens_hq/</code><br/>Creator Account linked to FB Page; 30fps Native Reels + 4:5 Infographics (4 hashtags)</td>
    </tr>
    <tr>
      <td><strong>4. Facebook Page</strong></td>
      <td>Bharat Lens<br/>(Education)</td>
      <td>FB Page ID:<br/><code>1610254515493620</code><br/>Business: <code>1174763395406945</code></td>
      <td><code>https://www.facebook.com/profile.php?id=61598009308530</code><br/>Separate Native Reels (00:00 Yellow Mute-Friendly Banner + 18% larger font) + 4:5 Infographics</td>
    </tr>
    <tr>
      <td><strong>5. Official Website</strong></td>
      <td>Bharat Lens HQ<br/><code>bharatlenshq.com</code></td>
      <td>GitHub Repo:<br/><code>Uniweb8/bharatlens-web</code></td>
      <td><code>https://bharatlenshq.com</code> &amp; <code>/admin/</code><br/>2 Deep-Dive Articles/Loop (10/Day across 5 Loops), Series Hubs, Polls, Google Discover &amp; AdSense</td>
    </tr>
  </table>

  <h2>3.1 Master SEO Tags, Hashtags &amp; Category Locking</h2>
  <table>
    <tr><th>Platform</th><th>Category / Language</th><th>Approved High-Reach Tags / Hashtag Policy</th></tr>
    <tr><td><strong>YouTube Shorts</strong></td><td>Category: <code>Education</code> (27)<br/>Language: <code>Hindi</code> (hi)</td><td>Title ≤ 60 chars with <code>#shorts</code> + 1 niche tag. Description: 4 hashtags max (<code>#shorts #isro #drdo #gaganyaan</code>). Studio Tags: 8–10 focused bilingual phrases (<code>ISRO latest news Hindi, Bharat Lens, India defense news Hindi</code>).</td></tr>
    <tr><td><strong>Instagram Reels</strong></td><td>Creator — Education / Media</td><td>3–5 hyper-relevant hashtags at bottom of bulleted SEO caption (<code>#ISRO #Gaganyaan #DRDO #BharatLens</code>). Never use 15–30 spam tags.</td></tr>
    <tr><td><strong>Facebook Reels</strong></td><td>Page — Education</td><td>Separate native upload (never crosspost IG); Hindi debate question in caption + 4 clean hashtags.</td></tr>
    <tr><td><strong>X (Twitter)</strong></td><td>Geopolitics &amp; Science</td><td><strong>STRICTLY 0 HASHTAGS</strong> inside threads (avoids X algorithmic spam suppression); natural keywords + numbered <code>(1/5)</code> thread hooks.</td></tr>
    <tr><td><strong>Website (SEO)</strong></td><td>Bilingual (EN + HI)</td><td>JSON-LD <code>NewsMediaOrganization</code>, canonical URLs, OpenGraph 16:9 covers, XML Sitemap + Google Search Console indexing.</td></tr>
  </table>

  <!-- PAGE 4: ZERO-CLICK AUTOMATION ENGINE -->
  <div class="pb"></div>
  <h1>SECTION 4: ZERO-CLICK AUTOMATED PUBLISHING ENGINE</h1>
  <p>To eliminate repetitive browser upload prompts and enable 100% unattended Full-Auto execution (Article 25), Project Golden Star operates a custom Python-based Zero-Click Publishing Engine powered exclusively by <strong>100% FREE Official APIs</strong>:</p>

  <h2>4.1 How the End-to-End Automated Engine Works</h2>
  <div class="flow-grid">
    <div class="flow-card">
      <strong>Stage A — Voice &amp; Studio Audio Engine</strong><br/>
      <code>build_voice_*.py</code> + <code>audio_pro_engine.py</code>: Line-by-line dynamic rate/pitch prosody (<code>hi-IN-SwaraNeural</code>), mandatory Phonetic Pre-Processor (Display ≠ Spoken), FFmpeg Studio Warmth EQ (180Hz +2.5dB, 350Hz -2.5dB, 3800Hz +3dB), Compressor, -14 LUFS loudness, 114 BPM rhythmic BGM (-21dB) with sidechain ducking, and silky micro-SFX (whoosh, servo, tick, boom).
    </div>
    <div class="flow-card">
      <strong>Stage B — Zero-Glitch 6-Shot Video Renderer</strong><br/>
      <code>render_*_videos.py</code> (Playwright + FFmpeg): Renders 3 separate platform-native MP4s from one modular HTML5 template — 6 distinct 9:16 B-Roll shots rotating every 4–5s with Ken Burns zoom (1.00→1.08), continuous zero-gap scene boundaries, borderless kinetic captions (<code>gap: 0.32em</code>), YT 60fps 15Mbps + IG 30fps + FB 30fps Mute-Banner.
    </div>
    <div class="flow-card">
      <strong>Stage C — Zero-Click Multi-Platform APIs</strong><br/>
      • <strong>YouTube:</strong> <code>scripts/youtube_auto_upload.py</code> (YouTube Data API v3, 10,000 free units/day = 6 uploads/day).<br/>
      • <strong>FB &amp; IG:</strong> <code>scripts/meta_auto_upload.py</code> (Meta Graph API v21.0, App ID <code>1171844959146635</code>; binary resumable upload for FB Reels, IG Reels &amp; 4:5 Infographics).<br/>
      • <strong>Website:</strong> Auto-updates <code>articles.json</code> &amp; pushes to GitHub → Cloudflare CDN live in 30s!
    </div>
    <div class="flow-card">
      <strong>Stage D — Security &amp; Post-Loop SSD/RAM Hygiene</strong><br/>
      All OAuth tokens &amp; client secrets live strictly inside local gitignored <code>.secrets/</code> (verified 0 files tracked in Git). After Step 14 of every loop, automated cleanup removes heavy already-uploaded <code>.mp4</code>/<code>.wav</code> temp files and pip caches while preserving <code>private_keepsake/</code>, <code>.secrets/</code>, scripts &amp; portals.
    </div>
  </div>

  <h2>4.2 Exact Zero-Click CLI Commands (For Continuity Across Any New Chat)</h2>
  <table>
    <tr><th>Target Action</th><th>Exact Verified Command (Run from Project-Golden-Star root)</th></tr>
    <tr><td>Verify YouTube Auth</td><td><code>python scripts/youtube_auto_upload.py --auth-only</code></td></tr>
    <tr><td>Upload YouTube Short</td><td><code>python scripts/youtube_auto_upload.py --file &lt;mp4&gt; --title "..." --desc-file &lt;txt&gt; --tags "..." --category 27 --lang hi --privacy public</code></td></tr>
    <tr><td>Verify Meta API</td><td><code>python scripts/meta_auto_upload.py --verify</code></td></tr>
    <tr><td>Publish FB Native Reel</td><td><code>python scripts/meta_auto_upload.py --fb-reel &lt;mp4&gt; --caption-file &lt;txt&gt;</code></td></tr>
    <tr><td>Publish IG Native Reel</td><td><code>python scripts/meta_auto_upload.py --ig-reel-file &lt;mp4&gt; --caption-file &lt;txt&gt;</code> (run sequentially after FB Reel)</td></tr>
    <tr><td>Publish FB 4:5 Infographic</td><td><code>python scripts/meta_auto_upload.py --fb-photo &lt;png&gt; --caption-file &lt;txt&gt;</code></td></tr>
  </table>

  <!-- PAGE 5: PERFORMANCE, SCORE REGISTER & PUBLISHED CYCLES -->
  <div class="pb"></div>
  <h1>SECTION 5: SCORE PROGRESSION &amp; LIVE PUBLISHED REGISTER</h1>
  <h2>5.1 Permanent Administrative Authority Score Register (6 Consecutive Upward Gains)</h2>
  <table>
    <tr><th>Date</th><th>Cycle</th><th>Combined Score</th><th>Trend</th><th>Key Audit &amp; Upgrade Remarks</th></tr>
    {score_rows}
  </table>

  <h2>5.2 Live Multi-Platform Delivery Log (8/8 Cycles — 0 Copyright Claims)</h2>
  <table>
    <tr><th>Date</th><th>Platform / Loop</th><th>Published Asset Title</th><th>Status</th></tr>
    {daily_rows}
  </table>

  <!-- PAGES 6-9: COMPLETE 31-ARTICLE DIGITAL CONSTITUTION -->
  <div class="pb"></div>
  <h1>SECTION 6: DIGITAL CONSTITUTION (ARTICLES 1 TO 31)</h1>
  <p class="muted">Complete codified Rule Book of Project Golden Star (synced with <code>RULE_BOOK.md</code> &amp; Progress Report Action Portal). All final sovereign powers remain with the Administrative Authority (Umang Kumar).</p>
  {articles_rows}

  <!-- PAGES 10-11: 14-STEP WORKFLOW ORDER -->
  <div class="pb"></div>
  <h1>SECTION 7: 14-STEP WORKFLOW ORDER &amp; EXECUTION FLOWCHART</h1>
  <div class="box">
    <strong>MASTER FLOW:</strong> [1. Rule Book &amp; Sync] → [2. Handoff] → [3. Backup &amp; Analytics] → [3.05 First Order (Manual / Art. 25 Full-Auto)] → [3.1 Multi-Agent Production] → [3.2 Hanger] → [3.3 Audio/Visual Audit] → [3.4 Legal &amp; Map Check] → [3.45 Portals] → [6–7 Review / Auto-Approve] → [8–9 Secretariat Polish] → [10. Finished Good] → [11–12 Zero-Click Multi-Platform Launch (5 Platforms)] → [13. Everything Checkup + Zero Self-Viewing] → [14. Portal Confirmation + GitHub Sync + SSD/RAM Cleanup]
  </div>
  <table>
    <tr><th style="width:12%;">Step</th><th style="width:18%;">Phase</th><th style="width:24%;">Title</th><th>Standard Operating Procedure</th></tr>
    {wf_rows}
  </table>

  <!-- PAGE 12: QUALITY BLACKLIST & DAY 3 ROADMAP -->
  <div class="pb"></div>
  <h1>SECTION 8: QUALITY BLACKLIST (SEC. 1–9) &amp; GROWTH ROADMAP</h1>
  <h2>8.1 Mandatory Forensic Quality Standards (Article 26 Zero-Repeat Mandate)</h2>
  <table>
    <tr><th style="width:24%;">Domain</th><th>Mandatory Non-Negotiable Rule</th></tr>
    <tr><td><strong>Audio Engineering</strong></td><td>-14 LUFS / -1.0 dBTP; Studio Warmth EQ (180Hz +2.5dB, 350Hz -2.5dB, 3800Hz +3dB); 114 BPM rhythmic BGM (-21dB) with sidechain ducking; silky micro-SFX (zero harsh white-noise friction); mandatory Step 3.3 listening audit before video render.</td></tr>
    <tr><td><strong>Phonetic Pre-Processor</strong></td><td>Always separate Display Text from Spoken TTS Text (e.g. <code>G1 → जी-वन</code>, <code>AI → ए-आई</code>, <code>AMCA → ऐमका</code>, <code>Mach 8 → मैक आठ</code>); zero bookish Hindi (<code>व</code> → <code>और</code>).</td></tr>
    <tr><td><strong>Zero-Glitch Video</strong></td><td>Continuous scene boundaries (<code>scene[i].end = scene[i+1].start</code>), fallback <code>null</code> (NEVER <code>scenes[scenes.length-1]</code>); <code>gap: 0.32em</code> borderless kinetic captions (no yellow box); Universal Safe Zone (Top 220 / Bottom 520 / Right 180 / Left 60).</td></tr>
    <tr><td><strong>6-Shot B-Roll Hybrid</strong></td><td>Frame-1 (00:00) must show exact hero subject; rotate 6 distinct 9:16 documentary visuals every 3.5–5s with Ken Burns zoom (1.00→1.08); zero fact-visual contradiction; Survey of India map compliance only.</td></tr>
    <tr><td><strong>Platform Native Splits</strong></td><td>3 separate renders: YouTube 60fps 15Mbps (seamless loop + SVG Subscribe pill + Related Video + Studio Pinned Comment); IG 30fps (&lt;45 MB, 4 hashtags); FB 30fps (&lt;45 MB, 00:00 yellow Mute-Friendly banner + 18% larger font).</td></tr>
    <tr><td><strong>Zero Self-Viewing Trap</strong></td><td>NEVER leave published YouTube Shorts looping in PC browser tabs; park on <code>@BharatLens_HQ/shorts</code> grid and use YouTube Studio exclusively for analytics, Related Video linking, and Comment Pinning.</td></tr>
  </table>

  <h2>8.2 Strategic Scaling &amp; Monetization Roadmap (Day 3 Onward)</h2>
  <ol>
    <li><strong>Daily 5-Platform, 5-Loop Cadence:</strong> Execute up to <strong>5 Zero-Click loops/day</strong> across YouTube, X, Instagram, Facebook + auto-publish <strong>2 deep-dive articles/loop (10 articles/day)</strong> on <code>https://bharatlenshq.com</code> via <code>scripts/website_publish_helper.py</code>.</li>
    <li><strong>Google Search Console &amp; AdSense (Week 1–2):</strong> Submit <code>https://bharatlenshq.com/sitemap.xml</code> to Google Search Console; once 20–25 deep original articles are live, apply for <strong>Google AdSense</strong> under Legal Owner <strong>Umang Kumar</strong>.</li>
    <li><strong>Year-1 ₹15,000 Recovery &amp; 6-Month ₹5,000+/mo Trigger:</strong> Track monthly combined income in Progress Portal; upon hitting ₹5,000+/month within 6 months, trigger Govt. of India <strong>MSME/Udyam Registration</strong> + <strong>Official Trademark &amp; Logo Registration</strong>.</li>
  </ol>

  <div class="box" style="margin-top:16px;">
    <strong>OFFICIAL COPYRIGHT &amp; SECURITY FOOTER</strong><br/>
    © 2026 Bharat Lens HQ (<code>https://bharatlenshq.com</code>). All Rights Reserved. Protected under the Indian Copyright Act, 1957 &amp; DMCA. Official Contacts: <code>contact@bharatlenshq.com</code> | <code>partnerships@bharatlenshq.com</code> | <code>legal@bharatlenshq.com</code>. Private Master Keepsake — Zero raw credentials included.
  </div>

</body>
</html>"""

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    page.set_content(HTML, wait_until="networkidle")
    page.pdf(path=OUT_PDF, format="A4", print_background=True, display_header_footer=False)
    browser.close()

print(f"MASTER_REPORT_PDF_READY: {OUT_PDF} ({os.path.getsize(OUT_PDF)//1024} KB)")
