import json
import os
import shutil
import subprocess
import numpy as np
import soundfile as sf
from playwright.sync_api import sync_playwright

import sys
sys.path.insert(0, r"C:\Users\HP\.gemini\antigravity\scratch\Project-Golden-Star\scripts")
from audio_pro_engine import trim_silence_and_speed, build_broadcast_mix, SR

RAW_WAV = r"C:\Users\HP\.gemini\antigravity\scratch\Project-Golden-Star\workspace\02_hanger\loop2_edge_build\edge_master_raw.wav"
META_JSON = r"C:\Users\HP\.gemini\antigravity\scratch\Project-Golden-Star\workspace\02_hanger\loop2_edge_build\edge_master_meta.json"
HTML_PATH = r"C:\Users\HP\.gemini\antigravity\scratch\Project-Golden-Star\scripts\trade_short_9x16.html"
WORK_BASE = r"C:\Users\HP\.gemini\antigravity\scratch\Project-Golden-Star\workspace\02_hanger\loop2_build"
OUT_DIR = r"C:\Users\HP\.gemini\antigravity\scratch\Project-Golden-Star\workspace\05_finished_good\loop2_2026_12_23"
EASY_VID_DIR = r"C:\Users\HP\Videos\BharatLens_Ready"
ART_DIR = r"C:\Users\HP\.gemini\antigravity\brain\2a11192a-dfa4-417e-9ef2-9474ed1613dd"

os.makedirs(WORK_BASE, exist_ok=True)
os.makedirs(OUT_DIR, exist_ok=True)
os.makedirs(EASY_VID_DIR, exist_ok=True)

def clean_caption_text(txt: str) -> str:
    return (txt
            .replace("ई-यू एफ-टी-ए", "EU FTA")
            .replace("ई-यू", "EU")
            .replace("सी-ई-पी-ए", "CEPA")
            .replace("यू-एस", "US")
            .replace("जी-सात", "G7")
            .replace("दो हज़ार सत्ताईस", "2027")
            .replace("निन्यानवे परसेंट", "99%")
            .replace("सोलह दिसंबर", "16 Dec")
            .replace("बारह दिसंबर", "12 Dec")
            .replace("चौबीस ट्रिलियन डॉलर", "$24 Trillion")
            .replace("दो अरब", "2 Billion")
            .replace("मदर ऑफ ऑल डील्स", "Mother of All Deals"))

def build_word_chunks(lines: list) -> list:
    """Split each spoken line into 2-4 word Kinetic Caption chunks with active-word highlight steps."""
    chunks = []
    for ln in lines:
        txt = clean_caption_text(ln["text"])
        words = txt.split()
        if not words:
            continue
        s, e = ln["start"], ln["end"]
        dur = max(0.2, e - s)
        groups = [words[i:i+3] for i in range(0, len(words), 3)]
        total_words = len(words)
        cur_w = 0
        for grp in groups:
            for wi in range(len(grp)):
                ws = s + (cur_w / total_words) * dur
                we = s + ((cur_w + 1) / total_words) * dur
                chunks.append({
                    "start": round(ws, 3),
                    "end": round(we, 3),
                    "words": grp,
                    "activeIdx": wi
                })
                cur_w += 1
    return chunks

def prepare_audio_only(mode: str, ending_id: str, speed: float = 1.14) -> tuple[str, float, list, list]:
    """Build mastered -14 LUFS audio mix for one platform variant ('yt', 'ig', 'fb')."""
    wdir = os.path.join(WORK_BASE, mode)
    os.makedirs(wdir, exist_ok=True)
    with open(META_JSON, "r", encoding="utf-8") as f:
        full_meta = json.load(f)

    sel = [it for it in full_meta["items"] if it["id"].startswith("c") or it["id"] == ending_id]
    sub_meta_path = os.path.join(wdir, f"meta_{mode}.json")
    with open(sub_meta_path, "w", encoding="utf-8") as f:
        json.dump({"lines": [{"scene": it["beat"], "start": it["start"], "end": it["end"], "text": it["text"]} for it in sel]}, f, ensure_ascii=False, indent=2)

    voice_wav = os.path.join(wdir, f"voice_{mode}.wav")
    total_dur, clean_lines = trim_silence_and_speed(RAW_WAV, sub_meta_path, voice_wav, speed=speed)

    beat_timings = []
    for ln in clean_lines:
        beat_timings.append({"beat": ln["scene"], "start": ln["start"], "end": ln["end"]})

    # Micro-SFX layering mapped directly to beat animations
    sfx_events = [
        {"type": "tick", "time": 0.15, "gain": 0.28},
        {"type": "tick", "time": 0.45, "gain": 0.28},
        {"type": "tick", "time": 0.75, "gain": 0.28},
        {"type": "boom", "time": 1.05, "gain": 0.34},
    ]
    for bt in beat_timings[1:]:
        sfx_events.append({"type": "whoosh", "time": max(0.0, bt["start"] - 0.08), "gain": 0.26})
    # Sector card pops during Beat 4
    if len(beat_timings) >= 4:
        b4s = beat_timings[3]["start"]
        b4d = beat_timings[3]["end"] - b4s
        for k in range(4):
            sfx_events.append({"type": "pop", "time": b4s + k * (b4d * 0.22), "gain": 0.25})
    # Riser + Impact before Beat 6 (G7 7/7 Milestone)
    if len(beat_timings) >= 6:
        b6s = beat_timings[5]["start"]
        sfx_events.append({"type": "riser", "time": max(0.0, b6s - 2.1), "gain": 0.22})
        sfx_events.append({"type": "boom", "time": b6s, "gain": 0.32})

    final_wav = os.path.join(wdir, f"final_{mode}.wav")
    build_broadcast_mix(voice_wav, sfx_events, total_dur, wdir, final_wav)
    word_chunks = build_word_chunks(clean_lines)
    return final_wav, total_dur, beat_timings, word_chunks

def render_video_variant(mode: str, fps: int, bitrate: str, out_mp4: str, final_wav: str, total_dur: float, beat_timings: list, word_chunks: list):
    total_frames = int(round(total_dur * fps))
    print(f"Rendering [{mode.upper()}] {total_dur:.2f}s @ {fps}fps ({total_frames} frames) -> {out_mp4}", flush=True)

    proc = subprocess.Popen([
        "ffmpeg", "-y", "-v", "warning",
        "-f", "image2pipe", "-vcodec", "mjpeg", "-r", str(fps), "-i", "-",
        "-i", final_wav,
        "-c:v", "libx264", "-preset", "medium", "-b:v", bitrate, "-maxrate", bitrate, "-bufsize", "24M",
        "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
        "-c:a", "aac", "-b:a", "320k", "-ar", "48000", "-shortest", "-movflags", "+faststart",
        out_mp4
    ], stdin=subprocess.PIPE)

    with sync_playwright() as p:
        b = p.chromium.launch()
        page = b.new_page(viewport={"width": 1080, "height": 1920}, device_scale_factor=1)
        page.goto("file:///" + HTML_PATH.replace("\\", "/"), wait_until="networkidle")
        page.evaluate("() => document.fonts.ready")
        page.evaluate("([m, b, c]) => { window.initMode(m); window.BEAT_TIMINGS = b; window.WORD_CHUNKS = c; }", [mode, beat_timings, word_chunks])
        for i in range(total_frames):
            page.evaluate("(t) => window.renderAt(t)", i / fps)
            proc.stdin.write(page.screenshot(type="jpeg", quality=92))
        b.close()

    proc.stdin.close()
    if proc.wait() != 0:
        raise RuntimeError(f"FFmpeg failed for {mode}")

if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--audio-only", action="store_true")
    args = ap.parse_args()

    # Build mastered audio for all 3 native versions
    yt_wav, yt_dur, yt_bt, yt_wc = prepare_audio_only("yt", "end_yt", speed=1.18)
    ig_wav, ig_dur, ig_bt, ig_wc = prepare_audio_only("ig", "end_ig", speed=1.16)
    fb_wav, fb_dur, fb_bt, fb_wc = prepare_audio_only("fb", "end_fb", speed=1.14)
    print(f"AUDIO READY | YT={yt_dur:.2f}s | IG={ig_dur:.2f}s | FB={fb_dur:.2f}s")

    if args.audio_only:
        shutil.copy2(yt_wav, os.path.join(ART_DIR, "loop2_yt_master_preview.wav"))
        sys.exit(0)

    yt_mp4 = os.path.join(OUT_DIR, "BharatLens_TradeHatTrick_YT_60fps.mp4")
    ig_mp4 = os.path.join(OUT_DIR, "BharatLens_TradeHatTrick_IG_30fps.mp4")
    fb_mp4 = os.path.join(OUT_DIR, "BharatLens_TradeHatTrick_FB_30fps.mp4")

    render_video_variant("yt", 60, "16M", yt_mp4, yt_wav, yt_dur, yt_bt, yt_wc)
    render_video_variant("ig", 30, "12M", ig_mp4, ig_wav, ig_dur, ig_bt, ig_wc)
    render_video_variant("fb", 30, "14M", fb_mp4, fb_wav, fb_dur, fb_bt, fb_wc)

    shutil.copy2(yt_mp4, os.path.join(EASY_VID_DIR, "2026-12-23_Loop2_TradeHatTrick_YT_60fps.mp4"))
    shutil.copy2(yt_mp4, os.path.join(ART_DIR, "BharatLens_TradeHatTrick_YT_60fps.mp4"))
    print("ALL 3 PLATFORM-NATIVE VIDEOS RENDERED SUCCESSFULLY!")
