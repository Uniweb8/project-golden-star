"""
BharatLens HQ — Studio V5 Unified Multi-Theme Anti-AI Shorts/Reels Engine
Features:
  1. 5 Completely Distinct Broadcast Themes (ZERO repetitive AI look!):
     - warroom_obsidian  (Obsidian + Tactical Amber + Crimson Radar)
     - editorial_newspaper (Bright Cream Newspaper Header + Deep Navy + FT Crimson)
     - tactical_crimson  (Charcoal Steel + Defense Red + Titanium HUD)
     - space_sapphire    (Orbital Sapphire + Solar Gold + Telemetry Arc)
     - versus_split      (Deep Teal + Electric Cyan + Side-by-Side Versus Bars)
  2. Gate-0 Pre-Render Visual Contact Sheet (auto-saves contact_sheet_gate0.jpg before FFmpeg!)
  3. Cartesia sonic-3 Dynamic Pacing (1.12x Hook / 1.10x Body / 1.07x CTA — ZERO 'शू' whoosh SFX!)
  4. Single-Pass Fast Master Render (YT 30fps 12Mbps -> instant IG/FB 30fps 4Mbps TV-range bt709 with 0.30s audio tail pad!)
  5. 2-Pass EBU R128 -14.0 LUFS Stereo Mastering
"""
import argparse, base64, json, os, re, subprocess, requests
import numpy as np
import soundfile as sf
from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright

PROJ = r"C:\Users\HP\.gemini\antigravity\scratch\Project-Golden-Star"
CFG = json.load(open(os.path.join(PROJ, ".secrets", "cartesia_config.json"), encoding="utf-8"))
SR = 48000

THEMES = {
    "warroom_obsidian": {
        "bg_hex": "#090D16",
        "wash": "linear-gradient(180deg, rgba(9,13,22,0.74) 0%, rgba(9,13,22,0.18) 38%, rgba(9,13,22,0.82) 72%, rgba(9,13,22,0.97) 100%)",
        "accent": "#F59E0B",
        "accent2": "#EF4444",
        "kicker_bg": "#F59E0B",
        "kicker_fg": "#090D16",
        "card_bg": "rgba(15,23,42,0.84)",
        "card_border": "rgba(245,158,11,0.55)",
        "cap_bg": "rgba(9,13,22,0.74)",
        "cap_border": "#F59E0B",
        "active_w": "#FACC15",
        "top_border": "rgba(245,158,11,0.5)",
        "brand_fg": "#FDE68A",
        "prog_grad": "linear-gradient(90deg, #F59E0B, #EF4444)",
    },
    "editorial_newspaper": {
        "bg_hex": "#18181B",
        "wash": "linear-gradient(180deg, rgba(255,251,235,0.94) 0%, rgba(255,251,235,0.88) 18%, rgba(15,23,42,0.14) 36%, rgba(15,23,42,0.78) 70%, rgba(11,37,69,0.97) 100%)",
        "accent": "#FACC15",
        "accent2": "#DC2626",
        "kicker_bg": "#DC2626",
        "kicker_fg": "#FFFFFF",
        "card_bg": "rgba(255,251,235,0.94)",
        "card_border": "#0B2545",
        "card_text_dark": True,
        "cap_bg": "rgba(11,37,69,0.86)",
        "cap_border": "#DC2626",
        "active_w": "#FACC15",
        "top_border": "#0B2545",
        "brand_fg": "#0B2545",
        "prog_grad": "linear-gradient(90deg, #DC2626, #0B2545)",
    },
    "tactical_crimson": {
        "bg_hex": "#111318",
        "wash": "linear-gradient(180deg, rgba(17,19,24,0.78) 0%, rgba(17,19,24,0.20) 40%, rgba(17,19,24,0.84) 72%, rgba(17,19,24,0.97) 100%)",
        "accent": "#EF4444",
        "accent2": "#38BDF8",
        "kicker_bg": "#DC2626",
        "kicker_fg": "#FFFFFF",
        "card_bg": "rgba(24,24,27,0.86)",
        "card_border": "rgba(239,68,68,0.65)",
        "cap_bg": "rgba(17,19,24,0.76)",
        "cap_border": "#EF4444",
        "active_w": "#FCA5A5",
        "top_border": "rgba(239,68,68,0.55)",
        "brand_fg": "#FECACA",
        "prog_grad": "linear-gradient(90deg, #DC2626, #F97316)",
    },
    "space_sapphire": {
        "bg_hex": "#040B24",
        "wash": "linear-gradient(180deg, rgba(4,11,36,0.76) 0%, rgba(4,11,36,0.18) 38%, rgba(4,11,36,0.80) 72%, rgba(4,11,36,0.97) 100%)",
        "accent": "#FACC15",
        "accent2": "#A855F7",
        "kicker_bg": "#7C3AED",
        "kicker_fg": "#FFFFFF",
        "card_bg": "rgba(12,20,58,0.84)",
        "card_border": "rgba(168,85,247,0.58)",
        "cap_bg": "rgba(4,11,36,0.74)",
        "cap_border": "#A855F7",
        "active_w": "#FDE047",
        "top_border": "rgba(250,204,21,0.45)",
        "brand_fg": "#DDD6FE",
        "prog_grad": "linear-gradient(90deg, #A855F7, #FACC15)",
    },
    "versus_split": {
        "bg_hex": "#042F2E",
        "wash": "linear-gradient(180deg, rgba(4,47,46,0.75) 0%, rgba(4,47,46,0.20) 38%, rgba(4,47,46,0.84) 72%, rgba(2,22,22,0.97) 100%)",
        "accent": "#22D3EE",
        "accent2": "#10B981",
        "kicker_bg": "#22D3EE",
        "kicker_fg": "#022C22",
        "card_bg": "rgba(2,28,28,0.86)",
        "card_border": "rgba(34,211,238,0.55)",
        "cap_bg": "rgba(2,28,28,0.76)",
        "cap_border": "#10B981",
        "active_w": "#34D399",
        "top_border": "rgba(34,211,238,0.5)",
        "brand_fg": "#A5F3FC",
        "prog_grad": "linear-gradient(90deg, #22D3EE, #10B981)",
    },
}


def prepare_bgs_and_gate0(bg_paths, work_dir):
    uris = []
    thumbs = []
    for i, src in enumerate(bg_paths, 1):
        im = Image.open(src).convert("RGB")
        tw, th = 1080, 1920
        iw, ih = im.size
        if iw / ih > tw / th:
            nw = int(ih * tw / th); left = (iw - nw) // 2
            im = im.crop((left, 0, left + nw, ih)).resize((tw, th), Image.LANCZOS)
        else:
            nh = int(iw * th / tw); top = (ih - nh) // 2
            im = im.crop((0, top, iw, top + nh)).resize((tw, th), Image.LANCZOS)
        dst = os.path.join(work_dir, f"bg_{i}.jpg")
        im.save(dst, "JPEG", quality=92)
        uris.append("data:image/jpeg;base64," + base64.b64encode(open(dst, "rb").read()).decode("ascii"))
        thumbs.append(im.resize((270, 480), Image.LANCZOS))
    # Build Gate-0 Contact Sheet (3x2 grid)
    sheet = Image.new("RGB", (270 * 3, 480 * 2), (10, 15, 25))
    draw = ImageDraw.Draw(sheet)
    for idx, th_im in enumerate(thumbs[:6]):
        x = (idx % 3) * 270
        y = (idx // 3) * 480
        sheet.paste(th_im, (x, y))
        draw.rectangle([x + 8, y + 8, x + 76, y + 36], fill=(0, 0, 0))
        draw.text((x + 16, y + 15), f"S{idx+1}", fill=(250, 204, 21))
    g0_path = os.path.join(work_dir, "contact_sheet_gate0.jpg")
    sheet.save(g0_path, "JPEG", quality=88)
    return uris, g0_path


def synth_cartesia(scenes, work_dir, voice_key="anuj"):
    raw_dir = os.path.join(work_dir, "cartesia_raw")
    os.makedirs(raw_dir, exist_ok=True)
    url = "https://api.cartesia.ai/tts/bytes"
    headers = {"X-API-Key": CFG["api_key"], "Cartesia-Version": CFG["api_version"], "Content-Type": "application/json"}
    voice_id = CFG["voices"][voice_key]["id"]
    parts, meta_lines = [], []
    cur_t = 0.0
    for sc in scenes:
        idx = sc["scene"]
        raw_wav = os.path.join(raw_dir, f"s{idx}_raw.wav")
        clean_wav = os.path.join(raw_dir, f"s{idx}_clean.wav")
        if not (os.path.exists(raw_wav) and os.path.getsize(raw_wav) > 5000):
            spd = 1.12 if idx == 1 else (1.07 if idx == len(scenes) else 1.10)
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
        if idx < len(scenes):
            parts.append(np.zeros(int(0.08 * SR), dtype=np.float32))
            cur_t += 0.08
    full_v = np.concatenate(parts)
    voice_wav = os.path.join(work_dir, "voice_only.wav")
    sf.write(voice_wav, np.clip(full_v, -0.95, 0.95), SR)
    total_dur = len(full_v) / SR
    meta_lines[-1]["end"] = round(total_dur, 3)
    return voice_wav, total_dur, meta_lines


def master_silky_2pass(voice_wav, total_dur, pad_tail_sec, out_wav, base_freq=110.0):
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
        0.095 * np.sin(2 * np.pi * base_freq * t) +
        0.055 * np.sin(2 * np.pi * (base_freq * 1.5) * t) +
        0.045 * np.sin(2 * np.pi * (base_freq * 2.0) * t) * (0.85 + 0.15 * np.sin(2 * np.pi * 0.25 * t)) +
        0.035 * np.sin(2 * np.pi * (base_freq * 2.378) * t) * (0.85 + 0.15 * np.cos(2 * np.pi * 0.18 * t))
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


def build_themed_html(spec, bg_uris, meta_lines, total_dur):
    th = THEMES[spec["theme"]]
    desk_tag = spec.get("desk_tag", "STRATEGIC BRIEF")
    scenes_js = []
    for i, ln in enumerate(meta_lines):
        words = [w for w in ln["text"].split() if w not in ("—", "-", "|")]
        weights = [max(2, len(w.strip(".,!?:"))) for w in words]
        w_sum = sum(weights); cum = 0.0; w_objs = []
        for w, wt in zip(words, weights):
            s_f = cum / w_sum; cum += wt; e_f = cum / w_sum
            w_objs.append({"w": w, "s": round(s_f, 4), "e": round(e_f, 4)})
        scenes_js.append({"scene": ln["scene"], "start": ln["start"], "end": ln["end"], "bg": bg_uris[i], "words": w_objs})

    dark_card = th.get("card_text_dark", False)
    bar_lbl_col = "#0B2545" if dark_card else "#CBD5E1"
    bar_trk_bg = "rgba(11,37,69,0.14)" if dark_card else "rgba(255,255,255,0.14)"

    panels_html = []
    for sc in spec["scenes"]:
        idx = sc["scene"]
        cls = "c-scene show" if idx == 1 else "c-scene"
        bars_html = ""
        if sc.get("bars"):
            b_rows = ""
            for bi, b in enumerate(sc["bars"]):
                bid = f" id='bar-s{idx}-{bi}'" if idx in (1, 4) and bi == 1 else ""
                bcol = b.get("color", th["accent"])
                b_rows += f"<div class='bar-row'><div class='bar-lbl'><span>{b['lbl']}</span><span style='color:{bcol};'>{b['val']}</span></div><div class='bar-track'><div{bid} class='bar-fill' style='width:{b['pct']}%;background:{bcol};'></div></div></div>"
            bars_html = f"<div class='scale-card'>{b_rows}</div>"
        m_size = sc.get("mega_size", 118 if idx < 6 else 72)
        panels_html.append(
            f"<div id='cs{idx}' class='{cls}'>"
            f"<div class='kicker'>{sc['kicker']}</div>"
            f"<div class='mega' style='font-size:{m_size}px;'>{sc['mega_html']}</div>"
            f"<div class='sub'>{sc['sub']}</div>"
            f"{bars_html}"
            f"</div>"
        )

    return f"""<!DOCTYPE html><html lang="hi"><head><meta charset="UTF-8" />
<link href="https://fonts.googleapis.com/css2?family=Outfit:wght@700;800;900&family=Noto+Sans+Devanagari:wght@700;800;900&display=swap" rel="stylesheet" />
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: {th['bg_hex']}; color: #FFF; font-family: 'Outfit', 'Noto Sans Devanagari', sans-serif; }}
  #bg-layer {{ position: absolute; inset: 0; overflow: hidden; }}
  #bg-img {{ width: 100%; height: 100%; object-fit: cover; filter: brightness(0.58) contrast(1.16) saturate(1.18); }}
  #theme-wash {{ position: absolute; inset: 0; background: {th['wash']}; }}
  #top-bar {{ position: absolute; top: 215px; left: 72px; right: 175px; display: flex; justify-content: space-between; align-items: center; border-bottom: 3px solid {th['top_border']}; padding-bottom: 14px; }}
  .brand-pill {{ display: inline-flex; align-items: center; gap: 10px; font-size: 22px; font-weight: 900; letter-spacing: 2.2px; color: {th['brand_fg']}; }}
  .dot {{ width: 13px; height: 13px; border-radius: 3px; background: {th['accent']}; box-shadow: 0 0 14px {th['accent']}; }}
  .desk-tag {{ font-size: 18px; font-weight: 900; color: {th['accent2']}; letter-spacing: 1.4px; }}
  #stage {{ position: absolute; top: 325px; left: 72px; right: 175px; height: 820px; display: flex; flex-direction: column; justify-content: center; }}
  .c-scene {{ display: none; width: 100%; }}
  .c-scene.show {{ display: flex; flex-direction: column; align-items: flex-start; text-align: left; }}
  .kicker {{ display: inline-block; background: {th['kicker_bg']}; color: {th['kicker_fg']}; font-size: 22px; font-weight: 900; padding: 7px 18px; border-radius: 6px; letter-spacing: 1.4px; margin-bottom: 16px; }}
  .mega {{ font-weight: 900; line-height: 1.02; color: #FFFFFF; text-shadow: 0 10px 34px rgba(0,0,0,0.92); }}
  .acc {{ color: {th['accent']}; }}
  .acc2 {{ color: {th['accent2']}; }}
  .sub {{ font-size: 31px; font-weight: 800; color: #E2E8F0; letter-spacing: 0.8px; margin-top: 14px; text-shadow: 0 4px 16px rgba(0,0,0,0.85); }}
  .scale-card {{ width: 100%; margin-top: 26px; background: {th['card_bg']}; border: 2px solid {th['card_border']}; border-left: 7px solid {th['accent']}; border-radius: 14px; padding: 22px 24px; }}
  .bar-row {{ margin-bottom: 14px; }}
  .bar-row:last-child {{ margin-bottom: 0; }}
  .bar-lbl {{ display: flex; justify-content: space-between; font-size: 22px; font-weight: 900; color: {bar_lbl_col}; margin-bottom: 7px; }}
  .bar-track {{ width: 100%; height: 22px; background: {bar_trk_bg}; border-radius: 99px; overflow: hidden; }}
  .bar-fill {{ height: 100%; border-radius: 99px; }}
  #progress-line {{ position: absolute; top: 0; left: 0; height: 9px; background: {th['prog_grad']}; width: 0%; z-index: 20; }}
  #caption-zone {{ position: absolute; bottom: 525px; left: 72px; right: 175px; display: flex; flex-wrap: wrap; justify-content: flex-start; align-items: center; row-gap: 10px; column-gap: 18px; text-align: left; background: {th['cap_bg']}; border-left: 6px solid {th['cap_border']}; padding: 18px 22px; border-radius: 12px; }}
  .w {{ font-size: 48px; font-weight: 900; line-height: 1.24; color: #F8FAFC; display: inline-block; }}
  .w.active {{ color: {th['active_w']}; transform: scale(1.06); text-shadow: 0 0 20px rgba(255,255,255,0.35); }}
</style></head><body>
  <div id="progress-line"></div>
  <div id="bg-layer"><img id="bg-img" src="" alt="" /></div>
  <div id="theme-wash"></div>
  <div id="top-bar">
    <div class="brand-pill"><span class="dot"></span><span>BHARAT LENS HQ</span></div>
    <div class="desk-tag">{desk_tag}</div>
  </div>
  <div id="stage">{"".join(panels_html)}</div>
  <div id="caption-zone"></div>
<script>
  const SCENES = {json.dumps(scenes_js, ensure_ascii=False)};
  const TOTAL_DUR = {total_dur:.3f};
  const bgImg = document.getElementById("bg-img");
  const capEl = document.getElementById("caption-zone");
  const progEl = document.getElementById("progress-line");
  const barS1 = document.getElementById("bar-s1-1");
  let lastSc = -1;
  function easeOut(x) {{ return 1 - Math.pow(1 - Math.min(1, Math.max(0, x)), 3); }}
  window.setFrameTime = function(t) {{
    const ct = Math.min(Math.max(0, t), TOTAL_DUR - 0.001);
    progEl.style.width = ((ct / TOTAL_DUR) * 100).toFixed(2) + "%";
    let sc = SCENES.find(s => ct >= s.start && ct < s.end) || SCENES[SCENES.length - 1];
    const p = Math.min(1, Math.max(0, (ct - sc.start) / Math.max(0.1, sc.end - sc.start)));
    if (sc.scene !== lastSc) {{
      bgImg.src = sc.bg;
      for (let k = 1; k <= SCENES.length; k++) document.getElementById("cs" + k).classList.toggle("show", k === sc.scene);
      lastSc = sc.scene;
    }}
    if (sc.scene === 1 && barS1) barS1.style.width = (24 + 74 * easeOut(Math.min(1, p * 2.2))).toFixed(1) + "%";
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


def render_loop(spec_path):
    spec = json.load(open(spec_path, encoding="utf-8"))
    work_dir = spec["work_dir"]
    out_dir = spec["out_dir"]
    prefix = spec["file_prefix"]
    os.makedirs(work_dir, exist_ok=True)
    os.makedirs(out_dir, exist_ok=True)

    # 30-35s Crisp Length & Hook Guardrail (Solution #3 — 28 Dec 2026)
    spoken_chars = sum(len(s.get("spoken", "")) for s in spec["scenes"])
    if spoken_chars > 580:
        print(f"[GUARDRAIL WARN] Spoken chars = {spoken_chars} (>580 target for 30-35s viral loop!). Trim future scripts to 440-560 chars.", flush=True)

    bg_uris, g0_path = prepare_bgs_and_gate0(spec["bg_sources"], work_dir)
    print(f"[GATE-0] Contact sheet ready -> {g0_path}", flush=True)
    voice_wav, total_dur, meta_lines = synth_cartesia(spec["scenes"], work_dir, spec.get("voice", "anuj"))
    if total_dur > 37.0:
        print(f"[GUARDRAIL WARN] Duration = {total_dur:.2f}s (>35s viral target!).", flush=True)
    yt_wav = os.path.join(work_dir, "master_yt.wav")
    igfb_wav = os.path.join(work_dir, "master_igfb.wav")
    bf = spec.get("bgm_freq", 110.0)
    master_silky_2pass(voice_wav, total_dur, 0.0, yt_wav, bf)
    master_silky_2pass(voice_wav, total_dur, 0.30, igfb_wav, bf)

    html_base = build_themed_html(spec, bg_uris, meta_lines, total_dur)
    html_path = os.path.join(work_dir, "render_v5.html")
    open(html_path, "w", encoding="utf-8").write(html_base)

    fps = 30
    total_frames = int(round(total_dur * fps))
    yt_mp4 = os.path.join(out_dir, f"{prefix}-YT-Short-30fps.mp4")
    ig_mp4 = os.path.join(out_dir, f"{prefix}-IG-Reel-30fps.mp4")
    fb_mp4 = os.path.join(out_dir, f"{prefix}-FB-Reel-30fps.mp4")
    vid_args = ["-c:v", "libx264", "-preset", "veryfast", "-b:v", "12M", "-maxrate", "14M", "-bufsize", "24M",
                "-vf", "scale=in_range=full:out_range=tv,format=yuv420p", "-pix_fmt", "yuv420p", "-color_range", "tv", "-colorspace", "bt709", "-color_trc", "bt709", "-color_primaries", "bt709",
                "-r", "30", "-c:a", "aac", "-b:a", "320k", "-ar", "48000", "-ac", "2", "-movflags", "+faststart"]
    cmd = ["ffmpeg", "-y", "-v", "warning", "-f", "image2pipe", "-vcodec", "mjpeg", "-r", str(fps), "-i", "-", "-i", yt_wav, "-map", "0:v:0", "-map", "1:a:0", *vid_args, "-shortest", yt_mp4]
    print(f"[STUDIO V5 | {spec['theme']}] Rendering {total_frames} frames ({total_dur:.2f}s)...", flush=True)
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1080, "height": 1920})
        pg.goto("file:///" + html_path.replace("\\", "/"), wait_until="networkidle")
        for f_idx in range(total_frames):
            pg.evaluate(f"window.setFrameTime({f_idx / fps:.4f})")
            proc.stdin.write(pg.screenshot(type="jpeg", quality=95))
            if f_idx > 0 and f_idx % 200 == 0:
                print(f"  [{prefix}] {f_idx}/{total_frames} frames...", flush=True)
        b.close()
    proc.stdin.close()
    if proc.wait() != 0:
        raise RuntimeError("YT FFmpeg render failed")

    # Solution #2: Optional Real Moving Video B-Roll Hook (Scene 1 / 0-5s) — overlays crisp HUD onto real moving MP4!
    hook_video = spec.get("hook_video_bg", "")
    if hook_video and os.path.exists(hook_video):
        s1_end = meta_lines[0]["end"]
        raw_yt = yt_mp4.replace(".mp4", "_prehook.mp4")
        os.replace(yt_mp4, raw_yt)
        fc = (
            f"[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,trim=0:{s1_end:.3f},setpts=PTS-STARTPTS,eq=brightness=-0.12:contrast=1.12[hv];"
            f"[1:v]trim=0:{s1_end:.3f},setpts=PTS-STARTPTS[hud];"
            f"[hv][hud]blend=all_mode=screen:all_opacity=0.82[s1];"
            f"[1:v]trim={s1_end:.3f},setpts=PTS-STARTPTS[rest];"
            f"[s1][rest]concat=n=2:v=1:a=0,format=yuv420p[vout]"
        )
        subprocess.run([
            "ffmpeg", "-y", "-v", "warning", "-stream_loop", "-1", "-i", hook_video, "-i", raw_yt,
            "-filter_complex", fc, "-map", "[vout]", "-map", "1:a:0",
            "-c:v", "libx264", "-preset", "veryfast", "-b:v", "12M", "-maxrate", "14M", "-bufsize", "24M",
            "-pix_fmt", "yuv420p", "-color_range", "tv", "-colorspace", "bt709", "-color_trc", "bt709", "-color_primaries", "bt709",
            "-r", "30", "-c:a", "copy", "-movflags", "+faststart", "-shortest", yt_mp4
        ], check=True)
        os.remove(raw_yt)
        print(f"[MOTION HOOK] Real moving video B-roll composited for 0–{s1_end:.2f}s!", flush=True)

    for tag, dst in [("IG", ig_mp4), ("FB", fb_mp4)]:
        subprocess.run([
            "ffmpeg", "-y", "-v", "warning", "-i", yt_mp4, "-i", igfb_wav,
            "-map", "0:v:0", "-map", "1:a:0",
            "-c:v", "libx264", "-profile:v", "main", "-level", "4.0", "-preset", "veryfast",
            "-pix_fmt", "yuv420p", "-color_range", "tv", "-colorspace", "bt709", "-color_trc", "bt709", "-color_primaries", "bt709",
            "-r", "30", "-g", "60", "-b:v", "4000k", "-maxrate", "4400k", "-bufsize", "8800k",
            "-c:a", "aac", "-ac", "2", "-ar", "48000", "-b:a", "128k", "-movflags", "+faststart", "-shortest", dst
        ], check=True)
    res = {"yt_mp4": yt_mp4, "ig_mp4": ig_mp4, "fb_mp4": fb_mp4, "duration": round(total_dur, 2), "gate0": g0_path}
    print("STUDIO_V5_DONE", json.dumps(res), flush=True)
    return res


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--spec", required=True)
    render_loop(ap.parse_args().spec)
