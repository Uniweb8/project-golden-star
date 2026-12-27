"""
Project Golden Star — Day 6 Loop 5 PRODUCTION MASTER (Cycle #26 — Final Loop of Day 6 = 5/5!)
Topic: India's ₹20,000 Cr ($2.4B) Bharat SMR Nuclear Energy Mission (100 GW by 2047) & 2,843 km Dedicated Freight Corridors
BRAND-NEW ANTI-AI THEME: "Editorial Cyber-Emerald + Animated Live Scale Comparison Bar"
  - Distinct Deep Slate-Emerald (#031412) + Electric Mint (#10B981) + Cyan (#22D3EE) broadcast look
  - Animated Live Scale Bar on Frame 0 (8.1 GW -> 100 GW Nuclear Jump!) so viewers FEEL the 12x scale in 0.5s
  - Cartesia sonic-3 (Anuj 1.10x), ZERO 'शू' whoosh SFX, 2-pass -14.0 LUFS stereo, Single-Pass Fast Render!
"""
import base64, json, os, re, subprocess, requests
import numpy as np
import soundfile as sf
from PIL import Image
from playwright.sync_api import sync_playwright

PROJ = r"C:\Users\HP\.gemini\antigravity\scratch\Project-Golden-Star"
BGS = os.path.join(PROJ, "workspace", "day6_loop5", "bgs_clean")
D5_BR = os.path.join(PROJ, "workspace", "day5_loop3", "broll")
D6L1_BG = os.path.join(PROJ, "workspace", "day6_loop1", "bgs")
CFG = json.load(open(os.path.join(PROJ, ".secrets", "cartesia_config.json"), encoding="utf-8"))
WORK = os.path.join(PROJ, "workspace", "day6_loop5", "prod_v5")
OUT_DIR = os.path.join(PROJ, "workspace", "05_finished_good", "day6_loop5")
os.makedirs(WORK, exist_ok=True)
os.makedirs(OUT_DIR, exist_ok=True)
SR = 48000

BG_SOURCES = [
    os.path.join(BGS, "s2_power_grid.jpg"),       # S1: High-Voltage National Power Grid at Sunset
    os.path.join(BGS, "s3_clean_tech.jpg"),       # S2: Precision Reactor & AI Data-Center Tech
    os.path.join(BGS, "s1_nuclear_energy.jpg"),   # S3: Clean Zero-Carbon Baseload Power Expansion
    os.path.join(BGS, "s4_freight_port.jpg"),     # S4: High-Volume Logistics & Dedicated Freight Hub
    os.path.join(D6L1_BG, "bg5_india_port.jpg"),  # S5: Indian Maritime & Freight Export Corridor
    os.path.join(D5_BR, "bg_6_india_map.jpg"),    # S6: India 2047 Energy & Logistics Superpower
]

SCENES = [
    {
        "scene": 1,
        "spoken": "भारत अपनी परमाणु ऊर्जा क्षमता को बारह गुना बढ़ाकर सौ गीगावॉट करने जा रहा है! बीस हज़ार करोड़ के भारत स्मॉल मॉड्यूलर रिएक्टर मिशन का पूरा प्लान देखिए।",
        "caption": "भारत अपनी Nuclear Power 12x बढ़ाकर 100 GW करने जा रहा है! ₹20,000 Cr Bharat SMR Mission!",
    },
    {
        "scene": 2,
        "spoken": "आज भारत के पास आठ गीगावॉट न्यूक्लियर पावर है, लेकिन दो हज़ार तैंतीस तक पाँच स्वदेशी स्मॉल मॉड्यूलर रिएक्टर देश में चालू हो जाएँगे।",
        "caption": "आज 8.1 GW → 2033 तक 5 स्वदेशी Bharat Small Modular Reactors (SMRs) चालू होंगे!",
    },
    {
        "scene": 3,
        "spoken": "ये कॉम्पैक्ट रिएक्टर सीधे स्टील प्लांट्स, ए-आई डेटा सेंटर्स और पुराने कोयला संयंत्रों को चौबीसों घंटे ज़ीरो-कार्बन बिजली देंगे।",
        "caption": "AI Data Centers, Steel Plants और पुराने Coal Plants को 24/7 Zero-Carbon Clean Power!",
    },
    {
        "scene": 4,
        "spoken": "उधर दो हज़ार आठ सौ तैंतालीस किलोमीटर लंबे डेडिकेटेड फ्रेट कॉरिडोर पर डबल-स्टैक इलेक्ट्रिक मालगाड़ियाँ सौ की रफ़्तार से दौड़ रही हैं।",
        "caption": "2,843 km Dedicated Freight Corridors (₹1.24 Lakh Cr) — 100 km/h Double-Stack Electric Freight!",
    },
    {
        "scene": 5,
        "spoken": "इससे भारत की लॉजिस्टिक्स कॉस्ट जी-डी-पी के तेरह प्रतिशत से घटकर आठ प्रतिशत पर आ रही है — यानी हर साल लाखों करोड़ की सीधी बचत।",
        "caption": "Logistics Cost 13% से घटकर 8% of GDP — हर साल भारतीय अर्थव्यवस्था को लाखों करोड़ की बचत!",
    },
    {
        "scene": 6,
        "spoken": "क्या सौ गीगावॉट न्यूक्लियर पावर भारत को दुनिया की सबसे बड़ी ग्रीन मैन्युफैक्चरिंग महाशक्ति बनाएगी? कमेंट में बताइए, क्योंकि अब...",
        "caption": "क्या 100 GW Nuclear Power भारत को #1 Green Manufacturing Hub बनाएगी? कमेंट में बताइए, क्योंकि अब...",
    },
]


def prepare_bg_uris():
    uris = []
    for i, src in enumerate(BG_SOURCES, 1):
        im = Image.open(src).convert("RGB")
        tw, th = 1080, 1920
        iw, ih = im.size
        if iw / ih > tw / th:
            nw = int(ih * tw / th); left = (iw - nw) // 2
            im = im.crop((left, 0, left + nw, ih)).resize((tw, th), Image.LANCZOS)
        else:
            nh = int(iw * th / tw); top = (ih - nh) // 2
            im = im.crop((0, top, iw, top + nh)).resize((tw, th), Image.LANCZOS)
        dst = os.path.join(WORK, f"bg_{i}.jpg")
        im.save(dst, "JPEG", quality=92)
        uris.append("data:image/jpeg;base64," + base64.b64encode(open(dst, "rb").read()).decode("ascii"))
    return uris


def synth_cartesia_110():
    raw_dir = os.path.join(WORK, "cartesia_110")
    os.makedirs(raw_dir, exist_ok=True)
    url = "https://api.cartesia.ai/tts/bytes"
    headers = {"X-API-Key": CFG["api_key"], "Cartesia-Version": CFG["api_version"], "Content-Type": "application/json"}
    voice_id = CFG["voices"]["anuj"]["id"]
    parts, meta_lines = [], []
    cur_t = 0.0
    for sc in SCENES:
        idx = sc["scene"]
        raw_wav = os.path.join(raw_dir, f"s{idx}_raw.wav")
        clean_wav = os.path.join(raw_dir, f"s{idx}_clean.wav")
        if not (os.path.exists(raw_wav) and os.path.getsize(raw_wav) > 5000):
            spd = 1.12 if idx == 1 else (1.07 if idx == 6 else 1.10)
            payload = {
                "model_id": CFG.get("default_model", "sonic-3"),
                "transcript": sc["spoken"],
                "voice": {"mode": "id", "id": voice_id},
                "language": "hi",
                "generation_config": {"speed": spd},
                "output_format": {"container": "wav", "encoding": "pcm_s16le", "sample_rate": SR},
            }
            r = requests.post(url, headers=headers, json=payload, timeout=45)
            if r.status_code != 200:
                payload.pop("generation_config", None)
                r = requests.post(url, headers=headers, json=payload, timeout=45)
                if r.status_code != 200:
                    raise RuntimeError(f"Cartesia scene {idx} failed {r.status_code}: {r.text[:300]}")
            open(raw_wav, "wb").write(r.content)
            print(f"[CARTESIA {spd}x] Scene {idx} OK ({len(r.content)//1024} KB)", flush=True)
        subprocess.run([
            "ffmpeg", "-y", "-v", "warning", "-i", raw_wav,
            "-af", "silenceremove=start_periods=1:start_duration=0.02:start_threshold=-45dB:stop_periods=-1:stop_duration=0.22:stop_threshold=-44dB,aresample=48000",
            "-ac", "1", "-ar", "48000", clean_wav
        ], check=True)
        y, _ = sf.read(clean_wav, dtype="float32")
        if y.ndim > 1: y = y.mean(axis=1)
        dur = len(y) / SR
        meta_lines.append({"scene": idx, "start": round(cur_t, 3), "end": round(cur_t + dur, 3), "text": sc["caption"]})
        parts.append(y)
        cur_t += dur
        if idx < len(SCENES):
            gap = np.zeros(int(0.08 * SR), dtype=np.float32)
            parts.append(gap)
            cur_t += 0.08
    full_v = np.concatenate(parts)
    voice_wav = os.path.join(WORK, "voice_only.wav")
    sf.write(voice_wav, np.clip(full_v, -0.95, 0.95), SR)
    total_dur = len(full_v) / SR
    meta_lines[-1]["end"] = round(total_dur, 3)
    open(os.path.join(WORK, "timeline.json"), "w", encoding="utf-8").write(json.dumps({"voice": "Cartesia sonic-3 (Dynamic 1.12/1.10/1.07x)", "total_dur": round(total_dur, 3), "lines": meta_lines}, ensure_ascii=False, indent=2))
    print(f"[AUDIO] Cartesia Dynamic (0 whoosh) | Total Duration = {total_dur:.2f}s", flush=True)
    return voice_wav, total_dur, meta_lines


def master_silky_2pass(voice_wav, total_dur, pad_tail_sec, out_wav):
    eff = total_dur + pad_tail_sec
    v_in = voice_wav
    if pad_tail_sec > 0:
        y, _ = sf.read(voice_wav, dtype="float32")
        y = np.concatenate([y, np.zeros(int(pad_tail_sec * SR), dtype=np.float32)])
        v_in = out_wav + ".vpad.wav"
        sf.write(v_in, np.clip(y, -0.95, 0.95), SR)
    n = int((eff + 0.05) * SR)
    t = np.arange(n, dtype=np.float32) / SR
    bgm = (
        0.10 * np.sin(2 * np.pi * 110.0 * t) +
        0.06 * np.sin(2 * np.pi * 164.81 * t) +
        0.05 * np.sin(2 * np.pi * 220.0 * t) * (0.85 + 0.15 * np.sin(2 * np.pi * 0.25 * t)) +
        0.04 * np.sin(2 * np.pi * 261.63 * t) * (0.85 + 0.15 * np.cos(2 * np.pi * 0.20 * t))
    )
    edge = int(0.02 * SR)
    bgm[:edge] *= np.linspace(0, 1, edge, dtype=np.float32)
    bgm[-edge:] *= np.linspace(1, 0, edge, dtype=np.float32)
    bgm_wav = out_wav + ".bgm.wav"
    sf.write(bgm_wav, np.clip(bgm, -0.95, 0.95), SR)
    pre_mix = out_wav + ".pre.wav"
    subprocess.run([
        "ffmpeg", "-y", "-v", "warning", "-i", v_in, "-i", bgm_wav,
        "-filter_complex", (
            f"[0:a]highpass=f=75,equalizer=f=180:t=q:w=1.2:g=1.6,equalizer=f=3600:t=q:w=1.2:g=2.0,asplit=2[v_sc][v_mix];"
            f"[1:a]atrim=0:{eff:.3f},volume=-24dB[bgm_lvl];"
            f"[bgm_lvl][v_sc]sidechaincompress=threshold=0.025:ratio=3.0:attack=30:release=300[bgm_duck];"
            f"[v_mix][bgm_duck]amix=inputs=2:duration=first:dropout_transition=1:normalize=0"
        ),
        "-ar", str(SR), "-ac", "2", pre_mix
    ], check=True)
    p1 = subprocess.run(["ffmpeg", "-y", "-i", pre_mix, "-af", "loudnorm=I=-14:TP=-1.2:LRA=7:print_format=json", "-f", "null", "-"], capture_output=True, text=True)
    m = re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", p1.stderr, re.S)
    if m:
        st = json.loads(m.group(0))
        ln_f = f"loudnorm=I=-14:TP=-1.2:LRA=7:measured_I={st['input_i']}:measured_TP={st['input_tp']}:measured_LRA={st['input_lra']}:measured_thresh={st['input_thresh']}:offset={st['target_offset']}:linear=true"
    else:
        ln_f = "loudnorm=I=-14:TP=-1.2:LRA=7"
    subprocess.run(["ffmpeg", "-y", "-v", "warning", "-i", pre_mix, "-af", ln_f, "-ar", str(SR), "-ac", "2", out_wav], check=True)


def build_html(bg_uris, meta_lines, total_dur):
    scenes_js = []
    for i, ln in enumerate(meta_lines):
        words = [w for w in ln["text"].split() if w not in ("—", "-", "|")]
        weights = [max(2, len(w.strip(".,!?:"))) for w in words]
        w_sum = sum(weights); cum = 0.0; w_objs = []
        for w, wt in zip(words, weights):
            s_f = cum / w_sum; cum += wt; e_f = cum / w_sum
            w_objs.append({"w": w, "s": round(s_f, 4), "e": round(e_f, 4)})
        scenes_js.append({"scene": ln["scene"], "start": ln["start"], "end": ln["end"], "bg": bg_uris[i], "words": w_objs})

    # BRAND-NEW CYBER-EMERALD EDITORIAL THEME + ANIMATED SCALE COMPARISON BARS!
    return f"""<!DOCTYPE html><html lang="hi"><head><meta charset="UTF-8" />
<link href="https://fonts.googleapis.com/css2?family=Outfit:wght@700;800;900&family=Noto+Sans+Devanagari:wght@700;800;900&display=swap" rel="stylesheet" />
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #031412; color: #FFF; font-family: 'Outfit', 'Noto Sans Devanagari', sans-serif; }}
  #bg-layer {{ position: absolute; inset: 0; overflow: hidden; }}
  #bg-img {{ width: 100%; height: 100%; object-fit: cover; filter: brightness(0.55) contrast(1.16) saturate(1.18); }}
  #emerald-wash {{ position: absolute; inset: 0; background: linear-gradient(180deg, rgba(3,20,18,0.72) 0%, rgba(3,20,18,0.22) 38%, rgba(3,20,18,0.82) 72%, rgba(3,20,18,0.97) 100%); }}
  #top-bar {{ position: absolute; top: 215px; left: 72px; right: 175px; display: flex; justify-content: space-between; align-items: center; border-bottom: 2px solid rgba(16,185,129,0.45); padding-bottom: 14px; }}
  .brand-pill {{ display: inline-flex; align-items: center; gap: 10px; font-size: 22px; font-weight: 900; letter-spacing: 2.2px; color: #A7F3D0; }}
  .dot {{ width: 12px; height: 12px; border-radius: 3px; background: #10B981; box-shadow: 0 0 16px #10B981; }}
  .desk-tag {{ font-size: 18px; font-weight: 800; color: #22D3EE; letter-spacing: 1.4px; }}
  #stage {{ position: absolute; top: 325px; left: 72px; right: 175px; height: 820px; display: flex; flex-direction: column; justify-content: center; }}
  .c-scene {{ display: none; width: 100%; }}
  .c-scene.show {{ display: flex; flex-direction: column; align-items: flex-start; text-align: left; }}
  .kicker {{ display: inline-block; background: #10B981; color: #021512; font-size: 22px; font-weight: 900; padding: 7px 18px; border-radius: 6px; letter-spacing: 1.5px; margin-bottom: 16px; }}
  .mega {{ font-size: 132px; font-weight: 900; line-height: 0.96; color: #FFFFFF; text-shadow: 0 10px 36px rgba(0,0,0,0.9); }}
  .mint {{ color: #34D399; }}
  .cyan {{ color: #22D3EE; }}
  .sub {{ font-size: 32px; font-weight: 800; color: #E2E8F0; letter-spacing: 1px; margin-top: 14px; }}
  /* Animated Scale Bar Card */
  .scale-card {{ width: 100%; margin-top: 28px; background: rgba(2,21,18,0.82); border: 1.5px solid rgba(52,211,153,0.45); border-left: 6px solid #10B981; border-radius: 14px; padding: 22px 24px; }}
  .bar-row {{ margin-bottom: 14px; }}
  .bar-row:last-child {{ margin-bottom: 0; }}
  .bar-lbl {{ display: flex; justify-content: space-between; font-size: 22px; font-weight: 800; color: #CBD5E1; margin-bottom: 7px; }}
  .bar-track {{ width: 100%; height: 22px; background: rgba(255,255,255,0.12); border-radius: 99px; overflow: hidden; }}
  .bar-fill {{ height: 100%; border-radius: 99px; }}
  #progress-line {{ position: absolute; top: 0; left: 0; height: 8px; background: linear-gradient(90deg, #10B981, #22D3EE); width: 0%; z-index: 20; }}
  #caption-zone {{ position: absolute; bottom: 525px; left: 72px; right: 175px; display: flex; flex-wrap: wrap; justify-content: flex-start; align-items: center; row-gap: 10px; column-gap: 18px; text-align: left; background: rgba(3,20,18,0.62); border-left: 5px solid #22D3EE; padding: 18px 22px; border-radius: 12px; }}
  .w {{ font-size: 48px; font-weight: 900; line-height: 1.24; color: #F8FAFC; display: inline-block; }}
  .w.active {{ color: #34D399; transform: scale(1.06); text-shadow: 0 0 22px rgba(52,211,153,0.55); }}
</style></head><body>
  <div id="progress-line"></div>
  <div id="bg-layer"><img id="bg-img" src="" alt="" /></div>
  <div id="emerald-wash"></div>
  <div id="top-bar">
    <div class="brand-pill"><span class="dot"></span><span>BHARAT LENS HQ</span></div>
    <div class="desk-tag">ENERGY &amp; LOGISTICS BRIEF</div>
  </div>
  <div id="stage">
    <div id="cs1" class="c-scene show">
      <div class="kicker">BHARAT SMR NUCLEAR MISSION • ₹20,000 Cr</div>
      <div class="mega"><span class="mint">100 GW</span></div>
      <div class="sub">12× NUCLEAR POWER JUMP BY 2047!</div>
      <div class="scale-card">
        <div class="bar-row"><div class="bar-lbl"><span>TODAY (2026)</span><span>8.1 GW</span></div><div class="bar-track"><div class="bar-fill" style="width:12%;background:#64748B;"></div></div></div>
        <div class="bar-row"><div class="bar-lbl"><span style="color:#34D399;">TARGET 2047 (12×)</span><span style="color:#34D399;">100 GW</span></div><div class="bar-track"><div id="bar-s1" class="bar-fill" style="width:92%;background:linear-gradient(90deg,#10B981,#22D3EE);"></div></div></div>
      </div>
    </div>
    <div id="cs2" class="c-scene">
      <div class="kicker" style="background:#22D3EE;">INDIGENOUS SMALL MODULAR REACTORS</div>
      <div class="mega"><span class="cyan">5 SMRs</span></div>
      <div class="sub">OPERATIONAL IN INDIA BY 2033</div>
      <div class="scale-card">
        <div class="bar-row"><div class="bar-lbl"><span>INVESTMENT OUTLAY</span><span style="color:#34D399;">₹20,000 Cr ($2.4B)</span></div><div class="bar-track"><div class="bar-fill" style="width:82%;background:#10B981;"></div></div></div>
      </div>
    </div>
    <div id="cs3" class="c-scene">
      <div class="kicker">24/7 ZERO-CARBON BASELOAD POWER</div>
      <div class="mega" style="font-size:108px;">AI + STEEL<br/><span class="mint">CLEAN GRID</span></div>
      <div class="sub">REPOWERING COAL PLANTS + DATA CENTERS</div>
    </div>
    <div id="cs4" class="c-scene">
      <div class="kicker" style="background:#22D3EE;">DEDICATED FREIGHT CORRIDORS</div>
      <div class="mega"><span class="cyan">2,843 KM</span></div>
      <div class="sub">₹1.24 LAKH CR • 100 KM/H DOUBLE-STACK</div>
      <div class="scale-card">
        <div class="bar-row"><div class="bar-lbl"><span>OLD LOGISTICS COST</span><span>13% of GDP</span></div><div class="bar-track"><div class="bar-fill" style="width:86%;background:#F87171;"></div></div></div>
        <div class="bar-row"><div class="bar-lbl"><span style="color:#34D399;">NEW DFC TARGET</span><span style="color:#34D399;">8% of GDP</span></div><div class="bar-track"><div id="bar-s4" class="bar-fill" style="width:52%;background:#10B981;"></div></div></div>
      </div>
    </div>
    <div id="cs5" class="c-scene">
      <div class="kicker">MACROECONOMIC MULTIPLIER</div>
      <div class="mega" style="font-size:112px;"><span class="mint">13% → 8%</span></div>
      <div class="sub">LAKHS OF CRORES SAVED EVERY YEAR • SUBSCRIBE!</div>
    </div>
    <div id="cs6" class="c-scene">
      <div class="kicker">YOUR VERDICT • COMMENT NOW</div>
      <div class="mega" style="font-size:74px;line-height:1.18;">क्या <span class="mint">100 GW Nuclear</span> भारत को<br/>#1 Green Hub बनाएगी?</div>
      <div class="sub" style="color:#22D3EE;">कमेंट में लिखें: YES या NO!</div>
    </div>
  </div>
  <div id="caption-zone"></div>
<script>
  const SCENES = {json.dumps(scenes_js, ensure_ascii=False)};
  const TOTAL_DUR = {total_dur:.3f};
  const bgImg = document.getElementById("bg-img");
  const capEl = document.getElementById("caption-zone");
  const progEl = document.getElementById("progress-line");
  const barS1 = document.getElementById("bar-s1");
  let lastSc = -1;
  function easeOut(x) {{ return 1 - Math.pow(1 - Math.min(1, Math.max(0, x)), 3); }}
  window.setFrameTime = function(t) {{
    const ct = Math.min(Math.max(0, t), TOTAL_DUR - 0.001);
    progEl.style.width = ((ct / TOTAL_DUR) * 100).toFixed(2) + "%";
    let sc = SCENES.find(s => ct >= s.start && ct < s.end) || SCENES[SCENES.length - 1];
    const p = Math.min(1, Math.max(0, (ct - sc.start) / Math.max(0.1, sc.end - sc.start)));
    if (sc.scene !== lastSc) {{
      bgImg.src = sc.bg;
      for (let k = 1; k <= 6; k++) document.getElementById("cs" + k).classList.toggle("show", k === sc.scene);
      lastSc = sc.scene;
    }}
    if (sc.scene === 1 && barS1) barS1.style.width = (22 + 78 * easeOut(Math.min(1, p * 2.2))).toFixed(1) + "%";
    bgImg.style.transform = `translateY(${{((sc.scene % 2 === 0 ? 1 : -1) * 16 * (p - 0.5)).toFixed(1)}}px) scale(${{(1.04 + 0.08 * p).toFixed(4)}})`;
    const activePanel = document.getElementById("cs" + sc.scene);
    const ent = sc.scene === 1 ? 1.0 : easeOut(p * 8.0);
    activePanel.style.opacity = ent.toFixed(3); activePanel.style.transform = `translateY(${{((1 - ent) * 18).toFixed(1)}}px)`;
    const words = sc.words;
    let wIdx = words.findIndex(o => p >= o.s && p < o.e);
    if (wIdx < 0) wIdx = words.length - 1;
    const cStart = Math.floor(wIdx / 4) * 4;
    const cEnd = Math.min(words.length, cStart + 4);
    let html = "";
    for (let i = cStart; i < cEnd; i++) html += `<span class="${{i === wIdx ? "w active" : "w"}}">${{words[i].w}}</span>`;
    capEl.innerHTML = html;
  }};
</script></body></html>"""


def render_single_pass(html_base, yt_wav, igfb_wav, total_dur):
    html_path = os.path.join(WORK, "render_yt.html")
    open(html_path, "w", encoding="utf-8").write(html_base)
    fps = 30
    total_frames = int(round(total_dur * fps))
    yt_mp4 = os.path.join(OUT_DIR, "Bharat-SMR-100GW-Nuclear-DFC-YT-Short-30fps.mp4")
    ig_mp4 = os.path.join(OUT_DIR, "Bharat-SMR-100GW-Nuclear-DFC-IG-Reel-30fps.mp4")
    fb_mp4 = os.path.join(OUT_DIR, "Bharat-SMR-100GW-Nuclear-DFC-FB-Reel-30fps.mp4")
    vid_args = ["-c:v", "libx264", "-preset", "veryfast", "-b:v", "12M", "-maxrate", "14M", "-bufsize", "24M",
                "-vf", "scale=in_range=full:out_range=tv,format=yuv420p", "-pix_fmt", "yuv420p", "-color_range", "tv", "-colorspace", "bt709", "-color_trc", "bt709", "-color_primaries", "bt709",
                "-r", "30", "-c:a", "aac", "-b:a", "320k", "-ar", "48000", "-ac", "2", "-movflags", "+faststart"]
    cmd = ["ffmpeg", "-y", "-v", "warning", "-f", "image2pipe", "-vcodec", "mjpeg", "-r", str(fps), "-i", "-", "-i", yt_wav, "-map", "0:v:0", "-map", "1:a:0", *vid_args, "-shortest", yt_mp4]
    print(f"[RENDER:YT-V5-EMERALD] {total_frames} frames -> {os.path.basename(yt_mp4)}", flush=True)
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1080, "height": 1920})
        pg.goto("file:///" + html_path.replace("\\", "/"), wait_until="networkidle")
        for f_idx in range(total_frames):
            pg.evaluate(f"window.setFrameTime({f_idx / fps:.4f})")
            proc.stdin.write(pg.screenshot(type="jpeg", quality=95))
            if f_idx > 0 and f_idx % 150 == 0:
                print(f"  [YT] {f_idx}/{total_frames} frames...", flush=True)
        b.close()
    proc.stdin.close()
    if proc.wait() != 0: raise RuntimeError("YT FFmpeg failed")
    print(f"[DONE:YT] {yt_mp4} ({os.path.getsize(yt_mp4)/(1024*1024):.2f} MB)", flush=True)

    for tag, dst in [("IG", ig_mp4), ("FB", fb_mp4)]:
        subprocess.run([
            "ffmpeg", "-y", "-v", "warning", "-i", yt_mp4, "-i", igfb_wav,
            "-map", "0:v:0", "-map", "1:a:0",
            "-c:v", "libx264", "-profile:v", "main", "-level", "4.0", "-preset", "veryfast",
            "-pix_fmt", "yuv420p", "-color_range", "tv", "-colorspace", "bt709", "-color_trc", "bt709", "-color_primaries", "bt709",
            "-r", "30", "-g", "60", "-b:v", "4000k", "-maxrate", "4400k", "-bufsize", "8800k",
            "-c:a", "aac", "-ac", "2", "-ar", "48000", "-b:a", "128k", "-movflags", "+faststart", "-shortest", dst
        ], check=True)
        print(f"[DONE:{tag}] {dst} ({os.path.getsize(dst)/(1024*1024):.2f} MB)", flush=True)


def main():
    bg_uris = prepare_bg_uris()
    voice_wav, total_dur, meta_lines = synth_cartesia_110()
    yt_wav = os.path.join(WORK, "master_yt_silky.wav")
    igfb_wav = os.path.join(WORK, "master_igfb_silky.wav")
    master_silky_2pass(voice_wav, total_dur, 0.0, yt_wav)
    master_silky_2pass(voice_wav, total_dur, 0.30, igfb_wav)
    html_base = build_html(bg_uris, meta_lines, total_dur)
    render_single_pass(html_base, yt_wav, igfb_wav, total_dur)
    print("D6L5_ALL_3_VIDEOS_DONE", flush=True)


if __name__ == "__main__":
    main()
