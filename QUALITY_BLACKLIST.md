# Project Golden Star — Zero-Repeat Quality Checklist (Article 26 Binding)

> **Constitutional Mandate (Article 26 — Latest-Instruction Supersedes):** Every error or technical flaw documented below is **permanently prohibited from recurring**. Whenever a newer section below conflicts with an older section, **the newer section automatically overrules** the older conflicting detail while keeping all non-conflicting rules intact. Verify 100% compliance at **Step 3.3** and **Step 3.4** before every release.

---

## 1. Audio & Sound Design (Zero-Tolerance Rules)
- [ ] **No Dead Pauses / Monotone Pacing:** Auto-trim all silence gaps `> 0.15s` (jump-cut audio), set brisk speed `1.10x–1.15x`, keep Shorts ultra-crisp (**30–35 seconds** target).
- [ ] **No Pronunciation Bugs:** Write English acronyms in Hindi phonetics with hyphens (e.g., `यू-एन-एस-सी`, `जी-डी-पी`, `आर-बी-आई` — NEVER raw `UNSC` that gets misread as *"यूएनएसकी"*). Always audit generated WAVs before rendering.
- [ ] **Mandatory Studio Mastering Chain:**
  1. High-Pass Filter: `80–100 Hz`
  2. Warmth & Presence EQ: `+2 dB @ 200 Hz` and `+3 dB @ 3.5–5 kHz`
  3. Compressor: `Ratio 3:1–4:1`, `Threshold -18 dB`
  4. Loudness Normalization: **`-14 LUFS`** with **`True Peak -1.0 dBTP`** (YouTube standard).
- [ ] **Cinematic BGM + Sidechain Auto-Ducking:** Use subtle Cinematic Tension / News Pulse / Dark Documentary Beat at **`-20 dB` to `-24 dB`** under voice with sidechain ducking (ducks during speech, lifts slightly in gaps) — NEVER dead silence.
- [ ] **Micro-SFX Layering on Every Animation:**
  - Number counters → Digital Counter Tick + Deep Bass Hit / Boom on peak
  - Scene transitions → Cinematic Whoosh / Whip Pan SFX
  - Card highlights → Subtle Pop / Mechanical Click
  - Rising bar charts → Rising Pitch Sweep / Riser + Impact Sound at peak

---

## 2. Visuals, Motion Graphics & Technical Bug Bans
- [ ] **No Static Slides (`> 3s` Ban):** Enforce **2–3 second Pattern Interrupts** (camera zoom `100% → 108%`, animated highlight sweep, world/region map highlights, copyright-free B-roll/real context visuals, or kinetic transitions).
- [ ] **Cartoon Floating Pen BANNED:** NEVER float a cartoon pen (`✏️`) over text/handles. Use **Smooth Highlight Glow**, **Underline Sweep Animation**, and **Dynamic Camera Zoom-in**.
- [ ] **Zero Broken Text Emojis (`IN` Flag Bug Banned):** NEVER rely on system text flag emojis in Headless Chrome/HTML renders. Embed inline **SVG / Twemoji vector icons** directly.
- [ ] **Dark Cinematic Theme for Shorts/Reels:** Use deep Navy / Charcoal (`#0B1120` / `#0F172A`) with subtle animated grid/noise/radial glow + crisp white typography + Gold (`#F59E0B`), Cyan (`#38BDF8`), or Emerald (`#10B981`) accents (Vox / Dhruv Rathee editorial standard). *(Note: Web Portals remain Light Theme per Administrative Authority rule; this Dark Cinematic rule applies to 9:16 Shorts/Reels videos!)*
- [ ] **Strict 1080×1920 YouTube Shorts Safe Zone:**
  - **Top Margin:** Keep top `220px` clear
  - **Bottom Margin:** Keep bottom `420px–480px` completely clear (never place captions behind YouTube UI!)
  - **Right Margin:** Keep right `180px` clear (Like/Comment/Share buttons)
- [ ] **Dynamic Kinetic Captions:** Show **2–4 bold words at a time** with active spoken word highlighted in yellow/green, positioned in the safe lower-middle zone (`~520px` from bottom) — NEVER 2–3 line paragraph blocks at the bottom!

---

## 3. Script, Facts & Retention Psychology
- [ ] **Explosive 0–3s Curiosity Hook:** Open with the biggest number/shock right at `0.0s` (e.g., *"192 में से 184 देश भारत के साथ!..."*).
- [ ] **100% Factual & Date Precision:**
  - Clearly distinguish **Non-Permanent vs Permanent** seats (never mix them up).
  - Always verify latest global rankings (e.g., India's updated economy rank, never outdated 5th-rank phrasing if 4th applies) and ensure **voiceover matches on-screen text 100%**.
  - Maintain consistent dates/terms across every slide (e.g., `2021–22 Term`, elected June 2020).
- [ ] **Platform-Correct CTA & Seamless Loop (NO Retention Killers):**
  - NEVER say *"Follow"* on YouTube Shorts (say *"Subscribe"* or show a silent mid-video Subscribe animation at ~25s).
  - NEVER end with slow outro lines (*"ऐसे ही सटीक डेटा के लिए..."*) that trigger instant swipes.
  - Use a **Seamless Loop** ending that connects grammatically straight back to `00:00`!
- [ ] **Debatable Comment Trigger (NO "Comment YES"):** Replace generic *"Comment YES"* with a thought-provoking debatable question + pin that exact question as the first comment immediately after upload.

---

## 4. Export & Upload Technical Standards
- [ ] **Broadcast Render Spec (YouTube Shorts):** `1080×1920` (9:16), **`60fps`** (smooth motion graphics), H.264 MP4 **`15–20 Mbps`**, Audio **`48 kHz / 320 kbps AAC`**.
- [ ] **Short Punchy Title (`<= 60 chars`):** Curiosity + primary keyword + `#shorts #geopolitics`.
- [ ] **Pinned Comment:** Immediately pin the debatable engagement question right after publishing.

---

## 5. "1 Master Video → 3 Platform-Native Viral Versions" (NEVER Upload Same File to YT, IG & FB!)
- [ ] **Universal Safe Zone (Master Edit `1080×1920`):** Keep ALL core graphics & captions inside: **Top `220px`**, **Bottom `520px`**, **Right `180px`**, **Left `60px`** clear (safe on YT `480px`, IG `420px`, and FB's heaviest `520px` UI).
- [ ] **Zero Cross-App Watermarks:** NEVER re-upload a downloaded YT/IG video. Export 3 clean native files directly from our render pipeline (optional subtle 40% opacity `@BharatLens_HQ` in top safe corner).
- [ ] **Version A — YouTube Shorts (`28–35s` | `60fps`, `15–20 Mbps`):**
  - **Seamless Loop** ending grammatically tied to `00:00` + silent Subscribe popup at ~25s (NEVER say *"Follow"*).
- [ ] **Version B — Instagram Reels (`25–35s` | `30fps` SAFE, `10–15 Mbps` Rec.709):**
  - Export at **`30fps`** (prevents IG's 60fps blur compression!).
  - Custom high-contrast **Cover Image (`1080×1920` with main text strictly inside center `1080×1350` 4:5 grid box)** — never leave a random video frame!
  - Include **1-Screen Fact Summary Value Card** (`00:25–00:30`) + `"Save & Share + Follow"` CTA (optional Keyword Comment DM trigger).
  - **Caption SEO Format:** Line 1 Hook + 4–5 extra value bullets (triggers 2–3x background replays while reading!) + **only 3–5 precise hashtags** + max 3 Topics.
  - *(Optional in-app boost: Add Trending Instrumental/News Audio `↗️` at 3–5% volume with Original Audio at 100%; keep "Upload at highest quality" ON.)*
- [ ] **Version C — Facebook Reels (`35–55s` or Modular FB Edit | `30/60fps`, `12–16 Mbps` — Native Upload!):**
  - **Upload Natively & Separately** in Meta Business Suite (do NOT blindly cross-post from IG) so FB gets its own custom thumbnail, question-first caption, and monetization tags.
  - **00:00 Mute-Friendly Opening Banner:** Bold high-contrast yellow/black Hindi banner in upper-middle frame at `00:00` (50%+ FB users scroll muted!).
  - **15–20% Larger Font Size** for Tier-2/3 small-screen readability + strong curiosity/pride hook + explicit debatable CTA (*"हाँ या नहीं — कमेंट में अपनी राय लिखें!"*).
- [ ] **Golden 15 Minutes Rule (All 3 Platforms):** Within 1 minute of publishing, post & pin the debatable question as the first comment; reply to the first 5–10 comments within 30 minutes.

---

## 6. X (Twitter) Viral Growth & Zero-Spam Playbook (Article 26 & 27 Binding)
- [ ] **ZERO Hashtags on X (`0 Hashtags` Rule):** NEVER put hashtags in X posts (even 3–5 hashtags trigger X's bot/spam suppression!). Rely on clean plain-text keywords (`India, UNSC, Veto Power, Geopolitics`) for X Search & Grok indexing.
- [ ] **No Back-to-Back Posting:** NEVER publish 2 separate posts within the same hour (they cannibalize each other's impressions). Space posts by **3–6+ hours** OR combine related ideas into a single high-dwell **Thread**.
- [ ] **Dark Mode + 1-Second Visual Shock Cards:** Design X cards on Dark Navy/Charcoal (`#0B1120`) matching our Navy + Gold brand logo, in **`16:9` (`1600×900`)** or **`4:5` (`1080×1350`)** ratio. Zero tiny white-background paragraphs, zero broken date line-wraps (`2028–29` on one line!), and updated **4th Largest Economy** facts.
- [ ] **Zero External Links in Main Tweet:** Upload **Native Video** directly on X (never paste YouTube links in main tweets — drops reach 80–90%). Put any link ONLY in the first self-reply.
- [ ] **Sharp Contrast + Debate Copy (English):** Keep X in crisp English for Global + Indian reach; open with a 4-line shock contrast and end with a polarizing debate question (never textbook bulletin phrasing).
- [ ] **The Reply & Newsjacking Growth Engine (0 → 10,000 Followers):**
  - Monitor 25–30 top Geopolitics & Data accounts (S. Jaishankar, MEA India, Sidhant Sibal, Aditya Raj Kaul, Firstpost, WION, World of Statistics, Spectator Index, Global Index, UN, etc.) via Private List.
  - **Golden 10-Minute Rule:** Reply within 5–10 minutes of major breaking tweets with **2 lines of sharp data + clean Bharat Lens Data Card** (NEVER generic *"Great point"*).
  - **Daily Mandatory X Engagement Quota:** **20–40** thoughtful, original, data-backed replies/quote-tweets per day (spaced naturally to prevent new-account shadowban). *(IG: optional ~10 comments; FB: optional.)*
  - **Profile Polish:** Authority Bio + flagship 5-tweet **Pinned Thread** + unified Dark Navy & Gold banner/cards.

---

## 7. Loop 2 Postmortem — Center-Layout, Soft-SFX & Viral Documentary Standards (Article 26 Binding)
- [ ] **100% Horizontally Centered Layout (NO Off-Center Left Shift):** Center main cards & captions horizontally (`left: 70px; right: 70px;`). Keep primary card focal area in upper-middle **18%–58%** height (above right-side buttons) and keep caption width **`<= 70%` centered** so right UI never overlaps.
- [ ] **Eliminate 60% Dead Space:** Scale main card width & typography **20–25% larger** so visuals dominate mobile screens.
- [ ] **100% Inline SVG Icons (ZERO System Emojis in Video HTML):** NEVER use raw `🔔`, `🤝`, or `🇮🇳` emoji glyphs in Chromium video renders (they break or look like warning icons/blurry blobs). Always embed clean inline **SVG** icons (`▶` Play / Bell SVG, glowing connector line, SVG flags).
- [ ] **Caption Word Spacing (`gap: 14px` / `margin-right: 0.28em`):** Guarantee generous spacing between every `<span>` word so active scaled yellow words NEVER collide (`बड़ी अर्थव्यवस्था`, `दिया इतिहास`).
- [ ] **No Duplicate Floating Progress Bar:** Do NOT float a thick progress bar under captions (YouTube already renders one at bottom); either omit or use a subtle `3px` bar docked to the card edge. Keep English/Hindi clean (`Dairy & Agriculture`, never awkward `व`).
- [ ] **Fix Harsh/Irritating Slide-Change SFX & Audible BGM:**
  - Keep ALL transition SFX (`whoosh`, `riser`) **`-10 dB` to `-12 dB` below voice** (silky low-pass-filtered soft air sweep, ZERO harsh white-noise friction, NEVER overpowering speech!).
  - Maintain an **actually audible Dark Documentary / News Pulse BGM** (`-19 dB` to `-21 dB`, gentle `ratio=3` sidechain ducking so it never drops into dead silence) + clean **Deep Sub-Bass Boom** on major stat locks.
  - **Exact Acronym Phonetics:** Always write `जी-सेवन` (never `जी-सात`), `सीपा` (never `सी-पी-ए`), and natural phrasing (`भारत और यूरोप की फ्री ट्रेड डील`, never mashed acronyms).
- [ ] **Staggered Micro-Animations + 20% Opacity Documentary Backdrop:**
  - Reveal sector/deal cards **one-by-one** synced to exact voice cues (never freeze 4 cards together for 4s).
  - Add estimated GDP figures (`$30T`, `$19T`, `$4.7T`) + tiny SVG flags on ranking bars.
  - Layer a subtle **15–22% opacity** animated map/trade-corridor/documentary backdrop behind the dark navy tint + continuous slow zoom (`1.00 → 1.05`).
- [ ] **Credibility, 10/10 Loop & On-Screen Comment Trigger:**
  - Zero stat conflation (e.g., `$24T` = India–EU combined market, NEVER attribute to G7's `$50T+`).
  - Add subtle `12px` grey **Source Tag** on every major data card (`Data: Commerce Ministry / IMF`).
  - Match final card text 100% to spoken loop line + leave **`0.08s` clean breath tail** so the last word never clips.
  - Include a clear **on-screen debatable question** matching the Pinned Comment (`क्या अब China का विकल्प बनेगा भारत? 💬 हाँ / नहीं`).

---

## 8. Loop 3 Forensic Audit & 10M+ Viral Blueprint (SUPERSEDES Conflicting Earlier Rules!)
- [ ] **CRITICAL — ZERO Self-Viewing Trap:** NEVER leave a newly published YouTube Short playing/looping in our PC browser tab (`92.5%` PC watch time / artificial `3:18` AVD corrupts YouTube analytics!). Always preview videos locally BEFORE uploading; after publishing & posting the first comment, **pause/navigate away** from the Shorts player immediately (open Channel Shorts grid instead of auto-looping player!).
- [ ] **40% Real B-Roll + 60% Minimal Data Card Hybrid (Kill "100% Text-Card Syndrome"):** Layer topic-relevant copyright-free real video/photo B-Roll (rocket launches, sea recovery, defense jets, maps, factories from Pexels/Pixabay/Wikimedia/ISRO public media) at `100%` screen under a **`55%–65%` dark navy (`#070D19`) overlay**. Keep data cards ultra-minimal (**big numbers + max 4–6 words**, upper-middle `20%–58%` height, continuous `1.00 → 1.06` zoom).
- [ ] **Borderless Extra-Bold Kinetic Captions *(OVERRULES earlier boxed captions)*:** Remove the yellow-bordered outer box completely! Render clean **borderless Extra-Bold white text** with soft black drop-shadow and `#FACC15` / `#22C55E` active word pop at **`65%–74%` height** (safely above `480px–520px` bottom UI).
- [ ] **28–34s High-Voltage Pacing + 2–2.5s Pattern Interrupts + 100% Audio-Visual Match:**
  - Open at `0.0s` with a real visual shock + comparative hook (e.g., *"रूस, अमेरिका, चीन के बाद — अब भारत!"*).
  - ZERO unspoken jargon on screen (`LPSC`, `CMUS`, `HS200`) — show ONLY simple Hindi words matching the voiceover!
  - Show **only ONE debatable question** per video, clearly visible for **`4–4.5 seconds`** before the seamless loop cut.
  - Exact phonetic splits: `स्पेस-फ्लाइट` (or `अंतरिक्ष यान`), `जी-वन मिशन`, `एल-वी-एम-थ्री`.
- [ ] **12-Step Zero-Mistake YouTube Upload SOP:**
  - **SEO Filename** before upload (e.g., `ISRO-Vyommitra-Robot-Gaganyaan-Hindi.mp4`).
  - **Link Related Video** on every new Short (point to our best previous Short!).
  - **Title `<= 55–60 chars`** (curiosity + keyword + max 2 hashtags); **Description:** 2 natural search lines + **3–5 hashtags**; **8–10 focused tags**; **Video Language = Hindi** + fixed Category (**Education**).
  - **Peak IST Windows & 48-Hour No-Delete Rule:** Aim for `8:00 AM`, `1:30 PM`, or `7:30 PM IST` (optional Unlisted 10–15 min processing); NEVER delete a low-view Short within 48–72 hours.
- [ ] **Subscriber Conversion & 10-Day High-Viral Topic Bank (Brand Lock: `India's Global Power — Geopolitics • Economy • Space & Defense`):**
  - Use **2-Part Cliffhanger Series** every 2–3 days to convert viewers into subscribers.
  - Queued High-Viral Topics: (1) Gaganyaan 4 Astronauts Training, (2) ISRO Vyommitra Robot, (3) India vs China 2027 Economy, (4) AMCA 5th-Gen Stealth Fighter, (5) India–EU FTA 5 Cheaper Items, (6) 5 Veto Nations vs India, (7) BrahMos-2 Hypersonic, (8) UPI vs Visa/Mastercard, (9) ISRO Cheapest Mission vs NASA, (10) Top-3 Economies by 2030.


---

## 9. Loop 4 Forensic Audit & Human Voice Mastery Blueprint (Administrative Authority Audit PDF #4 — 24 Dec 2026) — MANDATORY FROM DAY 2!

*(Score Progression: Cycle 1 `5.1/10` → Loop 2 `5.4/10` → Loop 3 `5.9/10` → **Loop 4 `5.95/10` (+0.05 ↑)** | Under Article 26 Latest-Rule Precedence, all technical fixes below are **MANDATORY**; any pre-defined 30-day roadmap / algorithm plan in the PDF is **OPTIONAL / Advisory** and may be modified or overridden verbally or in writing by the Administrative Authority at any time.)*

### 9.1 Critical Rendering & Code Glitch Fixes (ZERO TOLERANCE)
1. **Zero Scene-Gap / Caption Flash Glitch (`00:04` & `00:15` Bug Permanently Eliminated):**
   - NEVER use `scenes.find(s => t >= s.start && t < s.end) || scenes[scenes.length - 1]` — any 1–2 frame gap flashes the final scene & caption!
   - **Fix:** Always enforce continuous timeline boundaries (`scene[i].end = scene[i+1].start` with zero gap) AND fallback to `null` or previous scene (NEVER `scenes[scenes.length - 1]`).
2. **English-Hindi Caption Word Spacing (`Half-Humanoidरोबोट` Bug Eliminated):**
   - Always enforce `display: flex; flex-wrap: wrap; justify-content: center; gap: 0.3em;` on caption containers and verify explicit spaces between every English and Hindi token.

### 9.2 Mandatory Phonetic Pre-Processor & Human-Voice Engineering
3. **Separate Display Text vs. Spoken TTS Text (Mandatory Phonetic Dictionary in Code):**
   - `G1 मिशन` → **`जी-वन मिशन`** (NEVER "जीवन मिशन")
   - `AI रोबोट` → **`ए-आई रोबोट`** (NEVER "आई रोबोट")
   - `Half-Humanoid` → **`हाफ़... ह्यूमनॉइड`** (NEVER "हाफ़्यूमनॉइड")
   - `व्योममित्र` → **`व्योम-मित्र`**
   - `ISRO / DRDO / UNSC` → **`इसरो / डी-आर-डी-ओ / यू-एन-एस-सी`**
   - **Zero Bookish Hindi ("व"):** Replace `"ऑक्सीजन व तापमान"` → **`"ऑक्सीजन और टेम्परेचर"`**; use conversational, spoken Hindi only.
4. **Line-by-Line Natural Pacing + Punctuation Engineering:**
   - Synthesize 1 sentence per call with explicit dramatic micro-pauses (`0.10s–0.30s`) before shock facts, using `...` for suspense pauses and `—` for emphasis.
   - *(Voice Realism Upgrades available on Administrative Authority order: User's own raw voice via Speech-to-Speech / Adobe Podcast Enhance at 65–75% strength, OR upgraded neural TTS).*
5. **Studio FFmpeg Mastering & Rhythmic BGM/SFX Pipeline:**
   - **Voice Chain:** `highpass=f=85, equalizer=f=180:t=q:w=1.2:g=2.5, equalizer=f=350:t=q:w=1.5:g=-2.5, equalizer=f=3800:t=q:w=1.2:g=3.0, acompressor=threshold=-18dB:ratio=3:attack=10:release=80:makeup=3dB, loudnorm=I=-14:TP=-1.0:LRA=7` (150–220Hz studio warmth + crisp presence).
   - **Rhythmic BGM (`-21dB`):** Replace flat static drone with `105–120 BPM` Cinematic Sci-Fi Pulse / Dark Documentary Tick Beat + Sidechain Auto-Ducking (`threshold=0.02:ratio=4:attack=20:release=250`).
   - **Targeted SFX:** Space Whoosh + Low Rumble at `00:00`, Servo/Mechanical Click on key reveal, Crisp UI Ticks on bullet items, Deep Sub-Bass Boom (`-10dB`) on major milestone/date.

### 9.3 Visual Authenticity & 3–4 Second Shot Rotation
6. **Frame-1 (`00:00`) Hero Subject Hook:** Frame 1 MUST show the exact hero subject being spoken about (e.g., Robot close-up when talking about a robot — NEVER a generic rocket!).
7. **Zero Fact-Visual Contradiction:** NEVER show a legged robot while text says `0 LEGS`, and NEVER show a SpaceX capsule for ISRO Gaganyaan! Use authentic/accurate visuals matching the exact Indian subject.
8. **3–4 Second Background Rotation (6–7 Distinct Shots per 26s Video):** Never hold one background static for 10 seconds! Rotate visuals every `3.5–4.0s` with Ken Burns zoom (`scale 1.00 -> 1.08`).

### 9.4 Pre-Publish 10-Point Master Checklist & Publishing SOP
9. **Unlisted 15-Minute Indexing Window (when schedule permits):** Upload as `Unlisted` for ~15 minutes so YouTube indexes audio & on-screen text before switching `Public` (or `11.A Immediate Launch` when ordered).
10. **Two-Sided Debatable Question + Next-Part Cliffhanger Pin Comment** + **Related Video Cross-Linking** + **48-Hour No-Delete Rule** + **Zero Self-Viewing Trap**.
11. **Optional 30-Day Scaling Roadmap (Advisory Only):** Any 30-day schedule / algorithm roadmap in Audit PDF #4 is strictly **OPTIONAL** and subject to Administrative Authority's verbal or written modifications at any time.

---

## 10. DAY 3 BREAKOUT GROWTH PROTOCOL — YOUTUBE ANTI-STUCK & X FOLLOWER ENGINE (25 DEC 2026)
*(Enacted under Administrative Authority Freehand Grant — 25 Dec 2026, following Day 3 Live Analytics Audit)*

### 10.1 YouTube Shorts Anti-Stuck Protocol (`42.8%` → `70%+` Stayed-to-Watch)
1. **00:00 Instant Visual Shock (Zero Fade-In / Zero Silence):** Voice MUST start by `0.05s` with a crisp sub-bass/whoosh hit and full-brightness hero subject + giant 2–3 word bold shock stat (`₹15,000 Cr`, `MACH 8`, `0% CHANCE`). Never waste 1 second on slow intros or logo reveals.
2. **2.5–3.2 Second Pattern Interrupts:** Every `2.5–3.2s`, trigger a distinct visual shot change, kinetic zoom-snap, or bold data counter card so the viewer's eye stays locked past the critical `00:03` swipe zone.
3. **24–33 Second Tight Pacing:** Keep Shorts punchy (`24–33s`) with a seamless loop ending (`...और यही वजह है कि` → loops into Frame 1) to push Average View Duration above `105%–130%`.
4. **Anti-Cannibalization Upload Spacing (2.5–4 Hours Apart):** Never publish two YouTube Shorts back-to-back within 60 minutes on a new channel (uploading BrahMos-2 right after AMCA throttled its initial Shorts Feed test to `1 view`). When running multiple loops back-to-back, use `youtube_auto_upload.py` native scheduling (`publishAt`) spaced **3 hours apart** so every Short receives a dedicated Shorts Feed test wave!

### 10.2 X (Twitter) Breakout Protocol — SUPERSEDED & UPGRADED BY ARTICLE 34 (26 DEC 2026)
5. **Mandatory Visual-First + 5-Tag Hybrid Split Rule (Overrules Old 0-Hashtag Rule via Art. 26):** Every original X post MUST attach a high-contrast **4:5 Dark Navy Infographic** or **Native 25–30s Video** (120–180 char high-emotion hook on Tweet 1, zero plain-text threads). Bottom of Tweet 1: **1–2 Live India Trending/Emotion Hashtags** (zero inline tags). Reply #1: **3–4 Niche Topic-Specific Trending Hashtags** + optional 2-Option Debate Poll.
6. **Zero-Link Tweet 1 & 6-Hour Anti-Burst Spacing:** Never put external URLs in Tweet 1; place `bharatlenshq.com` strictly in the final self-reply. Cap original broadcasts at **2/day** (Days 4–7: `08:30` & `20:30 IST`, ≥6h apart).
7. **Cold-Start Graph & Daily Data Replies:** Stagger-follow 10–15 verified Indian handles/day (up to 35–45 total), post **8–10 zero-link high-value data replies + 2 QTs/day**, keep flagship visual thread pinned, and mirror **6-hour+ native scheduling spacing** across YouTube, Facebook (`--fb-schedule-unix`), and Instagram!

### 10.3 Instagram Reels Meta Graph API Zero-Fail Encoding Spec (25 Dec 2026)
8. **NEVER Export `yuvj420p` or `>4.5 Mbps` for Instagram Reels:** Piping PNG frames into FFmpeg without `-pix_fmt yuv420p` creates `yuvj420p` (JPEG full-range YUV), and CRF-only renders can spike above `5 Mbps` — causing Meta Graph API container `status_code: ERROR` (code `2207027` / `9007`).
9. **Mandatory First-Try IG Reels FFmpeg Flag Set:** Always encode IG Reels with `-c:v libx264 -profile:v main -level 4.0 -vf "scale=in_range=full:out_range=tv,format=yuv420p" -pix_fmt yuv420p -color_range tv -r 30 -g 60 -b:v 4000k -maxrate 4400k -bufsize 8800k -c:a aac -ac 2 -ar 48000 -b:a 128k -movflags +faststart` and upload via direct Meta Resumable Upload (`meta_auto_upload.py --ig-reel-file`).

---

## 11. DIRECTIVE #01 PERMANENT QUALITY BANS (ENACTED 26 DEC 2026 — ZERO TOLERANCE)
1. **PERMANENT BAN ON `"रुकिए!"` HOOK:** Never open any Short/Reel with `"रुकिए!"`. Open directly with a 0–3s Curiosity / Visual-Marvel hook.
2. **BAN `< 6` DISTINCT 9:16 VISUALS / 2-PHOTO REUSE:** Strictly **6–10+ distinct 9:16 visuals** per Short. When `image-generator` returns `HTTP 503`, run mandatory Wikimedia Commons / CC0 Multi-Query Fallback before rendering.
3. **BAN RED YOUTUBE `SUBSCRIBE` PILL ON IG & FB:** Gate red `▶ SUBSCRIBE • BHARAT LENS` strictly to `MODE === 'yt'`. IG MUST display `FOLLOW @BHARATLENS_HQ`; FB MUST display `FOLLOW BHARAT LENS`.
4. **BAN EXTERNAL `http/https` URLs IN FACEBOOK REEL MAIN CAPTION:** `scripts/meta_auto_upload.py` regex-strips all URLs from `upload_fb_reel()` main description; website links go strictly in **First Comment** (eliminates Meta 0-view suppression).
5. **BAN HASH-ONLY `/#article/` SEO URLs:** Always pre-render clean static HTML pages (`/articles/<slug>/index.html` & `/store/index.html`) + hash-free `sitemap.xml` via `scripts/website_publish_helper.py`.
6. **ENFORCE `Noto Sans` RUPEE GLYPH IN ALL STORE PDFs:** Embed `Noto Sans` in Store PDF CSS so `₹` NEVER renders as `2` (e.g., `21.40` bug permanently fixed to `₹1.40`).
7. **BAN BOOKISH HINDI DECIMALS & FLAT `+25%` SWARA VOICE:** Use `hi-IN-MadhurNeural` (`+10%..+14%` dynamic prosody) + `phonetic_hinglish()` (`पॉइंट / परसेंट`, zero `दशमलव / प्रतिशत`) + `pad_tail_sec=0.30` on IG/FB to prevent `-shortest` audio clipping.
8. **X (TWITTER) 0-HASHTAG & LANGUAGE-MATCH LOCK:** Permanently 0 hashtags in X threads; match tweet language with infographic language (EN+EN or Hinglish+HI); URL strictly in separate Reply.
