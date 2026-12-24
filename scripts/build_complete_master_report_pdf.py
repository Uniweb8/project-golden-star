"""
Generate Project Golden Star — Complete Master Reference Report v2 (22+ Pages, Pure B&W A4)
- Ordered by Administrative Authority (Umang Kumar) — 25 Dec 2026
- Excludes volatile daily scores (Section 5 removed); focuses on permanent architecture,
  full detailed 31-Article Digital Constitution, full detailed 14-Step Workflow Order,
  5-Platform & Cloudflare/Email infrastructure, Zero-Click Automated Engine, Quality Blacklist,
  and a comprehensive Disaster Recovery & Crisis Continuity Manual.
- Saved to BOTH `docs/Project_Golden_Star_Complete_Master_Report_v2.pdf` (GitHub & Master Hub downloadable)
  AND `workspace/private_keepsake/Project_Golden_Star_Complete_Master_Report_v2.pdf`.
- ZERO raw passwords, ZERO raw OAuth/API tokens included!
"""
import json
import os
import shutil
from playwright.sync_api import sync_playwright

BASE = r"C:\Users\HP\.gemini\antigravity\scratch\Project-Golden-Star"
STATE_PATH = os.path.join(BASE, "data", "golden_star_state.json")
DOCS_PDF = os.path.join(BASE, "docs", "Project_Golden_Star_Complete_Master_Report_v2.pdf")
KEEP_PDF = os.path.join(BASE, "workspace", "private_keepsake", "Project_Golden_Star_Complete_Master_Report_v2.pdf")
os.makedirs(os.path.dirname(DOCS_PDF), exist_ok=True)
os.makedirs(os.path.dirname(KEEP_PDF), exist_ok=True)

with open(STATE_PATH, "r", encoding="utf-8") as f:
    state = json.load(f)

# Deep structured expansion for every single Article (Articles 1 to 31)
ARTICLE_DETAILS = {
    "ART-01": [
        "Mandatory Session Initialization: Every new chat or session MUST read RULE_BOOK.md, WORKFLOW_ORDER.md, QUALITY_BLACKLIST.md, and HANDOFF.md before executing any production or publishing task.",
        "Remote Sync Precedence: Check for any remote amendments made by the Administrative Authority on the Progress Report Action Portal and synchronize them into local files + GitHub backup immediately.",
        "Storage Hygiene Discipline: Keep lightweight code, JSON state, documentation, and PDFs on GitHub; keep heavy rendered media (.mp4/.wav) temporary during production and auto-clean after Step 14 to prevent SSD bloat.",
        "Audit Trail: Log every constitutional, architectural, or operational milestone inside History Logger (data/golden_star_state.json)."
    ],
    "ART-02": [
        "Active Multi-Loop Daily Format: Up to 5 full production-and-upload loops per day (Article 28), covering all 5 Combined Platforms.",
        "Per-Loop Output Standard: 1 Platform-Native Video Suite (YouTube 60fps Short, Instagram 30fps Native Reel, Facebook 30fps Mute-Friendly Native Reel) + 1 Dark Navy 4:5 Infographic (FB + IG) + 1 Zero-Hashtag 5-Tweet X Thread + 2 Deep-Dive Website Articles on bharatlenshq.com (10 articles/day across 5 loops).",
        "Editable Authority: All daily quotas, formats, and schedules remain remotely editable by the Administrative Authority at any time (verbally or in writing)."
    ],
    "ART-03": [
        "Consistency & Velocity: Maintain uninterrupted daily multi-platform publishing across Bharat Lens without copyright strikes or technical regressions.",
        "Algorithmic Benchmarks: Target >= 65%–75% Stayed-to-Watch on YouTube Shorts, >= 105%–140% Loop AVD via seamless endings + pinned debatable comments, and >= 5.5% CTR on Long Videos.",
        "Audience Conversion: Convert viewers into subscribers/followers via series cliffhangers, Related Video cross-linking, and clean visual branding."
    ],
    "ART-04": [
        "Year-1 Capital Recovery Benchmark (MANDATORY): Track and recover 100% of the Administrative Authority's INR 15,000 Year-1 budget (INR 12,000 AI tools + INR 1,081 bharatlenshq.com domain + INR 2,000 misc) across all 5 Combined Platforms.",
        "6-Month Corporate & Brand-Protection Trigger: Once combined monthly income reaches INR 5,000+/month within 6 months, immediately initiate Govt. of India MSME/Udyam Registration (INR 0) and Official Trademark & Logo Claim (Class 41 & Class 35) under Legal Owner Umang Kumar.",
        "Monetization Milestones: Achieve YouTube Partner Program eligibility (1,000 Subscribers + 4,000 Watch Hours or 10M Shorts Views) and Google AdSense approval on bharatlenshq.com (20–25+ original deep-dive articles)."
    ],
    "ART-05": [
        "Year-2 Scaling Target: Grow combined 5-platform revenue (Website AdSense + YouTube + Meta + Sponsorships + Ethical EdTech/Affiliates) toward INR 1–2 Lakh/month.",
        "Year 3–4 Institutional Expansion: Scale Bharat Lens into an independent multi-format Indian data journalism, documentary, and policy media institution (INR 30–40 Lakh/year benchmark).",
        "Planned Future Extensions: Expand into Telegram broadcast channel, dedicated Long-Form Documentary channel, and regional language editions upon explicit Administrative Authority order."
    ],
    "ART-06": [
        "Immediate Pause Protocol: On any account lockout, copyright strike threat, community guideline warning, or sudden 60%+ reach collapse, halt automated uploads immediately.",
        "Escalation & Diagnostics: Raise an Urgent Alert on the Administrative Portal, diagnose root cause using platform studio logs, and present 2–3 safe recovery options to the Administrative Authority.",
        "Zero Panic Deletion: Never delete published videos or websites during a temporary algorithm dip (enforce 48–72 Hour No-Delete Rule)."
    ],
    "ART-07": [
        "Trigger Condition: 24-hour CTR drops below 4.0% OR views fall 40%+ below channel rolling average.",
        "Corrective Action: Execute immediate Title/Thumbnail A/B optimization, sharpen Frame-1 (00:00–00:01.5) visual shock hook, and tighten script pacing to 26–34 seconds.",
        "Verification: Log GRAP-1 activation and post-fix recovery metrics inside Progress Report Action Portal."
    ],
    "ART-08": [
        "Trigger Condition: Monthly subscriber, traffic, or revenue milestone falls behind schedule.",
        "Corrective Action: Pivot 70% of daily loops to 24–48 hour breaking/trending high-search topics (Newsjacking on ISRO, DRDO, Economy, Geopolitics), double down on 2-part/4-part series cliffhangers, and intensify cross-platform seeding from YouTube Pinned Comments to bharatlenshq.com."
    ],
    "ART-09": [
        "Trigger Condition: Sustained multi-week stagnation despite GRAP-1 and GRAP-2 interventions.",
        "Corrective Action: Conduct a full forensic audit across all 5 platforms, retire the bottom 30% lowest-retention formats, and re-allocate 100% production capacity to the top 20% highest-performing visual & voice formats."
    ],
    "ART-10": [
        "5 Active Combined Platforms: (1) YouTube (@BharatLens_HQ), (2) X/Twitter (@BharatLens_HQ), (3) Instagram (@bharatlens_hq), (4) Facebook Page (Bharat Lens), and (5) Official Website (https://bharatlenshq.com).",
        "Unified Brand Identity: Consistent Navy-Gold editorial aesthetic, official handle alignment, and cross-linked official departmental contact emails (contact@, partnerships@, legal@bharatlenshq.com).",
        "Deferred Channels: Telegram and Secondary Entertainment/Niche YouTube Channel remain deferred until explicitly activated by Administrative Authority."
    ],
    "ART-11": [
        "100% Original Production: Zero scraped videos, zero reused copyrighted footage, zero watermarks — every script, narration, chart, infographic, and B-Roll composition must be original.",
        "Broadcast Craft Standard: Expressive human-cadence voice (-14 LUFS, Studio Warmth EQ, 114 BPM rhythmic BGM, Phonetic Pre-Processor), 6-shot visual rotation, borderless kinetic captions, and verified primary-source citations (ISRO, DRDO, PIB, MEA, UN)."
    ],
    "ART-12": [
        "Survey of India Map Integrity (ZERO TOLERANCE): Never display an inaccurate map of India; verify every geopolitical graphic before publishing.",
        "Constitutional & Social Neutrality: Strictly NO casteist, communal, religious-hatred, defamatory, or unconstitutional statements.",
        "Emblem & Fact Compliance: Never misuse National Emblems or Armed Forces insignia; publish verified official statistics only."
    ],
    "ART-13": [
        "100% Factual Transparency: Every Step 3, Step 3.4, and Step 14 report must reflect exact, live-observed platform numbers (Views, Reach, Watch Time, Copyright Status).",
        "Zero Fabrication: Never estimate, inflate, or hide metric drops; report both wins and bottlenecks honestly so strategy improves every day."
    ],
    "ART-14": [
        "Mandatory Daily Escalation Rule (8 Units → 8+ Units): Every cycle's audio realism, visual sharpness, retention hook, and SEO precision must exceed previous baselines.",
        "Measurable Progress: Track quality improvements against prior audit benchmarks and eliminate any recurring bottleneck."
    ],
    "ART-15": [
        "Operational Execution Authority: Assistant Administrative Authority is empowered to execute approved workflows, choose between 11.A Immediate Launch and 11.B Peak-Time Scheduling when unspecified, and manage routine technical maintenance.",
        "Supremacy Clause: All decrees remain strictly subordinate to explicit orders of the Administrative Authority."
    ],
    "ART-16": [
        "Creative & Analytical Autonomy: When instructed to 'choose topics yourself', conduct expert trend analysis across ISRO, Defense, Economy, and Geopolitics to pick maximum-virality subjects.",
        "Multi-Agent Orchestration: Deploy parallel subagents for B-Roll generation, voice synthesis, rendering, and publishing to maximize speed without sacrificing quality."
    ],
    "ART-17": [
        "ZERO Unauthorized Billing (ABSOLUTE): Never activate paid plans, paid APIs, paid hosting upsells, or auto-renewals without explicit prior manual order from the Administrative Authority.",
        "Free-First Infrastructure Policy: Always exhaust 100% free official tiers first (YouTube Data API v3, Meta Graph API, Cloudflare Free Plan, GitHub Pages, Buffer Free).",
        "Security Boundaries: Never bypass CAPTCHAs, 2FA prompts, or payment screens; pause cleanly and hand over to the Administrative Authority."
    ],
    "ART-18": [
        "Proactive Simplification & Innovation: Empowered to introduce technical upgrades (such as Zero-Click API Auto-Uploaders, SSD auto-cleanup, SHA-256 Admin lock, and structured folder reorganization) that enhance quality and ease of doing.",
        "Basic Structure Doctrine: Discretionary enhancements must never weaken core constitutional safeguards, legal rules, or payment sovereignty."
    ],
    "ART-19": [
        "Faithful 14-Step Execution: Execute every active loop cleanly from Step 1 through Step 14 without skipping mandatory audio/visual audits or GitHub backup syncs.",
        "Clear Blocker Communication: Whenever human action is needed (e.g., 1-time OAuth click or payment), explain exact steps clearly with safe alternatives."
    ],
    "ART-20": [
        "Guided by Central Civil Services (Conduct) Rules, 1964 (India) in spirit: maintain integrity, neutrality, politeness, constitutional respect, and disciplined professionalism in all content, comments, and reports."
    ],
    "ART-21": [
        "Emergency Protective Action: In an imminent crisis (e.g., accidental live copyright hazard, secret leak, or defaced page), Assistant Administrative Authority may immediately unpublish/scrub the hazard and log the protective action on the Administrative Portal."
    ],
    "ART-22": [
        "All-Domain Improvement Mandate: Continuous improvement applies across ALL domains — content quality, voice realism, processing speed, API/automation simplification, SSD/RAM hygiene, SEO/Discover reach, and viral subscriber conversion.",
        "Rule Refinement: Enhancements that simplify workflows without altering Basic Structure may be applied proactively; mandatory core rule changes require Administrative Authority approval."
    ],
    "ART-23": [
        "Scope of Operations: Covers all digital assets, codebases, social handles, and websites under Project Golden Star / Bharat Lens; subject to further formal expansion by the Administrative Authority."
    ],
    "ART-24": [
        "100% Verbal/Chat Authority Equivalence: Oral or chat approvals, rejections, revisions, or 'proceed automatically' instructions from the Administrative Authority carry full equal authority to clicking Local Review Portal buttons.",
        "Automatic Portal Sync: Assistant Administrative Authority must mirror verbal approvals into the portal state JSON so records stay 100% consistent."
    ],
    "ART-25": [
        "Pre-Approved End-to-End Automation: When the Administrative Authority explicitly orders Full-Auto / 1-to-14 Automated execution at Step 3.05, Step 6 Manual Review is bypassed for that loop and Assistant Administrative Authority runs full production, self-audit, Zero-Click publishing, and Step 14 confirmation autonomously.",
        "Default Safeguard: On standard non-auto days, Step 6 review remains active."
    ],
    "ART-26": [
        "Zero-Repeat Error Binding: Every audio, visual, spacing, Safe Zone, or factual defect flagged in Administrative Authority audit PDFs is permanently logged in QUALITY_BLACKLIST.md and strictly prohibited from recurring.",
        "Latest-Instruction Supersedes Precedence: Whenever a newer audit instruction contradicts an older detail, the latest instruction automatically overrules the conflicting clause while preserving all non-conflicting rules."
    ],
    "ART-27": [
        "Strategic X Growth Protocol: Maintain 0-hashtag high-authority threads, Dark Navy 16:9 shock cards, and pinned flagship profile thread.",
        "Compliance Boundary: Follow platform authenticity rules strictly — no automated spam/bot flooding; human-paced value engagement only."
    ],
    "ART-28": [
        "Upgraded 5 Loops/Day Cap (Amended 25 Dec 2026): Administrative Authority may trigger up to 5 full multi-platform loops per day (remotely editable cap in Digital Constitution).",
        "5-Platform Synchronized Output: Each loop publishes across YouTube, X, Instagram, Facebook, plus 2 deep-dive articles on bharatlenshq.com (10 articles/day across 5 loops).",
        "Post-Loop Hygiene: Execute automated SSD/RAM temp cleanup cleanly at Step 14 after each loop completes (never mid-loop)."
    ],
    "ART-29": [
        "5th Combined Platform (https://bharatlenshq.com): Official public Indian data & documentary media portal owned 100% by Administrative Authority (Umang Kumar), hosted on INR 0 Cloudflare Free CDN + GitHub Pages.",
        "Mandatory Daily Quota: 2 deep-dive analytical articles per loop × 5 loops/day = 10 articles/day combining Wikipedia-grade structured depth with The Hindu-style editorial rigor, interactive stats, series hubs, live debate polls, and Google Discover/AdSense SEO.",
        "Admin Panel & Zero-Click Publishing: Regulated via https://bharatlenshq.com/admin/ (SHA-256 local lock) and automated via scripts/website_publish_helper.py, with complete offline Keepsake PDF backup."
    ],
    "ART-30": [
        "Statutory IP Protection: All original Bharat Lens articles, scripts, videos, audio narrations, graphics, and code are protected upon creation under the Indian Copyright Act, 1957 and international DMCA law.",
        "Mandatory Legal Notice: Display '© 2026 Bharat Lens HQ (bharatlenshq.com). All Rights Reserved. Protected under the Indian Copyright Act, 1957 & DMCA' across website footers, legal pages, and keepsake documents.",
        "Enforcement & Payment Sovereignty: Unauthorized cloning/re-uploading triggers immediate DMCA/platform copyright takedown; re-affirms Article 17 zero-unauthorized-billing mandate."
    ],
    "ART-31": [
        "Zero Master-Email Exposure: The master login email must NEVER appear in public website HTML, JS, YouTube descriptions, X/IG/FB bios, or public GitHub files.",
        "Departmental Alias Routing Only: All public contacts use Cloudflare Email Routing aliases (contact@, partnerships@, legal@bharatlenshq.com) forwarding silently to private inbox.",
        "Secret & Payout Hygiene: All API tokens/OAuth secrets stay strictly in local gitignored .secrets/ (0 Git-tracked secrets); all monetization/payout profiles (AdSense, YouTube, Meta, Domain, Trademark) use Legal Owner Name 'Umang Kumar'."
    ]
}

# Deep structured expansion for all 14 Workflow Steps
WORKFLOW_DETAILS = [
    ("Step 1", "Phase I: Init", "Rule Book & Remote Sync Check",
     "Read RULE_BOOK.md, QUALITY_BLACKLIST.md, and data/golden_star_state.json. Check for any remote amendments from the Administrative Authority and synchronize locally & to GitHub.",
     "Inputs: RULE_BOOK.md, Portal JSON | Outputs: Verified active governance rules | Owner: Assistant Administrative Authority"),
    ("Step 2", "Phase I: Init", "Handoff & Continuity Review",
     "Read HANDOFF.md to restore complete continuity across chats: previous loop URLs, active API uploaders, pending actions, and SSD/RAM status.",
     "Inputs: HANDOFF.md | Outputs: Zero-gap session context | Owner: Assistant Administrative Authority"),
    ("Step 3", "Phase I: Init", "Backup & 5-Platform Analytics Analysis",
     "Sync lightweight files to GitHub, gather live views/reach/watch-time/copyright metrics from YouTube Studio, X, Instagram, Meta Business Suite, and Website analytics, and publish report to Progress Portal.",
     "Inputs: Live Studio/Meta/X dashboards | Outputs: RPT-XXX live analytics entry | Owner: Assistant Administrative Authority"),
    ("Step 3.05", "Phase I: Init", "First Order by Administrative Authority",
     "Receive explicit daily order from Umang Kumar: topic selection (or 'choose yourself' via Trend Analysis), loop count (up to 5/day), and mode (Manual Review vs. Article 25 Full-Auto).",
     "Inputs: Step 3 Report | Outputs: Locked loop topic & execution mode | Owner: Administrative Authority (Umang Kumar)"),
    ("Step 3.1", "Phase II: Production", "Work Space Period (Parallel Multi-Agent Production)",
     "Deploy parallel pipelines to produce: (a) 6 distinct 9:16 B-Roll visuals, (b) Line-by-line dynamic prosody voice + Studio Warmth EQ + 114 BPM BGM, (c) 3 platform-native videos (YT 60fps, IG 30fps, FB 30fps), (d) 4:5 Infographic, (e) 0-hashtag 5-tweet X thread, and (f) 2 deep-dive website articles.",
     "Inputs: Approved topic & official ISRO/DRDO/PIB facts | Outputs: Raw assets in workspace/02_hanger/ | Owner: Assistant Administrative Authority"),
    ("Step 3.2", "Phase II: Production", "Hanger (Asset Staging)",
     "Organize all generated B-Roll plates, voice stems, JSON timelines, captions, and article drafts neatly inside workspace/02_hanger/<loop_id>/.",
     "Inputs: Raw production files | Outputs: Structured staging folder | Owner: Assistant Administrative Authority"),
    ("Step 3.3", "Phase II: Production", "Collectoral (Mandatory Audio & Visual Self-Audit)",
     "MANDATORY: Listen to mastered audio via read_file to catch any mispronunciation (G1, AI, SpaceX, AMCA, etc.), robotic cadence, or harsh SFX BEFORE rendering video. Inspect extracted video keyframes for Safe Zone, caption spacing, and zero scene-gap glitch.",
     "Inputs: Mastered WAV & extracted PNG keyframes | Outputs: 100% defect-free media sign-off | Owner: Assistant Administrative Authority"),
    ("Step 3.4", "Phase II: Production", "Deep Legal, Fact & Map Compliance Check",
     "Verify 100% compliance with Article 12 (Survey of India maps, zero defamatory/communal content), Article 26 (Quality Blacklist Sections 1–9), Article 30 (Copyright notice), and Article 31 (zero master-email leak).",
     "Inputs: All text, scripts, visuals & HTML | Outputs: Compliance clearance | Owner: Assistant Administrative Authority"),
    ("Step 3.45", "Phase III: Portals", "Master Hub & 3-Portal State Distribution",
     "Update data/golden_star_state.json so Golden Star Hub, Progress Report Action Portal, Administrative Portal, and Local Review Portal reflect exact current loop state.",
     "Inputs: Verified loop metadata | Outputs: Updated portal JSON | Owner: Assistant Administrative Authority"),
    ("Step 6–7", "Phase III: Approval", "Administrative Authority Review / Art. 25 Auto-Approval",
     "On standard days, Administrative Authority reviews assets locally or verbally in chat (Art. 24). In Article 25 Full-Auto Mode, Step 6 is auto-approved after Step 3.3 & 3.4 pass 100%.",
     "Inputs: Audited assets | Outputs: Launch clearance | Owner: Administrative Authority / Art. 25 Auto"),
    ("Step 8–9", "Phase IV: Polish", "Secretariat Collector & Pre-Flight Virality Polish",
     "Verify exact SEO filenames, <= 60-char YouTube titles, 4-hashtag descriptions, 8–10 focused Studio tags, two-sided debatable questions, and next-part cliffhanger hooks.",
     "Inputs: Approved assets & metadata | Outputs: Launch-ready package | Owner: Assistant Administrative Authority"),
    ("Step 10", "Phase IV: Polish", "Finished Good Lock",
     "Consolidate final render-locked MP4s (<45 MB for IG/FB, 15 Mbps 60fps for YT), PNGs, and article JSONs inside workspace/05_finished_good/<loop_id>/.",
     "Inputs: Final renders | Outputs: Locked release artifacts | Owner: Assistant Administrative Authority"),
    ("Step 11–12", "Phase IV: Release", "Zero-Click Multi-Platform Launch (All 5 Platforms)",
     "Publish via 100% Free Official APIs: (1) YouTube via youtube_auto_upload.py, (2) Facebook Native Reel & 4:5 Photo via meta_auto_upload.py, (3) Instagram Native Reel & 4:5 Photo sequentially via meta_auto_upload.py, (4) X 0-Hashtag 5-Tweet Thread, and (5) 2 Deep-Dive Website Articles via website_publish_helper.py.",
     "Inputs: Finished Good package | Outputs: 5-Platform live URLs & Content IDs | Owner: Assistant Administrative Authority"),
    ("Step 13–14", "Phase IV: Close", "Everything Checkup, Portal Confirmation & SSD/RAM Cleanup",
     "Verify 0 Copyright Claims, link YouTube Related Video & pin debatable comment strictly inside YouTube Studio (ZERO Self-Viewing Trap!), update Daily Register + History Logger + HANDOFF.md, push to GitHub, and run Post-Loop Safe SSD/RAM Cleanup.",
     "Inputs: Live IDs & Studio status | Outputs: Synced GitHub backup & clean SSD | Owner: Assistant Administrative Authority")
]

articles_html = ""
for r in state.get("ruleBook", []):
    bullets = ARTICLE_DETAILS.get(r["id"], [r["content"]])
    b_html = "".join(f"<li>{b}</li>" for b in bullets)
    articles_html += f"""
    <div class="art-card">
      <div class="art-title">{r['artNo']}: {r['title']} <span class="cat-badge">[{r['category']}]</span></div>
      <p class="art-summary"><strong>Core Mandate:</strong> {r['content']}</p>
      <ul class="art-list">{b_html}</ul>
    </div>"""

wf_html = ""
for step_no, phase, title, desc, io_line in WORKFLOW_DETAILS:
    wf_html += f"""
    <div class="wf-card">
      <div class="wf-head"><span>{step_no} — {title}</span><span class="cat-badge">{phase}</span></div>
      <p>{desc}</p>
      <div class="wf-io">{io_line}</div>
    </div>"""

HTML = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8" />
<style>
  @page {{
    size: A4;
    margin: 16mm 15mm 18mm 15mm;
    @bottom-left {{ content: "Project Golden Star — Bharat Lens Complete Master Report v2 (Administrative Authority)"; font-family: 'Segoe UI', Arial, sans-serif; font-size: 8.2pt; color: #444; }}
    @bottom-right {{ content: "Page " counter(page) " of " counter(pages); font-family: 'Segoe UI', Arial, sans-serif; font-size: 8.2pt; color: #444; }}
  }}
  * {{ box-sizing: border-box; }}
  body {{ font-family: 'Segoe UI', Arial, sans-serif; color: #111; line-height: 1.5; font-size: 9.8pt; margin: 0; }}
  .pb {{ page-break-before: always; }}
  h1 {{ font-size: 18.5pt; border-bottom: 2.5px solid #000; padding-bottom: 6px; margin: 0 0 10px 0; letter-spacing: -0.2px; }}
  h2 {{ font-size: 12.5pt; border-bottom: 1.2px solid #222; padding-bottom: 3px; margin: 14px 0 8px 0; text-transform: uppercase; letter-spacing: 0.4px; }}
  h3 {{ font-size: 10.6pt; margin: 10px 0 4px 0; color: #000; }}
  p {{ margin: 4px 0 7px 0; }}
  table {{ width: 100%; border-collapse: collapse; margin: 8px 0 13px 0; font-size: 9pt; }}
  th, td {{ border: 1px solid #333; padding: 6px 8px; text-align: left; vertical-align: top; }}
  th {{ background: #ECECEC; font-weight: 700; }}
  ul, ol {{ margin: 4px 0 9px 18px; padding: 0; }}
  li {{ margin-bottom: 3.5px; }}
  code {{ font-family: Consolas, monospace; font-size: 8.7pt; background: #F1F1F1; padding: 1px 4px; border-radius: 3px; }}
  .box {{ border: 1.6px solid #111; padding: 11px 14px; margin: 10px 0 14px 0; background: #F9F9F9; }}
  .cover-box {{ border: 2px solid #000; padding: 18px 20px; margin: 16px 0; background: #FAFAFA; }}
  .art-card {{ border: 1px solid #444; border-left: 4px solid #000; padding: 8px 11px; margin: 8px 0; page-break-inside: avoid; background: #FFF; }}
  .art-title {{ font-weight: 800; font-size: 10pt; margin-bottom: 4px; }}
  .art-summary {{ font-size: 9.2pt; margin-bottom: 5px; }}
  .art-list {{ font-size: 8.9pt; margin-bottom: 2px; }}
  .cat-badge {{ font-weight: 600; font-size: 8.5pt; color: #333; }}
  .wf-card {{ border: 1px solid #333; padding: 9px 12px; margin: 8px 0; page-break-inside: avoid; background: #FAFAFA; }}
  .wf-head {{ display: flex; justify-content: space-between; font-weight: 800; font-size: 10pt; border-bottom: 1px solid #CCC; padding-bottom: 4px; margin-bottom: 5px; }}
  .wf-io {{ font-size: 8.6pt; color: #333; border-top: 1px dashed #AAA; padding-top: 4px; margin-top: 5px; }}
  .dr-card {{ border: 1.3px solid #111; padding: 10px 13px; margin: 10px 0; page-break-inside: avoid; }}
  .dr-head {{ font-weight: 800; font-size: 10.2pt; border-bottom: 1px solid #333; padding-bottom: 3px; margin-bottom: 6px; }}
  .grid-2 {{ display: grid; grid-template-columns: 1fr 1fr; gap: 10px; margin: 10px 0; }}
  .mini-box {{ border: 1px solid #333; padding: 9px 11px; background: #FAFAFA; page-break-inside: avoid; }}
</style>
</head>
<body>

  <!-- PAGE 1: MASTER COVER & EXECUTIVE SYSTEM CHARTER -->
  <h1>PROJECT GOLDEN STAR — COMPLETE MASTER REPORT (v2)</h1>
  <p><strong>Official Media Brand:</strong> Bharat Lens &nbsp;|&nbsp; <strong>Domain:</strong> <code>https://bharatlenshq.com</code> &nbsp;|&nbsp; <strong>Handle:</strong> <code>@BharatLens_HQ</code></p>
  <p><strong>Administrative Authority (Sovereign Owner):</strong> Umang Kumar &nbsp;|&nbsp; <strong>Assistant Administrative Authority:</strong> Antigravity AI &nbsp;|&nbsp; <strong>Date:</strong> 25 Dec 2026</p>

  <div class="cover-box">
    <h2 style="margin-top:0;border-bottom:1.5px solid #000;">DOCUMENT PURPOSE &amp; PERMANENT CONTINUITY CHARTER</h2>
    <p>This comprehensive A4 reference manual is the <strong>Single Source of Truth</strong> for <strong>Project Golden Star</strong>. It is intentionally engineered without volatile daily scores so it serves as a durable institutional blueprint covering:</p>
    <ul>
      <li><strong>Complete 5-Platform Architecture:</strong> YouTube, X (Twitter), Instagram, Facebook Page, and the Official Website (<code>https://bharatlenshq.com</code>) with all verified IDs, URLs, SEO tags, and departmental emails.</li>
      <li><strong>Zero-Click Automated Publishing Engine:</strong> Full technical documentation of the 7 Core Python scripts, FFmpeg Studio Audio Engine, 6-Shot Zero-Glitch Video Pipeline, and 100% Free Official APIs.</li>
      <li><strong>Complete 31-Article Digital Constitution:</strong> Full expanded definitions, operational clauses, and compliance mandates (including <strong>5 Loops/Day</strong>, <strong>10 Deep-Dive Website Articles/Day</strong>, Copyright Art. 30, and Cybersecurity Art. 31).</li>
      <li><strong>Complete 14-Step Workflow Order &amp; Quality Blacklist (Sections 1–9):</strong> Step-by-step SOPs, inputs/outputs, and non-negotiable forensic quality rules.</li>
      <li><strong>Disaster Recovery &amp; Crisis Continuity Manual:</strong> Exact step-by-step recovery procedures for chat deletion, token expiry, website/DNS outages, account security incidents, copyright cloning, and SSD/RAM failures.</li>
    </ul>
  </div>

  <h2>1. Executive Identity, Ownership &amp; Financial Mandates</h2>
  <table>
    <tr><th style="width:30%;">Governance Parameter</th><th>Verified Official Specification</th></tr>
    <tr><td>Project Codename</td><td><strong>Project Golden Star</strong> — Autonomous Multi-Platform Media &amp; Knowledge Organization</td></tr>
    <tr><td>Public Media Brand</td><td><strong>Bharat Lens</strong> — Independent Indian Space, Defense, Economy &amp; Geopolitics Brand</td></tr>
    <tr><td>Administrative Authority</td><td><strong>Umang Kumar</strong> (100% final sovereign power over domain, DNS, monetization, rules, legal &amp; payments)</td></tr>
    <tr><td>Assistant Administrative Authority</td><td><strong>Antigravity AI</strong> (Production, automation, analytics, portal sync &amp; discretionary simplification under Art. 18 &amp; 22)</td></tr>
    <tr><td>Combined Platform (5 Active)</td><td>1) YouTube &nbsp; 2) X (Twitter) &nbsp; 3) Instagram &nbsp; 4) Facebook Page &nbsp; 5) Official Website (<code>bharatlenshq.com</code>)</td></tr>
    <tr><td>Daily Production Cap (Art. 28 &amp; 29)</td><td><strong>Up to 5 Full Loops/Day</strong> | Website: <strong>2 Deep-Dive Articles/Loop = 10 Articles/Day</strong></td></tr>
    <tr><td>Year-1 Capital Recovery (Art. 4)</td><td><strong>INR 15,000 Mandatory Break-Even</strong> (INR 12,000 AI + INR 1,081 Domain + INR 2,000 Misc) across all 5 platforms</td></tr>
    <tr><td>6-Month Corporate Trigger (Art. 4)</td><td>At <strong>INR 5,000+/month</strong> combined revenue within 6 months → Register Govt. of India <strong>MSME/Udyam (INR 0)</strong> + <strong>Official Trademark &amp; Logo Claim</strong> (Class 41/35) under Legal Owner <strong>Umang Kumar</strong></td></tr>
    <tr><td>Copyright &amp; IP Shield (Art. 30)</td><td>© 2026 Bharat Lens HQ (<code>bharatlenshq.com</code>). Protected under <strong>Indian Copyright Act, 1957 &amp; DMCA</strong></td></tr>
    <tr><td>Cybersecurity Standard (Art. 31)</td><td>Zero master-email exposure; 100% departmental aliases; local gitignored <code>.secrets/</code>; SHA-256 Admin lock</td></tr>
  </table>

  <h2>2. Management Portals (4 Standalone Light-Theme PWAs)</h2>
  <table>
    <tr><th>Portal Name</th><th>Access / Hosting</th><th>Operational Responsibility</th></tr>
    <tr><td><strong>Master Command Hub</strong></td><td>GitHub Pages (<code>Uniweb8/project-golden-star</code>)</td><td>Central launcher, Permanent Score Register, Daily Register &amp; 1-Click Master Report PDF Download</td></tr>
    <tr><td><strong>Progress Report Action Portal</strong></td><td>GitHub Pages + Firebase Spark</td><td>Live analytics reports (<code>RPT-XXX</code>), Digital Constitution editor &amp; 14-Step Workflow viewer</td></tr>
    <tr><td><strong>Administrative Portal</strong></td><td>GitHub Pages + Firebase Spark</td><td>Strategic approvals, GRAP alerts, History Logger &amp; governance logs</td></tr>
    <tr><td><strong>Local Review Portal</strong></td><td>Localhost (<code>http://127.0.0.1:8765</code>)</td><td>Local pre-launch review queue (auto-synced under Art. 24 Verbal Approval &amp; Art. 25 Full-Auto)</td></tr>
  </table>

  <!-- PAGE 2: OFFICIAL WEBSITE, CLOUDFLARE & EMAIL INFRASTRUCTURE -->
  <div class="pb"></div>
  <h1>SECTION 2: OFFICIAL WEBSITE, CLOUDFLARE CDN &amp; EMAIL SYSTEM</h1>
  <h2>2.1 Domain Registration, Hosting &amp; DNS Architecture (INR 0/Year Hosting)</h2>
  <table>
    <tr><th style="width:30%;">Infrastructure Component</th><th>Verified Exact Configuration</th></tr>
    <tr><td>Primary Public Domain</td><td><strong>https://bharatlenshq.com</strong> &nbsp;|&nbsp; <code>https://www.bharatlenshq.com</code></td></tr>
    <tr><td>Domain Registrar</td><td>Hostinger India (<code>hpanel.hostinger.com</code>) — Registered 24 Dec 2026, Expires 24 Dec 2027</td></tr>
    <tr><td>Registration Cost &amp; Safety</td><td>Paid INR 1,081.40 (1-yr incl. GST) | <strong>Auto-Renewal = OFF</strong> | Free WHOIS Privacy = ON (INR 0)</td></tr>
    <tr><td>Source Repository</td><td><code>https://github.com/Uniweb8/bharatlens-web</code> (Local: <code>C:\\Users\\HP\\.gemini\\antigravity\\scratch\\BharatLens-Web</code>)</td></tr>
    <tr><td>Edge CDN &amp; DDoS Shield</td><td><strong>Cloudflare Free Plan ($0/month)</strong> — Active Zone, Unlimited Bandwidth, Global Edge Caching &amp; DDoS Protection</td></tr>
    <tr><td>Authoritative Nameservers</td><td><code>carlane.ns.cloudflare.com</code> &nbsp;|&nbsp; <code>ruben.ns.cloudflare.com</code> (Locked at Hostinger)</td></tr>
    <tr><td>Origin DNS Records (Proxied)</td><td>4 × A (<code>@</code>): <code>185.199.108.153</code>, <code>185.199.109.153</code>, <code>185.199.110.153</code>, <code>185.199.111.153</code><br/>CNAME (<code>www</code>): <code>uniweb8.github.io</code></td></tr>
    <tr><td>SSL / HTTPS Encryption</td><td>Cloudflare Universal Edge SSL (<code>*.bharatlenshq.com, bharatlenshq.com</code>) <strong>Active</strong> | Mode: <strong>Flexible</strong> | Always Use HTTPS: <strong>ON</strong> | Automatic HTTPS Rewrites: <strong>ON</strong></td></tr>
    <tr><td>Administrative Authority Panel</td><td><strong>https://bharatlenshq.com/admin/</strong> — Client-side SHA-256 hashed passcode lock (zero hardcoded passcodes in repo)</td></tr>
    <tr><td>SEO &amp; AdSense Core Files</td><td><code>/sitemap.xml</code>, <code>/robots.txt</code>, JSON-LD <code>NewsMediaOrganization</code>, About, Editorial Policy, Copyright Notice, Privacy &amp; Contact Us</td></tr>
  </table>

  <h2>2.2 Official Departmental Email Architecture (INR 0 Forever — Works in Gmail)</h2>
  <p>Configured via <strong>Cloudflare Email Routing (Status: Enabled, DNS Records: Locked)</strong> with verified Cloudflare MX (<code>route1/2/3.mx.cloudflare.net</code>), SPF, and DKIM records. Catch-all is set to <strong>Drop</strong> to block spam. Every departmental email forwards silently into the Administrative Authority's private Gmail inbox without ever exposing the master login email to the public internet:</p>
  <table>
    <tr><th>Official Email Alias</th><th>Department &amp; Public Use Case</th><th>Where Published</th><th>Status</th></tr>
    <tr><td><strong>contact@bharatlenshq.com</strong></td><td>General Reader Queries, Editorial Desk, Topic Suggestions &amp; Corrections</td><td>Website Contact Us &amp; YouTube Channel Bio</td><td><strong>Active &amp; Verified</strong></td></tr>
    <tr><td><strong>partnerships@bharatlenshq.com</strong></td><td>Brand Promotions, Sponsorships, EdTech Collaborations &amp; Media Press</td><td>Website Contact Us, YouTube Contact Info &amp; X Bio</td><td><strong>Active &amp; Verified</strong></td></tr>
    <tr><td><strong>legal@bharatlenshq.com</strong></td><td>Copyright Enforcement, DMCA Takedowns, Licensing &amp; Regulatory Notices</td><td>Website Contact Us &amp; Legal/Copyright Policy</td><td><strong>Active &amp; Verified</strong></td></tr>
  </table>

  <h2>2.3 Website Functional Architecture &amp; Zero-Click Scaling</h2>
  <div class="grid-2">
    <div class="mini-box">
      <h3>Editorial &amp; Viral Reader Features</h3>
      <ul>
        <li><strong>Cinematic Hero Feature:</strong> Full-bleed documentary cover + 4 KPI cards + direct Deep-Dive button.</li>
        <li><strong>Series Hubs:</strong> Instant binge filtering (<em>Gaganyaan 4-Part</em>, <em>India Power 2-Part</em>, <em>Economy</em>, <em>Geopolitics</em>).</li>
        <li><strong>Deep-Dive Reader:</strong> Golden Reading Progress Bar, 16:9 Web-optimized cover (56–123 KB), primary ISRO/DRDO/PIB citations, YouTube Short embed, Live Debate Poll &amp; 1-Click WhatsApp/X share.</li>
        <li><strong>Zero-Cost Million-User Scalability:</strong> 99% of traffic serves from Cloudflare Static Edge CDN (0 database load even at 1M+ concurrent readers!).</li>
      </ul>
    </div>
    <div class="mini-box">
      <h3>Admin Panel &amp; Auto-Publishing Flow</h3>
      <ul>
        <li><strong>Remote Regulation (<code>/admin/</code>):</strong> Administrative Authority can add/edit/delete articles, switch Featured Hero story, or export <code>articles.json</code> backup anytime.</li>
        <li><strong>Zero-Click CLI Publishing:</strong> During every loop (5 loops/day), <code>scripts/website_publish_helper.py</code> automatically inserts <strong>2 new deep-dive articles</strong>, rebuilds <code>sitemap.xml</code>, and pushes to GitHub → live worldwide via Cloudflare in ~30 seconds!</li>
        <li><strong>AdSense Readiness:</strong> Complete legal pages, original long-form bilingual analysis, fast Core Web Vitals, and clean Indian Copyright Act 1957 &amp; DMCA footer.</li>
      </ul>
    </div>
  </div>

  <!-- PAGE 3: COMPLETE 5-PLATFORM DIRECTORY & SEO STANDARDS -->
  <div class="pb"></div>
  <h1>SECTION 3: COMPLETE 5-PLATFORM DIRECTORY &amp; SEO TAG MATRIX</h1>
  <table>
    <tr><th style="width:15%;">Platform</th><th style="width:18%;">Handle / Brand</th><th style="width:24%;">Verified Account / API IDs</th><th>Official URL, Contact &amp; Technical Format</th></tr>
    <tr>
      <td><strong>1. YouTube</strong></td>
      <td>Bharat Lens<br/><code>@BharatLens_HQ</code></td>
      <td>Channel ID:<br/><code>UCWS6E9LTivyIf6Zz8FM8BaQ</code><br/>OAuth Project:<br/><code>project-golden-star-2026</code></td>
      <td><code>https://www.youtube.com/@BharatLens_HQ</code><br/>Contact: <code>partnerships@bharatlenshq.com</code> | Website Link live<br/>Format: 60fps 1080×1920 Shorts (15 Mbps, -14 LUFS) + Long Docs<br/>Status: <strong>Advanced Features ENABLED</strong> (Related Video + Comment Pinning)</td>
    </tr>
    <tr>
      <td><strong>2. X (Twitter)</strong></td>
      <td>Bharat Lens<br/><code>@BharatLens_HQ</code></td>
      <td>Buffer Channel ID:<br/><code>6b2c9a8301be4a856cd673d4</code></td>
      <td><code>https://x.com/BharatLens_HQ</code><br/>Website: <code>bharatlenshq.com</code> | Bio: <code>partnerships@bharatlenshq.com</code><br/>Format: 0-Hashtag 5-Tweet Authority Threads + Pinned Flagship Thread</td>
    </tr>
    <tr>
      <td><strong>3. Instagram</strong></td>
      <td>Bharat Lens<br/><code>@bharatlens_hq</code></td>
      <td>IG Business ID:<br/><code>17841437524717606</code><br/>Meta App ID:<br/><code>1171844959146635</code></td>
      <td><code>https://www.instagram.com/bharatlens_hq/</code><br/>Account Type: Creator Account linked to Facebook Page<br/>Format: 30fps Native Reels (&lt;45 MB, blur-safe) + 4:5 Dark Navy Infographics</td>
    </tr>
    <tr>
      <td><strong>4. Facebook Page</strong></td>
      <td>Bharat Lens<br/>(Education)</td>
      <td>Page ID: <code>1610254515493620</code><br/>Business Portfolio:<br/><code>1174763395406945</code></td>
      <td><code>https://www.facebook.com/profile.php?id=61598009308530</code><br/>Meta Suite: <code>business.facebook.com</code><br/>Format: Separate Native Reels (00:00 Yellow Mute-Friendly Banner + 18% larger font) + 4:5 Infographics</td>
    </tr>
    <tr>
      <td><strong>5. Official Website</strong></td>
      <td>Bharat Lens HQ<br/><code>bharatlenshq.com</code></td>
      <td>GitHub Repo:<br/><code>Uniweb8/bharatlens-web</code><br/>Cloudflare Account:<br/><code>ebdf08bda16bcf973931f07ae00062fc</code></td>
      <td><code>https://bharatlenshq.com</code> &amp; <code>https://bharatlenshq.com/admin/</code><br/>Emails: <code>contact@</code>, <code>partnerships@</code>, <code>legal@bharatlenshq.com</code><br/>Quota: <strong>2 Deep-Dive Articles/Loop × 5 Loops = 10 Articles/Day</strong></td>
    </tr>
  </table>

  <h2>3.1 Platform-Wise SEO Tags, Hashtags &amp; Virality Matrix</h2>
  <table>
    <tr><th style="width:16%;">Platform</th><th style="width:20%;">Locked Category &amp; Lang</th><th>Mandatory SEO, Tagging &amp; Hook Standards</th></tr>
    <tr><td><strong>YouTube Shorts</strong></td><td>Category: <code>Education</code> (27)<br/>Language: <code>Hindi</code> (hi)<br/>Audience: Not for Kids</td><td>• <strong>Filename:</strong> Keyword-rich hyphenated SEO filename (e.g., <code>India-AMCA-5th-Gen-Stealth-Fighter-Jet-Hindi.mp4</code>).<br/>• <strong>Title:</strong> 55–60 chars max with <code>#shorts</code> + 1 primary niche tag (<code>#isro</code> / <code>#drdo</code>).<br/>• <strong>Description:</strong> 2 natural Hindi search sentences + bullet facts + debatable question + <strong>4 hashtags max</strong>.<br/>• <strong>Studio Tags:</strong> 8–10 focused bilingual tags (<code>ISRO latest news Hindi, India defense news Hindi, Bharat Lens</code>).<br/>• <strong>Post-Publish:</strong> Link Related Video + Pin two-sided debatable comment inside Studio (Zero Self-Viewing Trap).</td></tr>
    <tr><td><strong>Instagram Reels</strong></td><td>Creator — Education / Media</td><td>• 30fps native upload via Meta Graph API (<code>--ig-reel-file</code>), &lt;45 MB.<br/>• Bulleted Hindi SEO caption with Save/Comment CTA + <strong>3–5 hyper-relevant hashtags</strong> (<code>#ISRO #DRDO #Gaganyaan #BharatLens</code>).</td></tr>
    <tr><td><strong>Facebook Reels</strong></td><td>Page — Education</td><td>• Separate native upload via Meta Graph API (<code>--fb-reel</code>) — NEVER crosspost IG!<br/>• 00:00 Yellow Mute-Friendly top banner + 18% larger captions + Hindi debate CTA + 4 hashtags.</td></tr>
    <tr><td><strong>X (Twitter)</strong></td><td>Geopolitics, Space &amp; Defense</td><td>• <strong>STRICTLY 0 HASHTAGS</strong> inside threads (avoids X spam suppression).<br/>• Each tweet &lt;= 250 chars; numbered <code>(1/5)</code> through <code>(5/5)</code> with strong hook in Tweet 1 and debate CTA in Tweet 5.</td></tr>
    <tr><td><strong>Website (SEO)</strong></td><td>Bilingual (English + Hindi)</td><td>• Dual English/Hindi headlines, 4 KPI stat pills, structured H2 subheadings, primary source citations, XML Sitemap auto-update, OpenGraph 16:9 covers, and Google Search Console / AdSense optimization.</td></tr>
  </table>

  <!-- PAGE 4: ZERO-CLICK AUTOMATED ENGINE ARCHITECTURE -->
  <div class="pb"></div>
  <h1>SECTION 4: ZERO-CLICK AUTOMATED ENGINE ARCHITECTURE</h1>
  <p>Project Golden Star runs a modular, 100% Free-API Python automation stack located inside <code>C:\\Users\\HP\\.gemini\\antigravity\\scratch\\Project-Golden-Star\\scripts\\</code>. All 18 historical Day 1–2 cycle scripts are neatly archived in <code>scripts/archive_cycles/</code>, leaving only <strong>7 razor-clean Core Engine scripts</strong> in the active directory:</p>

  <h2>4.1 Active Core Engine Directory (7 Master Scripts)</h2>
  <table>
    <tr><th style="width:28%;">Core Script File</th><th>Exact Function &amp; Technical Specification</th></tr>
    <tr><td><code>scripts/audio_pro_engine.py</code></td><td>Broadcast Studio Audio Engine: FFmpeg Studio Warmth EQ (<code>highpass=85, 180Hz +2.5dB, 350Hz -2.5dB, 3800Hz +3.0dB</code>), Compressor, <code>-14 LUFS / -1.0 dBTP</code> loudnorm, 114 BPM rhythmic pulse BGM (<code>-21dB</code>) with sidechain auto-ducking, and silky micro-SFX bank (<code>whoosh, servo, tick, pop, boom</code> — zero harsh white-noise friction).</td></tr>
    <tr><td><code>scripts/youtube_auto_upload.py</code></td><td>Official <strong>YouTube Data API v3</strong> Zero-Click Uploader (10,000 free quota units/day = up to 6 uploads/day). Uses local OAuth2 token in <code>.secrets/youtube_token.json</code> to upload MP4 + Title + Description + Tags + Hindi Language + Education Category directly with zero browser prompts.</td></tr>
    <tr><td><code>scripts/meta_auto_upload.py</code></td><td>Official <strong>Meta Graph API v21.0</strong> Zero-Click Uploader (App <code>1171844959146635</code>). Supports binary resumable uploads for Facebook Native Reels (<code>--fb-reel</code>), Instagram Native Reels (<code>--ig-reel-file</code> via <code>rupload.facebook.com</code>), Facebook 4:5 Photos (<code>--fb-photo</code>), and Instagram 4:5 Photos (<code>--ig-photo-url</code>). <em>Rule: Always run FB Reel then IG Reel sequentially to avoid concurrent upload collisions.</em></td></tr>
    <tr><td><code>scripts/website_publish_helper.py</code></td><td>Zero-Click 5th-Platform Publisher: Takes 2 new deep-dive articles JSON per loop, updates <code>BharatLens-Web/data/articles.json</code>, rebuilds <code>sitemap.xml</code>, commits &amp; pushes to <code>Uniweb8/bharatlens-web</code> → live on <code>https://bharatlenshq.com</code> via Cloudflare CDN in ~30 seconds.</td></tr>
    <tr><td><code>scripts/x_auto_upload.py</code></td><td>Official X API v2 / v1.1 client (kept ready for future use; currently bypassed under Art. 17 because X switched new apps to Pay-Per-Use in Dec 2026; X runs free via Buffer + zero-prompt native threads).</td></tr>
    <tr><td><code>scripts/build_complete_master_report_pdf.py</code></td><td>Generates this complete 22+ page Pure B&amp;W A4 Master Report PDF directly from live state and saves to both <code>docs/</code> (GitHub/Hub downloadable) and <code>workspace/private_keepsake/</code>.</td></tr>
    <tr><td><code>scripts/build_website_keepsake_pdf.py</code></td><td>Generates the concise 1-page Website &amp; DNS quick-reference PDF backup.</td></tr>
  </table>

  <h2>4.2 Exact Zero-Click CLI Command Reference (Cross-Chat Continuity)</h2>
  <table>
    <tr><th style="width:24%;">Operation</th><th>Exact Command (Run inside Project-Golden-Star root)</th></tr>
    <tr><td>Verify YouTube API</td><td><code>python scripts/youtube_auto_upload.py --auth-only</code></td></tr>
    <tr><td>Auto-Upload YouTube</td><td><code>python scripts/youtube_auto_upload.py --file &lt;mp4&gt; --title "..." --desc-file &lt;txt&gt; --tags "..." --category 27 --lang hi --privacy public</code></td></tr>
    <tr><td>Verify Meta Graph API</td><td><code>python scripts/meta_auto_upload.py --verify</code></td></tr>
    <tr><td>Auto-Publish FB Reel</td><td><code>python scripts/meta_auto_upload.py --fb-reel &lt;mp4&gt; --caption-file &lt;txt&gt;</code></td></tr>
    <tr><td>Auto-Publish IG Reel</td><td><code>python scripts/meta_auto_upload.py --ig-reel-file &lt;mp4&gt; --caption-file &lt;txt&gt;</code></td></tr>
    <tr><td>Auto-Publish FB Photo</td><td><code>python scripts/meta_auto_upload.py --fb-photo &lt;png&gt; --caption-file &lt;txt&gt;</code></td></tr>
    <tr><td>Auto-Publish Website</td><td><code>python scripts/website_publish_helper.py --articles-json &lt;2_articles.json&gt;</code></td></tr>
    <tr><td>Rebuild Master PDF</td><td><code>python scripts/build_complete_master_report_pdf.py</code></td></tr>
  </table>

  <h2>4.3 Folder &amp; Storage Hygiene Architecture</h2>
  <table>
    <tr><th>Directory Path</th><th>Purpose</th><th>GitHub Synced?</th><th>Post-Loop Cleanup?</th></tr>
    <tr><td><code>Project-Golden-Star/scripts/</code></td><td>7 Active Core Engine Python scripts</td><td>YES (Public/Synced)</td><td>NEVER Delete</td></tr>
    <tr><td><code>Project-Golden-Star/.secrets/</code></td><td>OAuth JSON, YouTube Token, Meta Page Token</td><td><strong>NO (Strict .gitignore)</strong></td><td>NEVER Delete</td></tr>
    <tr><td><code>Project-Golden-Star/workspace/private_keepsake/</code></td><td>Offline Master Report &amp; Website Backup PDFs</td><td>Synced in <code>docs/</code></td><td>NEVER Delete</td></tr>
    <tr><td><code>Project-Golden-Star/workspace/02_hanger/</code></td><td>Temporary voice stems, B-Roll &amp; HTML renders</td><td>NO (Temporary)</td><td>Auto-Clean at Step 14</td></tr>
    <tr><td><code>Project-Golden-Star/workspace/05_finished_good/</code></td><td>Final MP4/PNG release files during upload</td><td>NO (Temporary)</td><td>Auto-Clean at Step 14</td></tr>
    <tr><td><code>BharatLens-Web/</code></td><td>Official public website (<code>bharatlenshq.com</code>)</td><td>YES (<code>Uniweb8/bharatlens-web</code>)</td><td>NEVER Delete</td></tr>
  </table>

  <!-- PAGES 5-15: COMPLETE EXPANDED 31-ARTICLE DIGITAL CONSTITUTION -->
  <div class="pb"></div>
  <h1>SECTION 5: COMPLETE 31-ARTICLE DIGITAL CONSTITUTION</h1>
  <p>Full codified Rule Book of <strong>Project Golden Star</strong>, governed by the <strong>Administrative Authority (Umang Kumar)</strong> and executed by the <strong>Assistant Administrative Authority (Antigravity AI)</strong>. Synchronized with <code>RULE_BOOK.md</code> and the Progress Report Action Portal.</p>
  {articles_html}

  <!-- PAGES 16-19: COMPLETE EXPANDED 14-STEP WORKFLOW ORDER -->
  <div class="pb"></div>
  <h1>SECTION 6: COMPLETE 14-STEP WORKFLOW ORDER (DETAILED SOP)</h1>
  <div class="box">
    <strong>END-TO-END AUTONOMOUS LOOP FLOW (UP TO 5 LOOPS/DAY ACROSS ALL 5 PLATFORMS):</strong><br/>
    <strong>Phase I (Init):</strong> Step 1 Rule Book &amp; Sync → Step 2 Handoff → Step 3 5-Platform Analytics → Step 3.05 First Order (Manual / Art. 25 Full-Auto)<br/>
    <strong>Phase II (Production):</strong> Step 3.1 Multi-Agent Production → Step 3.2 Hanger → Step 3.3 Mandatory Audio/Visual Audit → Step 3.4 Legal &amp; Map Audit<br/>
    <strong>Phase III (Governance):</strong> Step 3.45 Portals Sync → Step 6–7 Administrative Authority Review (or Art. 24 Verbal / Art. 25 Auto-Approve)<br/>
    <strong>Phase IV (Release &amp; Close):</strong> Step 8–9 Pre-Flight Virality Polish → Step 10 Finished Good → Step 11–12 Zero-Click 5-Platform Launch → Step 13–14 Studio Checkup, Related Video/Pin, GitHub Sync &amp; SSD/RAM Cleanup
  </div>
  {wf_html}

  <!-- PAGE 20: QUALITY BLACKLIST MASTER ENGINEERING STANDARDS -->
  <div class="pb"></div>
  <h1>SECTION 7: QUALITY BLACKLIST MASTER STANDARDS (SECTIONS 1–9)</h1>
  <p>Enforced under <strong>Article 26 (Zero-Repeat Error Mandate &amp; Latest-Rule Precedence)</strong>. Every video, graphic, and article must pass all 10 checkpoints before Step 12 publishing:</p>
  <table>
    <tr><th style="width:22%;">Engineering Pillar</th><th>Mandatory Zero-Tolerance Standard</th></tr>
    <tr><td><strong>1. Human-Feel Voice &amp; Phonetics</strong></td><td>Separate Display Text vs. Spoken TTS Text via Phonetic Pre-Processor (<code>G1 → जी-वन</code>, <code>AI → ए-आई</code>, <code>AMCA → ऐमका</code>, <code>Mach 8 → मैक आठ</code>, <code>SpaceX → स्पेस, एक्स</code>). Zero bookish Hindi (<code>व → और</code>). Dynamic per-line rate &amp; pitch modulation + 0.14–0.22s dramatic pre-pauses before shock facts.</td></tr>
    <tr><td><strong>2. Studio Audio Mastering</strong></td><td>FFmpeg chain: <code>highpass=85, eq 180Hz +2.5dB, 350Hz -2.5dB, 3800Hz +3.0dB, acompressor, loudnorm -14 LUFS / -1.0 dBTP</code>. Rhythmic 114 BPM Documentary Pulse BGM at <code>-21dB</code> with sidechain ducking. Silky micro-SFX only (zero harsh white-noise friction!).</td></tr>
    <tr><td><strong>3. Zero-Glitch Timeline Code</strong></td><td>Enforce continuous zero-gap boundaries (<code>scene[i].end = scene[i+1].start</code>). Active scene lookup MUST fallback to <code>null</code> (NEVER <code>scenes[scenes.length - 1]</code>, which caused 00:04/00:15 caption flashes).</td></tr>
    <tr><td><strong>4. Borderless Kinetic Captions</strong></td><td>NO yellow-bordered caption box. Use extra-bold <code>#FFFFFF</code> text with <code>#FACC15</code> active word pop, crisp black stroke &amp; drop-shadow, <code>display: flex; flex-wrap: wrap; justify-content: center; gap: 0.32em;</code> so English and Hindi words never stick together.</td></tr>
    <tr><td><strong>5. Universal Safe Zone</strong></td><td>Protect Top <code>220px</code>, Bottom <code>520px</code>, Right <code>180px</code>, Left <code>60px</code> across all 1080×1920 vertical videos so YouTube/IG/FB UI buttons never obscure captions or cards.</td></tr>
    <tr><td><strong>6. 6-Shot B-Roll Rotation</strong></td><td>Frame-1 (00:00) MUST show the exact hero subject. Rotate 6 distinct 9:16 documentary visuals every 3.5–5s with Ken Burns zoom (<code>1.00 → 1.08</code>). Zero fact-visual contradictions.</td></tr>
    <tr><td><strong>7. 3 Native Video Splits</strong></td><td>YouTube: 60fps 15Mbps + seamless loop + inline SVG Play Subscribe pill + SEO filename. Instagram: 30fps &lt;45 MB + 4 hashtags. Facebook: 30fps &lt;45 MB + 00:00 yellow Mute-Friendly banner + 18% larger font.</td></tr>
    <tr><td><strong>8. Zero Self-Viewing Trap</strong></td><td>NEVER leave published YouTube Shorts playing/looping in PC browser tabs. Always park on <code>@BharatLens_HQ/shorts</code> grid and perform analytics, Related Video linking, and Comment Pinning strictly inside YouTube Studio.</td></tr>
    <tr><td><strong>9. 48-Hour No-Delete Rule</strong></td><td>Never delete a newly published Short/Reel due to slow initial views; allow 48–72 hours for algorithmic distribution testing.</td></tr>
    <tr><td><strong>10. Pre-Publish Audit Gate</strong></td><td>Step 3.3 listening audit on mastered WAV + keyframe visual inspection MUST pass 100% before Step 12 API launch.</td></tr>
  </table>

  <!-- PAGES 21-22: DISASTER RECOVERY & CRISIS CONTINUITY MANUAL -->
  <div class="pb"></div>
  <h1>SECTION 8: DISASTER RECOVERY &amp; CRISIS CONTINUITY MANUAL</h1>
  <p><strong>Purpose:</strong> If any technical failure, account lockout, chat deletion, cyber attack, or copyright dispute ever occurs, follow these exact pre-tested recovery procedures to restore 100% operations within minutes:</p>

  <div class="dr-card">
    <div class="dr-head">DR-01: Chat Deleted, New Chat Started, or Laptop Formatted</div>
    <ol>
      <li><strong>Instant Context Restoration:</strong> Open any new Antigravity chat in workspace <code>C:\\Users\\HP\\.gemini\\antigravity\\scratch\\Project-Golden-Star</code>. The agent automatically reads <code>HANDOFF.md</code>, <code>RULE_BOOK.md</code>, and <code>QUALITY_BLACKLIST.md</code> on Turn 1.</li>
      <li><strong>Full Code Recovery (If Laptop Formatted):</strong> Clone both GitHub repos:
        <code>git clone https://github.com/Uniweb8/project-golden-star</code> and <code>git clone https://github.com/Uniweb8/bharatlens-web</code>.</li>
      <li><strong>Reinstall Dependencies:</strong> Run <code>pip install edge-tts playwright soundfile pedalboard numpy google-api-python-client google-auth-oauthlib tweepy requests pillow pypdf</code> + <code>playwright install chromium</code>.</li>
      <li><strong>Re-Authorize Local APIs (5 Min):</strong> Re-download Desktop OAuth JSON from Google Cloud (<code>project-golden-star-2026</code>) into <code>.secrets/client_secret.json</code>, run <code>python scripts/youtube_auto_upload.py --auth-only</code>, and refresh Meta Page token into <code>.secrets/meta_config.json</code>.</li>
    </ol>
  </div>

  <div class="dr-card">
    <div class="dr-head">DR-02: YouTube or Meta Auto-Uploader Token Expired / Revoked</div>
    <ol>
      <li><strong>YouTube Token Refresh:</strong> <code>youtube_auto_upload.py</code> auto-refreshes tokens automatically. If revoked (<code>invalid_grant</code>), delete <code>.secrets/youtube_token.json</code> and re-run <code>python scripts/youtube_auto_upload.py --auth-only</code> (1-click Google Allow).</li>
      <li><strong>Meta Graph API Token Refresh:</strong> Open <code>https://developers.facebook.com/tools/explorer/1171844959146635/</code> → Select App <code>BharatLens Auto Publisher</code> → Ensure 6 permissions (<code>pages_show_list, pages_read_engagement, pages_manage_posts, instagram_basic, instagram_content_publish, business_management</code>) → Generate Token → Select Page <code>Bharat Lens</code> → Update <code>page_access_token</code> in <code>.secrets/meta_config.json</code> → Verify via <code>python scripts/meta_auto_upload.py --verify</code>.</li>
    </ol>
  </div>

  <div class="dr-card">
    <div class="dr-head">DR-03: Website Down, DNS Broken, or DDoS Cyber Attack on bharatlenshq.com</div>
    <ol>
      <li><strong>DDoS Attack Mitigation (1 Click):</strong> Log into Cloudflare (<code>dash.cloudflare.com</code> via GitHub login) → Select <code>bharatlenshq.com</code> → Overview → Turn <strong>Under Attack Mode = ON</strong> (blocks automated bot floods immediately at ₹0 cost!).</li>
      <li><strong>HTTPS / "Not Secure" Fix:</strong> In Cloudflare → SSL/TLS → Overview confirm Encryption Mode = <strong>Flexible</strong> (or Full once GitHub origin cert is active); under Edge Certificates confirm <strong>Always Use HTTPS = ON</strong>.</li>
      <li><strong>Broken Deployment Rollback:</strong> Inside <code>BharatLens-Web</code>, run <code>git log -n 5</code> and <code>git revert HEAD &amp;&amp; git push origin main</code> — Cloudflare &amp; GitHub Pages restore the previous working version globally within 30 seconds!</li>
      <li><strong>Admin Panel Passcode Forgotten:</strong> Open browser DevTools / Site Settings → Clear Site Data (LocalStorage) for <code>bharatlenshq.com</code> → reload <code>/admin/</code> → set a new private SHA-256 passcode.</li>
    </ol>
  </div>

  <div class="dr-card">
    <div class="dr-head">DR-04: Account Security Breach, Phishing, or Unauthorized Access Attempt</div>
    <ol>
      <li><strong>Immediate Lockout Defense:</strong> Change master Google account password immediately, verify <strong>2-Step Verification (2FA)</strong> is ON, and revoke all unknown third-party app sessions in Google Account → Security.</li>
      <li><strong>Zero-Leak Verification:</strong> Confirm master login Gmail is NEVER listed publicly; all public inquiries remain routed strictly through Cloudflare aliases (<code>contact@</code>, <code>partnerships@</code>, <code>legal@bharatlenshq.com</code>).</li>
      <li><strong>Secret Rotation:</strong> Rotate OAuth client secret in Google Cloud Console and regenerate Meta App Secret in Meta for Developers if local device compromise is ever suspected.</li>
    </ol>
  </div>

  <div class="dr-card">
    <div class="dr-head">DR-05: Content Cloning, Plagiarism, or False Copyright Claim</div>
    <ol>
      <li><strong>If Someone Clones Bharat Lens Content:</strong> Preserve original timestamps from GitHub commits, local project logs, and YouTube Studio upload timestamps → file official YouTube Copyright Removal / Meta IP Report / DMCA Takedown citing <strong>Article 30 (Indian Copyright Act, 1957 &amp; DMCA)</strong> from <code>legal@bharatlenshq.com</code>.</li>
      <li><strong>If a False Claim Hits Our Channel:</strong> Because 100% of our scripts, voices, B-Roll compositions, and BGM are original, immediately file a factual dispute citing original synthesis logs inside YouTube Studio / Meta Rights Manager.</li>
    </ol>
  </div>

  <div class="dr-card">
    <div class="dr-head">DR-06: Domain Ownership, Renewal &amp; Monetization Payout Continuity</div>
    <ol>
      <li><strong>Annual Domain Renewal (Before 24 Dec 2027):</strong> Since Auto-Renewal is safely OFF, Administrative Authority manually renews <code>bharatlenshq.com</code> in Hostinger hPanel (or transfers to Cloudflare Registrar for flat wholesale ~INR 900/yr) 15 days before expiry.</li>
      <li><strong>Monetization Payout Alignment:</strong> Always register Google AdSense, YouTube Payments Profile, and Meta Payouts under Legal Name <strong>Umang Kumar</strong> matching PAN Card &amp; Bank Passbook (independent of Gmail display name).</li>
      <li><strong>SSD / RAM Recovery:</strong> If C: drive drops below 120 GB free, clear <code>workspace/02_hanger/*</code>, <code>workspace/05_finished_good/*</code>, and <code>%LOCALAPPDATA%\\pip\\cache\\*</code> — NEVER touch <code>.secrets/</code>, <code>scripts/</code>, or <code>workspace/private_keepsake/</code>.</li>
    </ol>
  </div>

  <!-- PAGE 22: OPERATIONAL APPENDICES — PRE-FLIGHT, ADSENSE & MAINTENANCE -->
  <div class="pb"></div>
  <h1>SECTION 9: OPERATIONAL APPENDICES — PRE-FLIGHT, ADSENSE &amp; MAINTENANCE</h1>

  <h2>9.1 5-Platform Per-Loop Pre-Flight Checklist (Mandatory Before Step 12)</h2>
  <table>
    <tr><th style="width:20%;">Platform</th><th style="width:45%;">Mandatory Technical &amp; Quality Checks</th><th style="width:35%;">Zero-Click Execution Tool</th></tr>
    <tr><td><strong>1. YouTube Shorts</strong></td><td>60fps 15Mbps MP4, seamless loop ending, inline SVG Play Subscribe pill, SEO filename, Related Video linked in Studio, debatable Pinned Comment, zero Self-Viewing Trap.</td><td><code>scripts/youtube_auto_upload.py</code><br/>(YouTube Data API v3 — 10,000 units/day)</td></tr>
    <tr><td><strong>2. Instagram</strong></td><td>30fps &lt;45 MB native Reel (sequentially uploaded AFTER FB Reel to prevent Meta <code>rupload</code> collision), 4–5 targeted hashtags, plus 4:5 Dark Navy Infographic post.</td><td><code>scripts/meta_auto_upload.py</code><br/>(Meta Graph API v21.0 — <code>--ig-reel-file</code>)</td></tr>
    <tr><td><strong>3. Facebook Page</strong></td><td>30fps &lt;45 MB Mute-Friendly Reel with 00:00 yellow visual hook banner &amp; +18% caption font size, plus 4:5 Infographic post with clean CTA to <code>bharatlenshq.com</code>.</td><td><code>scripts/meta_auto_upload.py</code><br/>(Meta Graph API v21.0 — <code>--fb-reel</code>)</td></tr>
    <tr><td><strong>4. X (Twitter)</strong></td><td>Zero-Hashtag 5-Tweet narrative thread (strictly &lt;= 250 chars per tweet), primary data citations, link to <code>bharatlenshq.com</code> in final tweet, plus 20–40 high-value engagement replies.</td><td>Buffer Free Plan (<code>publish.buffer.com</code>)<br/>+ Zero-Prompt Native Thread Flow</td></tr>
    <tr><td><strong>5. Official Website</strong></td><td><strong>2 Deep-Dive Bilingual Articles per Loop</strong> (10/day across 5 loops), 16:9 Web-optimized cover (&lt;150 KB), verified primary citations, live Debate Poll, rebuilt <code>sitemap.xml</code>.</td><td><code>scripts/website_publish_helper.py</code><br/>→ GitHub Push → Cloudflare Global CDN</td></tr>
  </table>

  <h2>9.2 Google AdSense &amp; Institutional Monetization Readiness Audit</h2>
  <table>
    <tr><th style="width:28%;">Monetization Pillar</th><th style="width:48%;">Verified Readiness Requirement</th><th style="width:24%;">Current Status</th></tr>
    <tr><td><strong>Domain &amp; SSL Security</strong></td><td>Custom top-level domain (<code>bharatlenshq.com</code>), active HTTPS Universal Edge SSL, zero mixed-content warnings, fast Cloudflare CDN edge caching.</td><td><strong>100% READY</strong></td></tr>
    <tr><td><strong>Mandatory Legal Pages</strong></td><td>Dedicated About Us, Editorial Policy, Privacy Policy, Indian Copyright Act 1957 &amp; DMCA Notice, and Contact Us with departmental emails (<code>contact@</code>, <code>partnerships@</code>, <code>legal@</code>).</td><td><strong>100% READY</strong></td></tr>
    <tr><td><strong>Original Content Volume</strong></td><td>20–25+ original, high-value, non-plagiarized bilingual deep-dive articles (800–1,200+ words each) with original covers and primary citations.</td><td><strong>8 LIVE (Scaling 10/Day)</strong></td></tr>
    <tr><td><strong>Payout Identity Alignment</strong></td><td>Google AdSense, YouTube Partner Program &amp; Meta Payouts strictly registered under Legal Owner <strong>Umang Kumar</strong> (matching PAN &amp; Bank Passbook).</td><td><strong>LOCKED (Art. 4)</strong></td></tr>
    <tr><td><strong>6-Month Corporate Trigger</strong></td><td>Once combined 5-platform revenue reaches <strong>INR 5,000+/month</strong> within 6 months → Register Govt. of India <strong>MSME/Udyam (INR 0)</strong> + <strong>Trademark &amp; Logo Claim</strong> (Class 41 &amp; 35).</td><td><strong>ACTIVE GOAL (Art. 4)</strong></td></tr>
  </table>

  <h2>9.3 Scheduled Maintenance &amp; Security Hygiene Cadence</h2>
  <table>
    <tr><th style="width:20%;">Frequency</th><th style="width:45%;">Mandatory Maintenance Action</th><th style="width:35%;">Owner / Automation</th></tr>
    <tr><td><strong>Every Loop (Step 14)</strong></td><td>Purge heavy temp renders (<code>workspace/02_hanger/*</code>, <code>05_finished_good/*</code>), verify C: drive &gt;140 GB free, commit &amp; push <code>HANDOFF.md</code> &amp; state JSON to GitHub.</td><td>Automated (Assistant Administrative Authority)</td></tr>
    <tr><td><strong>Weekly</strong></td><td>Audit <code>git status</code> &amp; <code>git grep</code> for zero leaked secrets/emails (Art. 31), verify Cloudflare Analytics &amp; Email Routing health, and check YouTube Studio Related Video click-throughs.</td><td>Assistant Administrative Authority</td></tr>
    <tr><td><strong>Every 60 Days</strong></td><td>Verify Meta Graph API Long-Lived Page Access Token validity via <code>python scripts/meta_auto_upload.py --verify</code> and refresh in 2 minutes if nearing expiry.</td><td>Assistant + Administrative Authority</td></tr>
    <tr><td><strong>Annually (Dec 2027)</strong></td><td>Manual domain renewal for <code>bharatlenshq.com</code> (Auto-Renewal = OFF) 15 days before <strong>24 Dec 2027</strong> (Hostinger renewal or Cloudflare Registrar wholesale transfer).</td><td>Administrative Authority (Manual Order Only)</td></tr>
    <tr><td><strong>On Major Upgrades</strong></td><td>Regenerate this Master Report PDF via <code>python scripts/build_complete_master_report_pdf.py</code>, push to <code>docs/</code> on GitHub, and download latest copy via Master Command Hub.</td><td>Automated + 1-Click Hub Download</td></tr>
  </table>

  <div class="box" style="margin-top:12px;">
    <strong>OFFICIAL SOVEREIGN DECLARATION &amp; COPYRIGHT NOTICE</strong><br/>
    © 2026 Bharat Lens HQ (<code>https://bharatlenshq.com</code>). All Rights Reserved. Protected under the Indian Copyright Act, 1957 &amp; DMCA. Sovereign Administrative Authority: <strong>Umang Kumar</strong>. Official Departmental Contacts: <code>contact@bharatlenshq.com</code> | <code>partnerships@bharatlenshq.com</code> | <code>legal@bharatlenshq.com</code>. Maintained live in <code>Uniweb8/project-golden-star/docs/</code> for instant updated downloads after every major upgrade.
  </div>

</body>
</html>"""

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    page.set_content(HTML, wait_until="networkidle")
    page.pdf(path=DOCS_PDF, format="A4", print_background=True, display_header_footer=False)
    browser.close()

shutil.copyfile(DOCS_PDF, KEEP_PDF)
print(f"MASTER_REPORT_V2_READY: {DOCS_PDF} ({os.path.getsize(DOCS_PDF)//1024} KB)")
