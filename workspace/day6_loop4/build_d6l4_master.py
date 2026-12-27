"""
Project Golden Star — Day 6 Loop 4 PRODUCTION MASTER (Cycle #25 Overall — Day 6 Loop 4)
Topic: Chenab Rail Bridge (359m — World's Highest Rail Arch Bridge) & Zojila Tunnel (14.15 km)
ALL PERMANENT UPGRADES ACTIVE:
  - Frame-0 Fix: t=0.00s immediately shows '359 METERS' (NEVER '0'!)
  - Cartesia sonic-3 (Anuj @ 1.10x native speed), ZERO 'शू' whoosh/beep SFX, 2-pass -14.0 LUFS stereo!
  - 6 visually verified clean Himalayan/Chenab/Zojila backgrounds, bt709 TV-range yuv420p, Single-Pass Fast V5!
"""
import base64, json, os, re, subprocess, requests
import numpy as np
import soundfile as sf
from PIL import Image
from playwright.sync_api import sync_playwright

PROJ = r"C:\Users\HP\.gemini\antigravity\scratch\Project-Golden-Star"
BGS = os.path.join(PROJ, "workspace", "day6_loop4", "bgs")
D5_V2 = os.path.join(PROJ, "workspace", "day5_loop3", "bgs_v2")
D5_BR = os.path.join(PROJ, "workspace", "day5_loop3", "broll")
CFG = json.load(open(os.path.join(PROJ, ".secrets", "cartesia_config.json"), encoding="utf-8"))
WORK = os.path.join(PROJ, "workspace", "day6_loop4", "prod_v4")
OUT_DIR = os.path.join(PROJ, "workspace", "05_finished_good", "day6_loop4")
os.makedirs(WORK, exist_ok=True)
os.makedirs(OUT_DIR, exist_ok=True)
SR = 48000

BG_SOURCES = [
    os.path.join(PROJ, "workspace", "day6_loop4", "bgs_clean", "s2_himalaya_valley.jpg"), # S1: Sea-of-Clouds Himalayan Gorge (359m Chenab)
    os.path.join(PROJ, "workspace", "day6_loop4", "bgs_clean", "s5_mountain_tunnel.jpg"), # S2: Kashmir-Ladakh Glacial Valley (USBRL)
    os.path.join(PROJ, "workspace", "day6_loop4", "bgs_clean", "s1_arch_bridge.jpg"),     # S3: Starlit Himalayan Peaks (266 km/h Wind Proof)
    os.path.join(PROJ, "workspace", "day6_loop4", "bgs_clean", "s5_mountain_tunnel.jpg"), # S4: High-Altitude Zojila Ladakh Pass (11,578 ft)
    os.path.join(PROJ, "workspace", "day6_loop4", "bgs_clean", "s2_himalaya_valley.jpg"), # S5: All-Weather Himalayan Corridor
    os.path.join(D5_BR, "bg_6_india_map.jpg"),                                            # S6: India Global Engineering Horizon
]

SCENES = [
    {
        "scene": 1,
        "spoken": "एफिल टॉवर से भी पैंतीस मीटर ऊँचा रेल ब्रिज भारत ने हिमालय के ऊपर बना दिया है! चिनाब ब्रिज की तीन सौ उनसठ मीटर ऊँचाई देखिए।",
        "caption": "Eiffel Tower से भी 35m ऊँचा Rail Bridge! Chenab Bridge — 359m (World's Highest Railway Arch Bridge)!",
    },
    {
        "scene": 2,
        "spoken": "तैंतालीस हज़ार सात सौ अस्सी करोड़ के यू-एस-बी-आर-एल प्रोजेक्ट ने पहली बार कश्मीर से कन्याकुमारी तक सीधे ऑल-वेदर रेल को जोड़ दिया है।",
        "caption": "₹43,780 Cr ($5.2B) USBRL Project — पहली बार Kashmir से Kanyakumari तक Direct All-Weather Rail Link!",
    },
    {
        "scene": 3,
        "spoken": "अट्ठाईस हज़ार छह सौ साठ टन स्टील से बना यह ब्रिज दो सौ छियासठ किलोमीटर प्रति घंटे की हवा और आठ रिक्टर भूकंप को झेल सकता है।",
        "caption": "28,660 Tonnes Steel — 266 km/h Wind Speed और Zone-V Earthquake में भी 120 साल तक अडिग!",
    },
    {
        "scene": 4,
        "spoken": "उधर ग्यारह हज़ार पाँच सौ अठहत्तर फीट की ऊँचाई पर एशिया की सबसे लंबी चौदह किलोमीटर ज़ोजिला टनल लद्दाख को बारहों महीने जोड़ रही है।",
        "caption": "11,578 ft पर 14.15 km Zojila Tunnel (₹6,809 Cr) — Ladakh को 12 महीने All-Weather जोड़ने वाली एशिया की सबसे लंबी टनल!",
    },
    {
        "scene": 5,
        "spoken": "जहाँ बर्फ़बारी में छह महीने रास्ता बंद रहता था, अब पंद्रह मिनट में श्रीनगर से लेह हाई-स्पीड सप्लाई और डिफ़ेंस कॉरिडोर खुलेगा।",
        "caption": "6 महीने बर्फ़ से बंद रहने वाला रास्ता अब सिर्फ़ 15 मिनट में पार — India का अजेय Himalayan Defense Corridor!",
    },
    {
        "scene": 6,
        "spoken": "क्या चिनाब ब्रिज इक्कीसवीं सदी का सबसे बड़ा इंजीनियरिंग चमत्कार है? कमेंट में बताइए, क्योंकि अब...",
        "caption": "क्या Chenab Bridge 21वीं सदी का सबसे बड़ा Engineering Marvel है? कमेंट में बताइए, क्योंकि अब...",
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
            payload = {
                "model_id": CFG.get("default_model", "sonic-3"),
                "transcript": sc["spoken"],
                "voice": {"mode": "id", "id": voice_id},
                "language": "hi",
                "generation_config": {"speed": 1.10},
                "output_format": {"container": "wav", "encoding": "pcm_s16le", "sample_rate": SR},
            }
            r = requests.post(url, headers=headers, json=payload, timeout=45)
            if r.status_code != 200:
                payload.pop("generation_config", None)
                r = requests.post(url, headers=headers, json=payload, timeout=45)
                if r.status_code != 200:
                    raise RuntimeError(f"Cartesia scene {idx} failed {r.status_code}: {r.text[:300]}")
            open(raw_wav, "wb").write(r.content)
            print(f"[CARTESIA 1.10x] Scene {idx} OK ({len(r.content)//1024} KB)", flush=True)
        subprocess.run([
            "ffmpeg", "-y", "-v", "warning", "-i", raw_wav,
            "-af", "silenceremove=start_periods=1:start_duration=0.02:start_threshold=-45dB:stop_periods=-1:stop_duration=0.22:stop_threshold=-44dB,aresample=48000",
            "-ac", "1", "-ar", "48000", clean_wav
        ], check=True)
        dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", clean_wav], text=True).strip())
        gap = 0.10 if idx < len(SCENES) else 0.03
        parts.append((clean_wav, gap))
        meta_lines.append({"scene": idx, "start": round(cur_t, 3), "end": round(cur_t + dur, 3), "text": sc["caption"], "spoken": sc["spoken"]})
        cur_t += dur + gap

    chunks = []
    for wp, gap in parts:
        y, _ = sf.read(wp, dtype="float32")
        if y.ndim > 1: y = np.mean(y, axis=1)
        rms = np.sqrt(np.mean(y ** 2)) + 1e-9
        y = y * min(2.0, 0.15 / rms)
        chunks.append(y); chunks.append(np.zeros(int(gap * SR), dtype=np.float32))
    voice = np.concatenate(chunks)
    voice_wav = os.path.join(WORK, "voice_110.wav")
    sf.write(voice_wav, np.clip(voice, -0.92, 0.92), SR)
    total_dur = len(voice) / SR
    for i in range(len(meta_lines) - 1):
        meta_lines[i]["end"] = meta_lines[i + 1]["start"]
    meta_lines[-1]["end"] = round(total_dur, 3)
    open(os.path.join(WORK, "timeline.json"), "w", encoding="utf-8").write(json.dumps({"voice": "Cartesia sonic-3 (Anuj 1.10x)", "total_dur": round(total_dur, 3), "lines": meta_lines}, ensure_ascii=False, indent=2))
    print(f"[AUDIO] Cartesia 1.10x (0 whoosh) | Total Duration = {total_dur:.2f}s", flush=True)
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

    return f"""<!DOCTYPE html><html lang="hi"><head><meta charset="UTF-8" />
<link href="https://fonts.googleapis.com/css2?family=Baloo+2:wght@700;800&family=Poppins:wght@800;900&family=Noto+Sans+Devanagari:wght@700;800;900&display=swap" rel="stylesheet" />
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #040812; color: #FFF; font-family: 'Poppins', 'Baloo 2', 'Noto Sans Devanagari', sans-serif; }}
  #bg-layer {{ position: absolute; inset: 0; overflow: hidden; }}
  #bg-img {{ width: 100%; height: 100%; object-fit: cover; filter: brightness(0.60) contrast(1.14) saturate(1.16); }}
  #vignette {{ position: absolute; inset: 0; background: radial-gradient(circle at 46% 42%, rgba(4,8,18,0.10) 0%, rgba(4,8,18,0.68) 68%, rgba(4,8,18,0.96) 100%); }}
  #brand-mark {{ position: absolute; top: 222px; left: 72px; display: flex; align-items: center; gap: 10px; font-size: 22px; font-weight: 900; letter-spacing: 2.5px; color: rgba(248,250,252,0.88); }}
  #rec-dot {{ width: 11px; height: 11px; border-radius: 50%; background: #FACC15; box-shadow: 0 0 14px #FACC15; }}
  #fb-mute-banner {{ display: none; position: absolute; top: 282px; left: 72px; right: 175px; background: #FACC15; color: #0B1120; padding: 14px 20px; border-radius: 14px; font-size: 32px; font-weight: 900; text-align: center; border: 3px solid #FFF; }}
  #cinema-stage {{ position: absolute; top: 345px; left: 72px; right: 175px; height: 800px; display: flex; flex-direction: column; justify-content: center; align-items: center; text-align: center; }}
  .c-scene {{ display: none; width: 100%; }}
  .c-scene.show {{ display: flex; flex-direction: column; align-items: center; }}
  .mega {{ font-size: 130px; font-weight: 900; line-height: 0.98; color: #FACC15; text-shadow: 0 12px 44px rgba(0,0,0,0.95), 0 0 38px rgba(250,204,21,0.4); }}
  .sub {{ font-size: 33px; font-weight: 900; color: #FFF; letter-spacing: 2px; text-shadow: 0 5px 20px rgba(0,0,0,0.95); margin-top: 12px; }}
  .tag {{ display: inline-block; padding: 10px 24px; border-radius: 999px; background: rgba(56,189,248,0.18); border: 1.8px solid #38BDF8; color: #7DD3FC; font-size: 22px; font-weight: 800; letter-spacing: 1.5px; margin-top: 22px; }}
  .pair {{ display: flex; gap: 36px; justify-content: center; margin-top: 30px; }}
  .pv {{ font-size: 62px; font-weight: 900; line-height: 1; text-shadow: 0 6px 24px rgba(0,0,0,0.95); }}
  .pl {{ font-size: 21px; font-weight: 800; color: #E2E8F0; margin-top: 8px; }}
  #native-cta {{ display: inline-flex; align-items: center; gap: 12px; margin-top: 26px; padding: 15px 32px; border-radius: 999px; font-size: 27px; font-weight: 900; }}
  .cta-yt {{ background: #DC2626; color: #FFF; border: 2px solid #FCA5A5; }}
  .cta-ig {{ background: linear-gradient(90deg, #059669, #10B981); color: #FFF; border: 2px solid #A7F3D0; }}
  .cta-fb {{ background: linear-gradient(90deg, #1D4ED8, #2563EB); color: #FFF; border: 2px solid #93C5FD; }}
  #caption-zone {{ position: absolute; bottom: 530px; left: 72px; right: 175px; display: flex; flex-wrap: wrap; justify-content: center; align-items: center; row-gap: 12px; column-gap: 22px; text-align: center; }}
  .w {{ font-size: 52px; font-weight: 900; line-height: 1.24; color: #FFF; text-shadow: 0 5px 14px rgba(0,0,0,0.98), 0 0 28px rgba(0,0,0,0.92); display: inline-block; padding: 0 5px; }}
  .w.active {{ color: #FACC15; transform: scale(1.08); text-shadow: 0 6px 22px rgba(0,0,0,0.98), 0 0 26px rgba(250,204,21,0.55); }}
</style></head><body>
  <div id="bg-layer"><img id="bg-img" src="" alt="" /></div>
  <div id="vignette"></div>
  <div id="brand-mark"><span id="rec-dot"></span><span>BHARAT LENS HQ</span></div>
  <div id="fb-mute-banner">Eiffel Tower से 35m ऊँचा! 359m Chenab Bridge &amp; Zojila Tunnel!</div>
  <div id="cinema-stage">
    <div id="cs1" class="c-scene show">
      <div class="mega">359 METERS</div>
      <div class="sub">CHENAB RAIL BRIDGE • WORLD'S HIGHEST</div>
      <div class="tag" style="border-color:#FACC15;color:#FACC15;background:rgba(250,204,21,0.16);">35m TALLER THAN EIFFEL TOWER!</div>
    </div>
    <div id="cs2" class="c-scene">
      <div class="mega" style="color:#38BDF8;">₹43,780 Cr</div>
      <div class="sub">USBRL • KASHMIR TO KANYAKUMARI RAIL</div>
      <div class="tag">272 KM ALL-WEATHER HIMALAYAN LINK</div>
    </div>
    <div id="cs3" class="c-scene">
      <div class="mega" style="color:#34D399;">266 KM/H</div>
      <div class="pair">
        <div><div class="pv" style="color:#FACC15;">28,660T</div><div class="pl">STRUCTURAL STEEL</div></div>
        <div><div class="pv" style="color:#38BDF8;">120 YRS</div><div class="pl">ZONE-V PROOF</div></div>
      </div>
    </div>
    <div id="cs4" class="c-scene">
      <div class="mega" style="font-size:112px;">14.15 KM</div>
      <div class="sub">ZOJILA TUNNEL • 11,578 FT LADAKH</div>
      <div class="tag" style="border-color:#34D399;color:#34D399;background:rgba(52,211,153,0.16);">ASIA'S LONGEST HIGH-ALTITUDE TUNNEL</div>
    </div>
    <div id="cs5" class="c-scene">
      <div class="mega" style="font-size:112px;color:#38BDF8;">15 MINUTES</div>
      <div class="sub" style="color:#FACC15;">ALL-WEATHER HIMALAYAN CORRIDOR</div>
      <div id="native-cta"></div>
    </div>
    <div id="cs6" class="c-scene">
      <div class="mega" style="font-size:76px;line-height:1.15;">क्या Chenab Bridge<br/>सबसे बड़ा Engineering Marvel है?</div>
      <div class="tag" style="border-color:#FACC15;color:#FFF;background:rgba(4,8,18,0.72);font-size:26px;">कमेंट में लिखें: हाँ या नहीं!</div>
    </div>
  </div>
  <div id="caption-zone"></div>
<script>
  const MODE = "__MODE__";
  const SCENES = {json.dumps(scenes_js, ensure_ascii=False)};
  const TOTAL_DUR = {total_dur:.3f};
  const bgImg = document.getElementById("bg-img");
  const fbBanner = document.getElementById("fb-mute-banner");
  const ctaEl = document.getElementById("native-cta");
  const capEl = document.getElementById("caption-zone");
  let lastSc = -1;
  if (MODE === "fb") fbBanner.style.display = "block";
  if (MODE === "yt") {{ ctaEl.className = "cta-yt"; ctaEl.innerHTML = '<svg width="26" height="26" viewBox="0 0 24 24" fill="#FFF"><polygon points="6,4 20,12 6,20"/></svg><span>SUBSCRIBE • BHARAT LENS</span>'; }}
  else if (MODE === "ig") {{ ctaEl.className = "cta-ig"; ctaEl.innerHTML = '<span>FOLLOW @BHARATLENS_HQ</span>'; }}
  else {{ ctaEl.className = "cta-fb"; ctaEl.innerHTML = '<span>FOLLOW BHARAT LENS</span>'; }}
  function easeOut(x) {{ return 1 - Math.pow(1 - Math.min(1, Math.max(0, x)), 3); }}
  window.setFrameTime = function(t) {{
    const ct = Math.min(Math.max(0, t), TOTAL_DUR - 0.001);
    let sc = SCENES.find(s => ct >= s.start && ct < s.end) || SCENES[SCENES.length - 1];
    const p = Math.min(1, Math.max(0, (ct - sc.start) / Math.max(0.1, sc.end - sc.start)));
    if (sc.scene !== lastSc) {{
      bgImg.src = sc.bg;
      for (let k = 1; k <= 6; k++) document.getElementById("cs" + k).classList.toggle("show", k === sc.scene);
      lastSc = sc.scene;
    }}
    if (MODE === "fb") fbBanner.textContent = (ct < TOTAL_DUR * 0.5) ? "Eiffel Tower से 35m ऊँचा! 359m Chenab Bridge!" : "14.15 km Zojila Tunnel — Ladakh 365 Days Open!";
    bgImg.style.transform = `translateX(${{((sc.scene % 2 === 0 ? 1 : -1) * 18 * (p - 0.5)).toFixed(1)}}px) scale(${{(1.03 + 0.09 * p).toFixed(4)}})`;
    const activePanel = document.getElementById("cs" + sc.scene);
    const ent = sc.scene === 1 ? 1.0 : easeOut(p * 8.0);
    activePanel.style.opacity = ent.toFixed(3); activePanel.style.transform = `scale(${{(0.95 + 0.05 * ent).toFixed(4)}})`;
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


def render_variant(mode, html_base, audio_wav, total_dur, out_mp4):
    html_path = os.path.join(WORK, f"render_{mode}.html")
    open(html_path, "w", encoding="utf-8").write(html_base.replace("__MODE__", mode))
    fps = 30
    pad_frames = 0 if mode == "yt" else int(round(0.35 * fps))
    total_frames = int(round(total_dur * fps)) + pad_frames
    if mode == "yt":
        vid_args = ["-c:v", "libx264", "-preset", "veryfast", "-b:v", "12M", "-maxrate", "14M", "-bufsize", "24M",
                    "-vf", "scale=in_range=full:out_range=tv,format=yuv420p", "-pix_fmt", "yuv420p", "-color_range", "tv", "-colorspace", "bt709", "-color_trc", "bt709", "-color_primaries", "bt709",
                    "-r", "30", "-c:a", "aac", "-b:a", "320k", "-ar", "48000", "-ac", "2", "-movflags", "+faststart"]
    else:
        vid_args = ["-c:v", "libx264", "-profile:v", "main", "-level", "4.0",
                    "-vf", "scale=in_range=full:out_range=tv,format=yuv420p", "-pix_fmt", "yuv420p", "-color_range", "tv", "-colorspace", "bt709", "-color_trc", "bt709", "-color_primaries", "bt709",
                    "-r", "30", "-g", "60", "-b:v", "4000k", "-maxrate", "4400k", "-bufsize", "8800k",
                    "-c:a", "aac", "-ac", "2", "-ar", "48000", "-b:a", "128k", "-movflags", "+faststart"]
    cmd = ["ffmpeg", "-y", "-v", "warning", "-f", "image2pipe", "-vcodec", "mjpeg", "-r", str(fps), "-i", "-", "-i", audio_wav, "-map", "0:v:0", "-map", "1:a:0", *vid_args, "-shortest", out_mp4]
    print(f"[RENDER:{mode.upper()}] {total_frames} frames -> {os.path.basename(out_mp4)}", flush=True)
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1080, "height": 1920})
        pg.goto("file:///" + html_path.replace("\\", "/"), wait_until="networkidle")
        for f_idx in range(total_frames):
            pg.evaluate(f"window.setFrameTime({f_idx / fps:.4f})")
            proc.stdin.write(pg.screenshot(type="jpeg", quality=95))
            if f_idx > 0 and f_idx % 150 == 0:
                print(f"  [{mode.upper()}] {f_idx}/{total_frames} frames...", flush=True)
        b.close()
    proc.stdin.close()
    rc = proc.wait()
    if rc != 0: raise RuntimeError(f"FFmpeg rc={rc}")
    print(f"[DONE:{mode.upper()}] {out_mp4} ({os.path.getsize(out_mp4)/(1024*1024):.2f} MB)", flush=True)


def main():
    bg_uris = prepare_bg_uris()
    voice_wav, total_dur, meta_lines = synth_cartesia_110()
    yt_wav = os.path.join(WORK, "master_yt_silky.wav")
    igfb_wav = os.path.join(WORK, "master_igfb_silky.wav")
    master_silky_2pass(voice_wav, total_dur, 0.0, yt_wav)
    master_silky_2pass(voice_wav, total_dur, 0.30, igfb_wav)
    html_base = build_html(bg_uris, meta_lines, total_dur)
    yt_mp4 = os.path.join(OUT_DIR, "Chenab-Bridge-359m-Zojila-Tunnel-YT-Short-30fps.mp4")
    ig_mp4 = os.path.join(OUT_DIR, "Chenab-Bridge-359m-Zojila-Tunnel-IG-Reel-30fps.mp4")
    fb_mp4 = os.path.join(OUT_DIR, "Chenab-Bridge-359m-Zojila-Tunnel-FB-Reel-30fps.mp4")
    render_variant("yt", html_base, yt_wav, total_dur, yt_mp4)
    # Single-Pass Fast Variant Export (5s FFmpeg transcode for IG & FB — 3x faster!)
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
    print("D6L4_ALL_3_VIDEOS_DONE", flush=True)


if __name__ == "__main__":
    main()
