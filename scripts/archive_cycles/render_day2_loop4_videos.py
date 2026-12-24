"""
Day 2 Loop 4 (Cycle 8) — Render All 3 Native Videos (BrahMos-2 Mach 8 Hypersonic)
"""
import base64, json, os, shutil, subprocess, sys
from playwright.sync_api import sync_playwright

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from audio_pro_engine import build_broadcast_mix

BASE = r"C:\Users\HP\.gemini\antigravity\scratch\Project-Golden-Star"
VOICE_DIR = os.path.join(BASE, "workspace", "02_hanger", "day2_loop4_voice")
BROLL_DIR = os.path.join(BASE, "workspace", "02_hanger", "day2_loop4_broll")
OUT_DIR = os.path.join(BASE, "workspace", "05_finished_good", "day2_loop4_2026_12_24")
ARTIFACT_DIR = r"C:\Users\HP\.gemini\antigravity\brain\2a11192a-dfa4-417e-9ef2-9474ed1613dd"
TEMPLATE_HTML = os.path.join(BASE, "scripts", "brahmos_short_9x16.html")
os.makedirs(OUT_DIR, exist_ok=True)

def b64_img(fname: str) -> str:
    with open(os.path.join(BROLL_DIR, fname), "rb") as f:
        return "data:image/jpeg;base64," + base64.b64encode(f.read()).decode("ascii")

def build_sfx_events(meta: dict) -> list:
    events = [{"type": "whoosh", "time": 0.05, "gain": 0.65}]
    for ln in meta["lines"]:
        sc, st = ln["scene"], ln["start"]
        if sc == 2: events.append({"type": "boom", "time": st + 0.05, "gain": 0.72})
        elif sc == 3:
            events.append({"type": "tick", "time": st + 0.08, "gain": 0.55})
            events.append({"type": "tick", "time": st + 0.85, "gain": 0.50})
        elif sc == 4: events.append({"type": "servo", "time": st + 0.05, "gain": 0.58})
        elif sc == 5: events.append({"type": "boom", "time": st + 0.05, "gain": 0.80})
        elif sc == 6: events.append({"type": "whoosh", "time": st + 0.04, "gain": 0.55})
    return events

def prepare_audio():
    durs = {}
    for plat in ("yt", "ig", "fb"):
        raw_wav = os.path.join(VOICE_DIR, f"voice_{plat}_raw.wav")
        with open(os.path.join(VOICE_DIR, f"voice_{plat}_meta.json"), "r", encoding="utf-8") as f:
            meta = json.load(f)
        dur = float(meta["duration"])
        durs[plat] = dur
        work_dir = os.path.join(VOICE_DIR, f"mix_{plat}")
        os.makedirs(work_dir, exist_ok=True)
        build_broadcast_mix(raw_wav, build_sfx_events(meta), dur, work_dir, os.path.join(VOICE_DIR, f"master_{plat}.wav"))
    shutil.copyfile(os.path.join(VOICE_DIR, "master_yt.wav"), os.path.join(ARTIFACT_DIR, "day2_loop4_yt_master_preview.wav"))
    print(f"DAY2-L4 AUDIO READY | YT={durs['yt']:.2f}s | IG={durs['ig']:.2f}s | FB={durs['fb']:.2f}s")
    return durs

def render_one(plat: str, fps: int, bitrate: str, out_mp4: str, bg_map: dict):
    with open(os.path.join(VOICE_DIR, f"voice_{plat}_meta.json"), "r", encoding="utf-8") as f:
        meta = json.load(f)
    dur = float(meta["duration"])
    total_frames = int(round(dur * fps))
    with open(TEMPLATE_HTML, "r", encoding="utf-8") as f:
        html = f.read()
    for k, v in bg_map.items(): html = html.replace(k, v)
    html = html.replace("__TIMELINE_JSON__", json.dumps(meta, ensure_ascii=False)).replace("__MODE__", plat)
    tmp_html = os.path.join(VOICE_DIR, f"render_{plat}.html")
    with open(tmp_html, "w", encoding="utf-8") as f: f.write(html)
    print(f"Rendering DAY2-L4 [{plat.upper()}] {dur:.2f}s @ {fps}fps ({total_frames} frames) -> {out_mp4}")
    ff = subprocess.Popen([
        "ffmpeg", "-y", "-v", "warning",
        "-f", "image2pipe", "-vcodec", "mjpeg", "-r", str(fps), "-i", "-",
        "-i", os.path.join(VOICE_DIR, f"master_{plat}.wav"),
        "-c:v", "libx264", "-preset", "medium", "-b:v", bitrate, "-maxrate", bitrate, "-bufsize", "16M",
        "-pix_fmt", "yuv420p", "-movflags", "+faststart",
        "-c:a", "aac", "-b:a", "320k", "-ar", "48000", "-shortest", out_mp4,
    ], stdin=subprocess.PIPE)
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1080, "height": 1920}, device_scale_factor=1)
        page.goto("file:///" + tmp_html.replace("\\", "/"), wait_until="networkidle")
        page.wait_for_timeout(300)
        for frame_i in range(total_frames):
            page.evaluate(f"window.renderFrame({frame_i / fps:.4f})")
            ff.stdin.write(page.screenshot(type="jpeg", quality=92))
        browser.close()
    ff.stdin.close()
    if ff.wait() != 0: raise RuntimeError(f"FFmpeg failed for {plat}")

def main():
    prepare_audio()
    if "--audio-only" in sys.argv: return
    bg_map = {f"__BG{i}__": b64_img(n) for i, n in enumerate(["shot1_launch.jpg","shot2_mach8.jpg","shot3_navy.jpg","shot4_radar.jpg","shot5_jet.jpg","shot6_orbit.jpg"], start=1)}
    render_one("yt", 60, "15M", os.path.join(OUT_DIR, "India-BrahMos2-Mach8-Hypersonic-Missile-Hindi.mp4"), bg_map)
    render_one("ig", 30, "9200k", os.path.join(OUT_DIR, "India-BrahMos2-IG-30fps.mp4"), bg_map)
    render_one("fb", 30, "9200k", os.path.join(OUT_DIR, "India-BrahMos2-FB-30fps.mp4"), bg_map)
    print("ALL 3 DAY2-L4 VIDEOS RENDERED SUCCESSFULLY!")

if __name__ == "__main__":
    main()
