# BharatLens HQ — Combined Audit Directive #01 (26 Dec 2026 — Day 5 Init)
**Source:** Gemini Chief Auditor (`प्रोजेक्ट गोल्डन स्टार`) — 10-Page Code-Level Final PDF  
**Saved Under:** Article 35 (`Project-Golden-Star/workspace/audit_orders/2026-12-26_Day5_Audit_Directive.md`)

---

## P0 — Mandatory Code Patches (Execute BEFORE Day 5 Loop 1)
1. **Voice & Audio (`scripts/audio_pro_engine.py` + Reusable Prep Template):**
   - Switch default voice from `hi-IN-SwaraNeural` (`+25%`) to **`hi-IN-MadhurNeural`** with dynamic documentary pacing (`Scene 1 Hook: +14% +2Hz`, `Scene 2–5 Body: +10% 0Hz..-2Hz`, `Scene 6 CTA: +12% +1Hz`).
   - Hard-code **Phonetic Hinglish Pre-Processor** (zero bookish Hindi: `"55.9%" -> "पचपन पॉइंट नौ परसेंट"`, `"0.2%" -> "ज़ीरो पॉइंट दो परसेंट"`, `"पी-एम" -> "पीएम"`, zero `"दशमलव / प्रतिशत"`).
   - Enforce **Single Source of Truth** (exact word-for-word sync between spoken text and on-screen captions; eliminate Scene 3 mismatch).
   - **Ban `"रुकिए!"` hook** permanently — open every Short directly with a curiosity/visual-marvel hook (`0–3s`).
2. **Video Render Pipeline (`render_one()` + 9:16 HTML Templates):**
   - Gate red YouTube `▶ SUBSCRIBE • BHARAT LENS` pill strictly to `MODE === 'yt'` (REMOVE from IG & FB; render `FOLLOW @BHARATLENS_HQ` on IG and `FOLLOW BHARAT LENS` on FB).
   - Fix audio tail cutoff under `-shortest`: pad `total_frames = int(round((dur + 0.35) * capture_fps))` + `0.30s` silence tail on IG/FB (keep seamless `<=0.05s` loop on YT).
   - Mandatory **Wikimedia Commons / CC0 Multi-Query Fallback** when `image-generator` returns `HTTP 503` — strictly **6–10+ distinct visuals**, ZERO 2-image repetition!
   - Lock YouTube Shorts duration to **`28–33s`**, proven peak slots **`12:30 IST`, `18:30 IST`, `20:30 IST`** (`≥6h` gap), and Category **`27 (Education)`**.
3. **Facebook & Instagram (`scripts/meta_auto_upload.py`):**
   - Strip ALL external `http/https` URLs via regex from `upload_fb_reel()` main caption (move URL strictly to First Comment after publish) to eliminate Meta's 0-view external-link suppression!
   - Enforce native `video_state="SCHEDULED"` (`6–11h` spacing) on all FB Reels.
4. **Website Clean Static SEO URLs (`scripts/website_publish_helper.py` + `BharatLens-Web`):**
   - Pre-render real static HTML pages **`/articles/<slug>/index.html`** and **`/store/index.html`** for all 28 existing + future articles (eliminating `/#article/...` hash URLs for Google Search/Discover!).
   - Inject unique `<title>`, `<meta name="description">`, `NewsArticle` JSON-LD, and `1200×675px+` `og:image`.
   - Rebuild `sitemap.xml` with clean hash-free URLs and push to GitHub/Cloudflare.

## P1 — Within 48 Hours
5. **Store PDF `₹` Font Bug:** Fix `21.40 Lakh Cr+` → `₹1.40 Lakh Cr+` (embed `Noto Sans` / `Noto Sans Devanagari` or `INR`) across Store PDFs.
6. **X (Twitter) Language Match:** Match Tweet language with Infographic language (English+English or Hinglish+Hindi); keep 0 URLs in main thread (URL strictly in Reply).
7. **IG/FB 4-Slide Carousel Upgrade:** Upgrade static single 4:5 infographic into 4-slide swipeable Carousel format where supported.

## P2 — PENDING ADMINISTRATIVE AUTHORITY APPROVAL (Umang Kumar)
8. **X Hashtag Policy Conflict:** Gemini recommends locking **0-Hashtag** permanently vs. Article 34's **5-Tag Hybrid Split**. Awaiting Umang's final verdict.
9. **Temporary Daily Loop Cap (Art. 28):** Temporarily shift from **5 Loops/Day → 2–3 Ultra-High-Craft Loops/Day** until YT `Stayed-to-Watch ≥ 70%` & `AVD ≥ 90%`.
10. **Growth Expansion:** Launch **2 Long-Form YouTube Videos/Week (6–8 min)** linked via Shorts Related Video + **₹99 Monthly Mega Bundle** + Free 1-page UPSC summary lead magnet once Razorpay KYC approves.
