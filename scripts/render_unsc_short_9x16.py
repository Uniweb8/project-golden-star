import json
import os
import shutil
import subprocess
from playwright.sync_api import sync_playwright

FINAL_WAV = r"C:\Users\HP\.gemini\antigravity\scratch\content-studio\scripts\bharatlens_claribel_build\final_mix.wav"
TIMINGS_JSON = r"C:\Users\HP\.gemini\antigravity\brain\2a11192a-dfa4-417e-9ef2-9474ed1613dd\browser_sandbox\downloads\bharatlens_claribel_timings.json"
HTML_PATH = r"C:\Users\HP\.gemini\antigravity\scratch\Project-Golden-Star\scripts\unsc_short_9x16.html"
OUT_MP4 = r"C:\Users\HP\.gemini\antigravity\scratch\Project-Golden-Star\workspace\05_finished_good\test_cycle_2026_12_23\BharatLens_UNSC_Short_9x16.mp4"
ART_MP4 = r"C:\Users\HP\.gemini\antigravity\brain\2a11192a-dfa4-417e-9ef2-9474ed1613dd\BharatLens_UNSC_Short_9x16.mp4"

os.makedirs(os.path.dirname(OUT_MP4), exist_ok=True)
TEMPO = 1.08
FPS = 25

def get_duration(path: str) -> float:
    return float(subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1", path
    ], text=True).strip())

with open(TIMINGS_JSON, "r", encoding="utf-8") as f:
    tmeta = json.load(f)

total_dur = get_duration(FINAL_WAV)
scene_bounds = {}
custom_captions = []
for ln in tmeta["lines"]:
    sc = ln["scene"]
    s, e = round(ln["start"] / TEMPO, 3), round(ln["end"] / TEMPO, 3)
    if sc not in scene_bounds: scene_bounds[sc] = [s, e]
    else: scene_bounds[sc][1] = e
    txt = ln["text"].replace("यू एन एस सी", "UNSC").replace("दो हज़ार अट्ठाईस से उनतीस", "2028–29").replace("भारत लेंस", "BharatLens")
    custom_captions.append([s, e, txt])

scene_windows = [
    {"name": f"scene{sc}", "start": scene_bounds[sc][0], "end": total_dur if sc == 4 else scene_bounds[sc][1]}
    for sc in sorted(scene_bounds.keys())
]

total_frames = int(round(total_dur * FPS))
print(f"Rendering 9:16 Vertical Short/Reel: {total_dur:.2f}s -> {total_frames} frames @ {FPS}fps", flush=True)

proc = subprocess.Popen([
    "ffmpeg", "-y", "-v", "warning",
    "-f", "image2pipe", "-vcodec", "mjpeg", "-r", str(FPS), "-i", "-",
    "-i", FINAL_WAV,
    "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
    "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart",
    OUT_MP4
], stdin=subprocess.PIPE)

with sync_playwright() as p:
    b = p.chromium.launch()
    page = b.new_page(viewport={"width": 1080, "height": 1920}, device_scale_factor=1)
    page.goto("file:///" + HTML_PATH.replace("\\", "/"), wait_until="networkidle")
    page.evaluate("() => document.fonts.ready")
    page.evaluate("([w, c]) => { window.SCENE_TIMINGS = w; window.CUSTOM_CAPTIONS = c; }", [scene_windows, custom_captions])
    for i in range(total_frames):
        page.evaluate("(t) => window.renderAt(t)", i / FPS)
        proc.stdin.write(page.screenshot(type="jpeg", quality=90))
    b.close()

proc.stdin.close()
if proc.wait() != 0:
    raise RuntimeError("FFmpeg failed")
shutil.copy2(OUT_MP4, ART_MP4)
print("SUCCESS! 9:16 Short/Reel saved:", OUT_MP4, flush=True)
