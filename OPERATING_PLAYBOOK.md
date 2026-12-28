# PROJECT GOLDEN STAR — OPERATING PLAYBOOK (TIER 2: SINGLE SOURCE OF TRUTH)
**Last Updated:** 26 Dec 2026 | **Governance Tier:** Tier 2 (Editable Tactical Parameters — In-Place Overwrite ONLY; NEVER append contradictory clauses!)

---

## 1. Active Brand Voice, Audio Mastering & Mandatory 2-Stage Neutral Audit Gate
- **Official Brand Voice (Upgraded 26 Dec 2026 per Umang Directive):** **`Cartesia AI` (`sonic-3`, Hindi voice `Anuj — Engaging Narrator` / `Siya — Bright Conversationalist`, Free Tier `₹0`, credentials in gitignored `.secrets/cartesia_config.json`)** — 100% natural, expressive human-like storytelling delivery at **`1.10x–1.12x` native Cartesia speed** (zero FFmpeg `atempo` warping, zero artificial hyphens like `जी-पी-यू`) for crisp `28–33s` Shorts-feed energy.
- **Post-Processing Chain (Iw4Api-sWiA Standard):** Studio EQ/De-reverb + Aggressive micro-pause removal (`>0.10s` silences trimmed for crisp energetic conversational pacing) + Sidechain Auto-Ducking BGM (`-21 dB`) + Soft SFX (`-10 dB`) → Loudness Normalization **`-14 LUFS / -1.0 dBTP`**.
- **Hook Ban:** `"रुकिए!"` permanently banned. Open every Short directly with an energetic 0–3s Curiosity / Edutainment Visual-Marvel hook.
- **Tail Padding:** YouTube seamless loop `<= 0.05s` silence; IG & FB `pad_tail_sec=0.30` + `total_frames = int(round((dur + 0.35) * capture_fps))` so final spoken words NEVER clip under `-shortest`.
- **MANDATORY 2-STAGE NEUTRAL SUBAGENT AUDIT GATE (VIDEO, SOCIAL & STORE PDF — ZERO BYPASS):** Before ANY video, social post, or ₹29 Store PDF is delivered or uploaded, (1) invoke **Neutral Critic Subagent #1** to audit all 6 dimensions brutally; (2) fix ALL reported flaws; (3) invoke **Independent Verifier Subagent #2** to verify the upgraded V2 asset passes `>= 8.5/10`.
- **Platform Visual Design Engine & Mass-Viral Typography (Upgraded 26 Dec 2026 per Umang Directive):** Use **Canva Pro (`canva_canva` MCP)** + **Anti-Ad / Anti-Professor Creator Formula** (*The Tatva / Brut / Finshots* — bright top 65% photo/human emotion, bottom-only soft fade, yellow highlighter brush, hand-drawn arrows, max 7–10 words on Cover, **ZERO pitch-black SaaS ad boxes!**).
  - **Locked Viral Fonts:** Hindi = **`Baloo 2 ExtraBold` / `Teko Bold` / `Anek Devanagari ExtraBold`** (`Hind` body); English = **`Poppins Black` / `Montserrat Black` / `Anton`** (`Inter` body).
  - **Chai-Tapri Copywriting Test:** Translate all policy/tech jargon into everyday Indian/student impact (e.g., *"₹65 में Supercomputer — छात्रों के लिए क्या बदलेगा?"*, never academic *"Sovereign Compute Outlay"*).
  - **Canva Multi-Platform Workflow:** Build Master in IG/FB `1080×1350` → batch resize via Canva `resize-design` to X `1600×900` & YouTube Thumbnail `1280×720`.

---

## 2. Video Specs, B-Roll Fallback & Platform-Native Purity
- **Shorts / Reels Duration:** `28–33 seconds` target.
- **Single Source of Truth:** Spoken TTS text and on-screen captions must match word-for-word (zero Scene 3 mismatches).
- **Visual / B-Roll Mandate:** Strictly **6–10+ distinct 9:16 visuals** per Short (ZERO 2-photo repetition). When `image-generator` returns `HTTP 503`, trigger mandatory **Wikimedia Commons / CC0 Multi-Query Fallback** before rendering.
- **Platform-Native Overlays (`__MODE__`):**
  - `MODE === 'yt'` (60fps, 14 Mbps): Red `▶ SUBSCRIBE • BHARAT LENS` pill allowed ONLY on YouTube.
  - `MODE === 'ig'` (30fps, 4 Mbps, TV-range `yuv420p` Main L4.0): Native `FOLLOW @BHARATLENS_HQ` badge (ZERO YouTube pills!).
  - `MODE === 'fb'` (30fps, 4 Mbps, TV-range `yuv420p` Main L4.0): Native `FOLLOW BHARAT LENS` badge + dynamic mute-friendly yellow top banner (ZERO YouTube pills!).

---

## 3. Platform-Specific Publishing, SEO & Scheduling Matrix (100% Zero-Permission API Stack)
| Platform | Automation Script | Category / Format / Hashtags | Scheduling & Cadence |
| :--- | :--- | :--- | :--- |
| **YouTube (`@BharatLens_HQ`)** | `scripts/youtube_auto_upload.py` | **Category `27` (Education)** locked; 12–15 verified SEO tags; 4–6 hashtags in description; Related Video linked in Studio | **3–4 Shorts/Day spaced 3–4 hours apart** (Peak slots: `08:30`, `12:30`, `16:30`/`18:30`, `20:30 IST`); overflow 1–2 videos roll cleanly to next day's open slot. Add **2 Long-Form Videos/Week (6–8 min)**. |
| **Facebook (`Bharat Lens`)** | `scripts/meta_auto_upload.py` (`--fb-schedule-unix`) | **0 external `http/https` URLs in main Reel caption** (`strip_urls_for_fb_reel()`); website link strictly in **First Comment** | Always native `video_state="SCHEDULED"`, **3–4/day spaced 3–4 hours apart** (overflow to next open day). |
| **Instagram (`@bharatlens_hq`)** | `scripts/schedule_ig_local.py` → `meta_auto_upload.py --ig-reel-file` | Direct Meta `rupload.facebook.com` TV-range `yuv420p`; 4–5 clean hashtags; V3 Newsroom cover / 4-Slide Carousel | Windows Task Scheduler (`-StartWhenAvailable`), **3–4/day spaced 3–4 hours apart** (overflow to next open day). |
| **X (`@BharatLens_HQ`)** | `scripts/buffer_x_auto.py` (Buffer Free GraphQL + TUS) | **0-Hashtag** permanently locked; **Language Match** (English tweet + English V3 Newsroom card); **0 URLs in Tweet 1** (URL strictly in separate Reply) | **3/day spaced 4+ hours apart** via Buffer Free API (`₹0`). |
| **Website (`bharatlenshq.com`)** | `scripts/website_publish_helper.py` | Clean Static SEO HTML **`/articles/<slug>/index.html`** + **`/store/index.html`** (`NewsArticle` JSON-LD, `1280×720` `og:image`, clean hash-free `sitemap.xml`); Store Multi-Keyword Search Bar + Quick Topic Chips | 2 Deep-Dive Articles + 1 High-Craft Combined Analysis Report PDF (`₹29`) per loop + **₹99 Monthly Mega Bundle** (upon Razorpay Live approval). Embed **`Noto Sans`** in all Store PDFs for crisp `₹` glyph. |

---

## 4. Daily Loop Quota, Editorial Selection & Reporting Style
- **Daily Loop Quota (Art. 28 Ceiling):** Maximum **5 Loops/Day** (always adjustable on Umang's order). **Active Focus:** **2–3 Ultra-High-Craft Loops/Day** until YouTube `Stayed-to-Watch ≥ 70%` & `AVD ≥ 90%`.
- **Editorial Topic Selection:** Live-Trend First across Geopolitics/IR, Economy, Polity/Governance, Environment/Energy, Science/Tech, Defense/Space, and Ethics (flexible diversification safety guideline, not rigid mechanical rotation; Part 2/3 follow-ups allowed when a video goes viral).
- **Reporting Format (CCS Conduct Rules 1964 Alignment):** Crisp, UPSC Answer-Writing style using headings, Markdown table-boxes, and concise bullets (zero unnecessary long paragraphs).
- **Daily Email Monitoring:** Check master Gmail + `contact@`, `partnerships@`, `legal@bharatlenshq.com` aliases once daily (or multiple times on event days) and report Razorpay KYC / platform alerts factually.


---

## Day 6 Governance & Growth Rescue Amendments (27 Dec 2026 — Approved by Umang Kumar)

### 1. Sovereign Pre-Approval Gate for All Gemini Chief Auditor Directives
- **STRICT RULE:** NEVER auto-implement any recommendation or order from `02_From_Gemini_Orders\`!
- Whenever Umang confirms Gemini has completed an audit/report, Antigravity MUST first:
  1. Read the directive completely and cross-check every item against Umang's Sovereign Rules (`RULE_BOOK.md` & `OPERATING_PLAYBOOK.md`) for contradictions or rule-bypasses.
  2. Present a clear **Table-Box Breakdown + Contradiction Check + Recommendations** to Umang.
  3. Wait for Umang's explicit approval before implementing any change.

### 2. Daily Live Telemetry Rule (24-Hour Feedback Loop)
- Every active day, **at least ONE freshly upgraded video MUST be published LIVE immediately (same day)** — even if the day's scheduled slots are already full — so we get real 24-hour Retention, CTR, and View telemetry on our latest quality upgrades. Remaining videos of the day go into the spaced schedule queue.

### 3. Meta Rescue Rule (Instagram & Facebook Anti-Spam Recovery)
- **Instagram (`@bharatlens_hq`):** Max **1–2 Reels/day** spaced **8–12 hours apart**; **ZERO duplicate static photo posts** immediately after a Reel (`schedule_ig_local.py` permanently stripped of `--ig-photo-url`).
- **Facebook (`Bharat Lens`):** Max **1–2 Reels/day** spaced **8–12 hours apart**; **ZERO external URLs** in main Reel captions.

### 4. Antigravity X Growth Vault (Tom Crawshaw Hybrid Method — Option A, ₹0)
- All 5 permanent context files live in `workspace/x_growth_vault/` (`01_bharatlens_viral_swipe_file.md`, `02_x_copy_principles.json`, `03_writing_principles.md`, `04_lead_magnet_templates.md`, `05_x_feedback_log.md`).
- **Mandatory Workflow:** Read `x_growth_vault/` before drafting EVERY X thread; cap at **2–3 threads/day** (`0` hashtags, **ZERO URLs in Tweet 1**, link strictly in Tweet 2); publish **max 2×/week** Free/₹5 Executive Cheat-Sheet Lead Magnets driving traffic to `bharatlenshq.com/#store`.


---

## Sovereign Process Upgrade Charter (Locked 27 Dec 2026 — Day 6 Review Commission)

1. **Anti-"AI Look" Multi-Theme Rotation Mandate:** Never repeat the exact same color theme, layout, or visual structure back-to-back. Rotate distinct broadcast themes (*Geopolitical War-Room*, *Editorial Cream/Red Newspaper*, *Cyber-Tech Emerald*, *Split-Screen Versus/Bar Chart*, *Live Route Map Zoom*) + real moving video B-roll so every Short/Reel feels uniquely handcrafted.
2. **Quality-First Single-Pass Render (`studio_v5.py`):** Approved strictly with zero quality compromise, higher creative density (moving video clips + animated charts + unique platform captions), and bug-free modular plumbing (NOT copy-paste content — every platform gets tailored hooks/captions).
3. **3-Stage Verification + Mandatory Gate-3 "Real Viewer Persona" Audit:**
   - **Gate-0:** Pre-render Visual Contact Sheet check (0 wasted renders).
   - **Gate-1 & Gate-2:** Neutral Verifier Technical/Audio/Visual QA.
   - **Gate-3 (New):** Independent **Real-Viewer Persona Agent** reviews YT Short, IG Reel/Cover, FB Reel, and X Thread strictly from an everyday scroller's eyes (2-second scroll-stop power, human authenticity, share/comment trigger) before publishing.
4. **2-Way Engagement Velocity Engine:** Pinned First Comments on live Shorts (with Free Cheat-Sheet/Quiz funnel), 2–3 weekly YouTube Community Polls, and A/B hook-style telemetry.
5. **5–6 Day Periodic Review Commission:** Every 5–6 days, conduct a full multi-dimensional process, viral-retention, and website-SEO review with Authority before locking the next upgrade wave.
6. **Monday & Thursday Long-Form YouTube Charter (Locked 28 Dec 2026 by Sovereign Authority):**
   - **Cadence:** Publish **1 Long-Form 16:9 HD YouTube Video (`1920×1080`) every Monday & Thursday** (Direct Public at Peak Evening `18:30–19:30 IST`).
   - **Duration Ramp:** Minimum **5 minutes**, launch target **6–12 minutes** (scale progressively to **12 → 15 → 20 minutes** as long-form reach grows; 1-hour documentaries reserved for rare landmark events).
   - **Thumbnail Mandate:** High-craft custom **`1280×720`** HD thumbnail with bold visual storytelling, high contrast, and crisp 3–5 word curiosity hook.
   - **Credit Discipline:** Monitor Cartesia monthly free credits (resets 1st of month) so Long-Form + Daily Loops stay comfortably within budget.
7. **Day 7 Viral Breakout Rules (Locked 28 Dec 2026 by Sovereign Authority — Solutions #1, #2 & #3):**
   - **ZERO Morning YouTube Slots (`08:30–10:30 AM IST` BANNED):** All YouTube Shorts (including Daily Live Tests) publish strictly in proven Peak Windows: **`12:30 PM`, `17:30 PM`, and `20:30 PM IST`**.
   - **Option A Locked — Max 3 Public YouTube Uploads/Day (28 Dec 2026):** Strictly **`3` peak uploads/day (`12:30 PM`, `05:30 PM`, `08:30 PM IST`)** on normal days, and **`2 Shorts + 1 Long Video = 3 total`** on Mondays & Thursdays — staying cleanly inside YouTube's official 3-notification/24h cap while maximizing viral tickets without self-cannibalization.
   - **Real Human Web Telemetry Mandate (28 Dec 2026):** Always separate **Real Human Visitors (GA4 + GSC Organic + India Pageviews)** from **Bot/Crawler Requests (Cloudflare)** in every daily progress report.
   - **Real Moving Video B-Roll Hook (Frame 0–3s):** `studio_v5.py` supports real moving MP4 video B-roll (`video_bg`) + kinetic 0–1.5s motion to push `Stayed-to-Watch` from `48%` → **`70%+`**.
   - **Crisp `30–35s` Shorts Length & "Chai-Tapri" 0-Second Hook:** Keep total spoken Hindi script tightly within **`440–560 chars`** (`30–35s` target) with everyday curiosity/contrast hooks (zero policy jargon on Frame 0).
