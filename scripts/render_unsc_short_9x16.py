import json
import os
import shutil
import subprocess
import numpy as np
import soundfile as sf
from pedalboard import Pedalboard, HighpassFilter, PeakFilter, Compressor, Limiter
from playwright.sync_api import sync_playwright

RAW_WAV = r"C:\Users\HP\.gemini\antigravity\brain\2a11192a-dfa4-417e-9ef2-9474ed1613dd\browser_sandbox\downloads\bharatlens_short_40s.wav"
TIMINGS_JSON = r"C:\Users\HP\.gemini\antigravity\brain\2a11192a-dfa4-417e-9ef2-9474ed1613dd\browser_sandbox\downloads\bharatlens_short_40s.json"
WORK_DIR = r"C:\Users\HP\.gemini\antigravity\scratch\Project-Golden-Star\workspace\02_hanger\short_40s_build"
HTML_PATH = r"C:\Users\HP\.gemini\antigravity\scratch\Project-Golden-Star\scripts\unsc_short_9x16.html"
OUT_MP4 = r"C:\Users\HP\.gemini\antigravity\scratch\Project-Golden-Star\workspace\05_finished_good\test_cycle_2026_12_23\BharatLens_UNSC_Short_9x16.mp4"
ART_MP4 = r"C:\Users\HP\.gemini\antigravity\brain\2a11192a-dfa4-417e-9ef2-9474ed1613dd\BharatLens_UNSC_Short_9x16.mp4"

os.makedirs(WORK_DIR, exist_ok=True)
os.makedirs(os.path.dirname(OUT_MP4), exist_ok=True)

TEMPO = 1.18
FPS = 25
SR = 48000

def get_duration(path: str) -> float:
    return float(subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1", path
    ], text=True).strip())

# 1. Speed up cleanly to ~41.5s + resample to 48kHz
fast_wav = os.path.join(WORK_DIR, "voice_fast.wav")
subprocess.run([
    "ffmpeg", "-y", "-v", "warning", "-i", RAW_WAV,
    "-filter:a", f"atempo={TEMPO}", "-ar", str(SR), "-ac", "1", fast_wav
], check=True)

# 2. Gentle studio mastering with Pedalboard + warm ambient bed + scene chimes
audio, sr = sf.read(fast_wav, dtype="float32")
if audio.ndim == 1:
    audio = audio[np.newaxis, :]
else:
    audio = audio.T

board = Pedalboard([
    HighpassFilter(cutoff_frequency_hz=85.0),
    PeakFilter(cutoff_frequency_hz=2600.0, gain_db=2.2, q=1.1),
    PeakFilter(cutoff_frequency_hz=220.0, gain_db=1.2, q=0.9),
    Compressor(threshold_db=-18.0, ratio=2.6, attack_ms=8.0, release_ms=90.0),
    Limiter(threshold_db=-1.2, release_ms=60.0),
])
mastered = board(audio, sr)[0]

# Normalize voice peak cleanly
peak = np.max(np.abs(mastered)) + 1e-9
mastered = mastered * (0.86 / peak)

# Add subtle warm ambient pad + soft scene chimes
with open(TIMINGS_JSON, "r", encoding="utf-8") as f:
    tmeta = json.load(f)

scene_bounds = {}
custom_captions = []
for ln in tmeta["lines"]:
    sc = ln["scene"]
    s, e = round(ln["start"] / TEMPO, 3), round(ln["end"] / TEMPO, 3)
    if sc not in scene_bounds:
        scene_bounds[sc] = [s, e]
    else:
        scene_bounds[sc][1] = e
    txt = (ln["text"]
           .replace("यू एन एस सी", "UNSC")
           .replace("एक सौ बानवे", "192")
           .replace("एक सौ चौरासी", "184")
           .replace("दो हज़ार अट्ठाईस उनतीस", "2028–29")
           .replace("उन्नीस सौ पैंतालीस", "1945")
           .replace("इक्कीसवीं सदी", "21वीं सदी")
           .replace("भारत लेंस", "BharatLens"))
    custom_captions.append([s, e, txt])

n_samples = len(mastered)
t_arr = np.arange(n_samples, dtype=np.float32) / sr
# Soft corporate ambient chord (C3 + G3 + D4) very low under voice
bed = (
    0.012 * np.sin(2 * np.pi * 130.81 * t_arr) +
    0.009 * np.sin(2 * np.pi * 196.00 * t_arr) +
    0.006 * np.sin(2 * np.pi * 293.66 * t_arr)
) * (0.85 + 0.15 * np.sin(2 * np.pi * 0.25 * t_arr))

# Fade bed in/out
fade_n = int(0.4 * sr)
if n_samples > 2 * fade_n:
    bed[:fade_n] *= np.linspace(0, 1, fade_n)
    bed[-fade_n:] *= np.linspace(1, 0, fade_n)

# Add subtle crisp chime on scene transitions (scenes 2, 3, 4)
chime_track = np.zeros(n_samples, dtype=np.float32)
for sc in [2, 3, 4]:
    if sc in scene_bounds:
        start_idx = int(scene_bounds[sc][0] * sr)
        clen = int(0.32 * sr)
        if start_idx + clen < n_samples:
            ct = np.arange(clen, dtype=np.float32) / sr
            env = np.exp(-ct * 11.0)
            chime = 0.045 * (np.sin(2 * np.pi * 880.0 * ct) + 0.5 * np.sin(2 * np.pi * 1320.0 * ct)) * env
            chime_track[start_idx:start_idx + clen] += chime

mix = np.clip(mastered + bed + chime_track, -0.96, 0.96).astype(np.float32)
final_wav = os.path.join(WORK_DIR, "final_mix_40s.wav")
sf.write(final_wav, mix, sr)

total_dur = get_duration(final_wav)
scene_windows = [
    {"name": f"scene{sc}", "start": scene_bounds[sc][0], "end": total_dur if sc == 4 else scene_bounds[sc][1]}
    for sc in sorted(scene_bounds.keys())
]

total_frames = int(round(total_dur * FPS))
print(f"Rendering Upgraded 9:16 Viral Short v2: {total_dur:.2f}s -> {total_frames} frames @ {FPS}fps", flush=True)

proc = subprocess.Popen([
    "ffmpeg", "-y", "-v", "warning",
    "-f", "image2pipe", "-vcodec", "mjpeg", "-r", str(FPS), "-i", "-",
    "-i", final_wav,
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
print(f"SUCCESS! Upgraded 9:16 Short/Reel ({total_dur:.2f}s) saved: {OUT_MP4}", flush=True)
