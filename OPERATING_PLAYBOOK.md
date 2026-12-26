# PROJECT GOLDEN STAR — OPERATING PLAYBOOK (TIER 2: SINGLE SOURCE OF TRUTH)
**Last Updated:** 26 Dec 2026 | **Governance Tier:** Tier 2 (Editable Tactical Parameters — In-Place Overwrite ONLY; NEVER append contradictory clauses!)

---

## 1. Active Brand Voice & Audio Mastering (`scripts/audio_pro_engine.py`)
- **Official Brand Voice:** `hi-IN-MadhurNeural` (Edge-TTS, ₹0, 5.93 GB RAM safe — `Claribel Dervla` & `hi-IN-SwaraNeural` retired).
- **Dynamic Documentary Prosody (`SCENE_PROSODY`):**
  - Scene 1 (Hook): `rate="+14%"`, `pitch="+2Hz"`
  - Scenes 2–5 (Body): `rate="+10%"`, `pitch="+0Hz"` to `"-2Hz"`
  - Scene 6 (CTA / Loop): `rate="+12%"`, `pitch="+1Hz"`
- **Phonetic Pre-Processor (`phonetic_hinglish()`):** Zero bookish Hindi (`"दशमलव/प्रतिशत"` banned → always `"पॉइंट / परसेंट"`, `"पी-एम" → "पीएम"`).
- **Hook Ban:** `"रुकिए!"` permanently banned. Open every Short directly with a 0–3s Curiosity / Visual-Marvel hook.
- **Audio Mastering:** 48 kHz mono/stereo, Studio EQ + Compressor + Sidechain Auto-Ducking BGM (`-21 dB`) + Soft SFX (`-10 dB`) → `-14 LUFS / -1.0 dBTP`.
- **Tail Padding:** YouTube seamless loop `<= 0.05s` silence; IG & FB `pad_tail_sec=0.30` + `total_frames = int(round((dur + 0.35) * capture_fps))` so final spoken words NEVER clip under `-shortest`.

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
| **YouTube (`@BharatLens_HQ`)** | `scripts/youtube_auto_upload.py` | **Category `27` (Education)** locked; 12–15 verified SEO tags; 4–6 hashtags in description; Related Video linked in Studio | Proven Peak Slots ONLY: **`12:30 IST`, `18:30 IST`, `20:30 IST`** (`≥6h` gap). Add **2 Long-Form Videos/Week (6–8 min)** linked via Shorts Related Video. |
| **Facebook (`Bharat Lens`)** | `scripts/meta_auto_upload.py` (`--fb-schedule-unix`) | **0 external `http/https` URLs in main Reel caption** (`strip_urls_for_fb_reel()`); website link strictly in **First Comment** | Always native `video_state="SCHEDULED"`, **`6–11h` spacing** (max ~3/day default). |
| **Instagram (`@bharatlens_hq`)** | `scripts/schedule_ig_local.py` → `meta_auto_upload.py --ig-reel-file` | Direct Meta `rupload.facebook.com` TV-range `yuv420p`; 4–5 clean hashtags; upgrade static 4:5 to **4-Slide Carousel** where supported | Windows Task Scheduler (`-StartWhenAvailable`), **`6–11h` spacing** (max ~3/day default). |
| **X (`@BharatLens_HQ`)** | `scripts/buffer_x_auto.py` (Buffer Free GraphQL + TUS) | **0-Hashtag** permanently locked; **Language Match** (English tweet + English card OR Hinglish tweet + Hindi card); **0 URLs in Tweet 1** (URL strictly in separate Reply) | Max **2–3/day** spaced **`6–12h+`** via Buffer Free API (`₹0`). |
| **Website (`bharatlenshq.com`)** | `scripts/website_publish_helper.py` | Clean Static SEO HTML **`/articles/<slug>/index.html`** + **`/store/index.html`** (`NewsArticle` JSON-LD, `1280×720` `og:image`, clean hash-free `sitemap.xml`); Store Multi-Keyword Search Bar + Quick Topic Chips | 2 Deep-Dive Articles + 1 High-Craft Combined Analysis Report PDF (`₹29`) per loop + **₹99 Monthly Mega Bundle** (upon Razorpay Live approval). Embed **`Noto Sans`** in all Store PDFs for crisp `₹` glyph. |

---

## 4. Daily Loop Quota, Editorial Selection & Reporting Style
- **Daily Loop Quota (Art. 28 Ceiling):** Maximum **5 Loops/Day** (always adjustable on Umang's order). **Active Focus:** **2–3 Ultra-High-Craft Loops/Day** until YouTube `Stayed-to-Watch ≥ 70%` & `AVD ≥ 90%`.
- **Editorial Topic Selection:** Live-Trend First across Geopolitics/IR, Economy, Polity/Governance, Environment/Energy, Science/Tech, Defense/Space, and Ethics (flexible diversification safety guideline, not rigid mechanical rotation; Part 2/3 follow-ups allowed when a video goes viral).
- **Reporting Format (CCS Conduct Rules 1964 Alignment):** Crisp, UPSC Answer-Writing style using headings, Markdown table-boxes, and concise bullets (zero unnecessary long paragraphs).
- **Daily Email Monitoring:** Check master Gmail + `contact@`, `partnerships@`, `legal@bharatlenshq.com` aliases once daily (or multiple times on event days) and report Razorpay KYC / platform alerts factually.
