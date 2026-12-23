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
- [ ] **Dark Cinematic Theme for Shorts/Reels:** Use deep Navy / Charcoal (`#0B1120` / `#0F172A`) with subtle animated grid/noise/radial glow + crisp white typography + Gold (`#F59E0B`), Cyan (`#38BDF8`), or Emerald (`#10B981`) accents (Vox / Dhruv Rathee editorial standard). *(Note: Web Portals remain Light Theme per Governing Body rule; this Dark Cinematic rule applies to 9:16 Shorts/Reels videos!)*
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
