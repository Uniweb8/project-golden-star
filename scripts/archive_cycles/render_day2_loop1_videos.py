"""
Day 2 Loop 1 (Cycle 5) — Render All 3 Native Videos (YT 60fps, IG 30fps, FB 30fps)
100% Section 9 Compliant:
- Studio FFmpeg Warmth EQ + Compressor (-14 LUFS) + Rhythmic 114 BPM BGM (-21dB) + Sidechain Ducking
- Targeted SFX: Space Whoosh (00:00), Servo Click (Scene 2), Crisp UI Ticks (Scene 3), Deep Sub-Bass Boom (Scene 4 & 5)
- Zero-Glitch 6-Shot B-Roll Rotation + Borderless Kinetic Captions
- Usage:
    python scripts/render_day2_loop1_videos.py --audio-only   (for Step 3.3 Audio Audit!)
    python scripts/render_day2_loop1_videos.py                (renders all 3 MP4s)
"""
import base64
import json
import os
import shutil
import subprocess
import sys
from playwright.sync_api import sync_playwright

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from audio_pro_engine import build_broadcast_mix

BASE = r"C:\Users\HP\.gemini\antigravity\scratch\Project-Golden-Star"
VOICE_DIR = os.path.join(BASE, "workspace", "02_hanger", "day2_loop1_voice")
BROLL_DIR = os.path.join(BASE, "workspace", "02_hanger", "day2_loop1_broll")
OUT_DIR = os.path.join(BASE, "workspace", "05_finished_good", "day2_loop1_2026_12_24")
READY_DIR = r"C:\Users\HP\Videos\BharatLens_Ready"
ARTIFACT_DIR = r"C:\Users\HP\.gemini\antigravity\brain\2a11192a-dfa4-417e-9ef2-9474ed1613dd"
TEMPLATE_HTML = os.path.join(BASE, "scripts", "reentry_short_9x16.html")

os.makedirs(OUT_DIR, exist_ok=True)
os.makedirs(READY_DIR, exist_ok=True)


def b64_img(fname: str) -> str:
    with open(os.path.join(BROLL_DIR, fname), "rb") as f:
        return "data:image/jpeg;base64," + base64.b64encode(f.read()).decode("ascii")


def build_sfx_events(meta: dict) -> list:
    events = [{"type": "whoosh", "time": 0.05, "gain": 0.65}]
    for ln in meta["lines"]:
        sc = ln["scene"]
        st = ln["start"]
        if sc == 2:
            events.append({"type": "servo", "time": st + 0.05, "gain": 0.55})
        elif sc == 3:
            events.append({"type": "tick", "time": st + 0.08, "gain": 0.55})
            events.append({"type": "tick", "time": st + 0.85, "gain": 0.50})
        elif sc == 4:
            events.append({"type": "boom", "time": st + 0.05, "gain": 0.72})
        elif sc == 5:
            events.append({"type": "boom", "time": st + 0.05, "gain": 0.78})
        elif sc == 6:
            events.append({"type": "whoosh", "time": st + 0.04, "gain": 0.55})
    return events


def prepare_audio():
    durs = {}
    for plat in ("yt", "ig", "fb"):
        raw_wav = os.path.join(VOICE_DIR, f"voice_{plat}_raw.wav")
        meta_json = os.path.join(VOICE_DIR, f"voice_{plat}_meta.json")
        with open(meta_json, "r", encoding="utf-8") as f:
            meta = json.load(f)
        dur = float(meta["duration"])
        durs[plat] = dur
        work_dir = os.path.join(VOICE_DIR, f"mix_{plat}")
        os.makedirs(work_dir, exist_ok=True)
        final_wav = os.path.join(VOICE_DIR, f"master_{plat}.wav")
        build_broadcast_mix(raw_wav, build_sfx_events(meta), dur, work_dir, final_wav)
    shutil.copyfile(os.path.join(VOICE_DIR, "master_yt.wav"), os.path.join(ARTIFACT_DIR, "day2_loop1_yt_master_preview.wav"))
    print(f"DAY2-L1 AUDIO READY | YT={durs['yt']:.2f}s | IG={durs['ig']:.2f}s | FB={durs['fb']:.2f}s")
    return durs


def render_one(plat: str, fps: int, bitrate: str, out_mp4: str, bg_map: dict):
    meta_json = os.path.join(VOICE_DIR, f"voice_{plat}_meta.json")
    master_wav = os.path.join(VOICE_DIR, f"master_{plat}.wav")
    with open(meta_json, "r", encoding="utf-8") as f:
        meta = json.load(f)
    dur = float(meta["duration"])
    total_frames = int(round(dur * fps))

    with open(TEMPLATE_HTML, "r", encoding="utf-8") as f:
        html = f.read()
    for k, v in bg_map.items():
        html = html.replace(k, v)
    html = html.replace("__TIMELINE_JSON__", json.dumps(meta, ensure_ascii=False))
    html = html.replace("__MODE__", plat)

    tmp_html = os.path.join(VOICE_DIR, f"render_{plat}.html")
    with open(tmp_html, "w", encoding="utf-8") as f:
        f.write(html)

    print(f"Rendering DAY2-L1 [{plat.upper()}] {dur:.2f}s @ {fps}fps ({total_frames} frames) -> {out_mp4}")

    ff = subprocess.Popen(
        [
            "ffmpeg", "-y", "-v", "warning",
            "-f", "image2pipe", "-vcodec", "mjpeg", "-r", str(fps), "-i", "-",
            "-i", master_wav,
            "-c:v", "libx264", "-preset", "medium", "-b:v", bitrate, "-maxrate", bitrate, "-bufsize", "16M",
            "-pix_fmt", "yuv420p", "-movflags", "+faststart",
            "-c:a", "aac", "-b:a", "320k", "-ar", "48000",
            "-shortest", out_mp4,
        ],
        stdin=subprocess.PIPE,
    )

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1080, "height": 1920}, device_scale_factor=1)
        page.goto("file:///" + tmp_html.replace("\\", "/"), wait_until="networkidle")
        page.wait_for_timeout(300)
        for frame_i in range(total_frames):
            t = frame_i / fps
            page.evaluate(f"window.renderFrame({t:.4f})")
            jpg = page.screenshot(type="jpeg", quality=92)
            ff.stdin.write(jpg)
        browser.close()

    ff.stdin.close()
    ret = ff.wait()
    if ret != 0:
        raise RuntimeError(f"FFmpeg failed for {plat} with code {ret}")


def main():
    audio_only = "--audio-only" in sys.argv
    prepare_audio()
    if audio_only:
        return

    bg_map = {
        "__BG1__": b64_img("shot1_reentry.jpg"),
        "__BG2__": b64_img("shot2_heatshield.jpg"),
        "__BG3__": b64_img("shot3_parachutes.jpg"),
        "__BG4__": b64_img("shot4_navy.jpg"),
        "__BG5__": b64_img("shot5_astronauts.jpg"),
        "__BG6__": b64_img("shot6_orbit.jpg"),
    }

    yt_mp4 = os.path.join(OUT_DIR, "ISRO-Gaganyaan-1600C-Reentry-Heat-Shield-Part3-Hindi.mp4")
    ig_mp4 = os.path.join(OUT_DIR, "ISRO-Gaganyaan-Reentry-IG-30fps.mp4")
    fb_mp4 = os.path.join(OUT_DIR, "ISRO-Gaganyaan-Reentry-FB-30fps.mp4")

    render_one("yt", 60, "15M", yt_mp4, bg_map)
    shutil.copyfile(yt_mp4, os.path.join(READY_DIR, os.path.basename(yt_mp4)))
    render_one("ig", 30, "9200k", ig_mp4, bg_map)
    render_one("fb", 30, "9200k", fb_mp4, bg_map)
    print("ALL 3 DAY2-L1 ZERO-GLITCH 6-SHOT VIDEOS RENDERED SUCCESSFULLY!")


if __name__ == "__main__":
    main()
