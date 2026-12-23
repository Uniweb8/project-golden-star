import asyncio
import json
import os
import edge_tts
import soundfile as sf
import numpy as np
import subprocess
import sys

sys.path.insert(0, r"C:\Users\HP\.gemini\antigravity\scratch\Project-Golden-Star\scripts")
from audio_pro_engine import SR

WORK = r"C:\Users\HP\.gemini\antigravity\scratch\Project-Golden-Star\workspace\02_hanger\loop4_voice"
os.makedirs(WORK, exist_ok=True)

# Ultra-crisp 28-32s High-Voltage Script (Zero Jargon, 100% Audio-Visual Match, Exact Phonetics!)
LINES = [
    {"id": "c1", "beat": 1, "text": "इंसानों से पहले अंतरिक्ष में जा रही है भारत की ये रोबोट — नाम है व्योममित्र!"},
    {"id": "c2", "beat": 2, "text": "इसरो की इस हाफ़-ह्यूमनॉइड रोबोट के पैर नहीं हैं, क्योंकि अंतरिक्ष में ज़ीरो ग्रैविटी होती है!"},
    {"id": "c3", "beat": 3, "text": "ये हिंदी और अंग्रेज़ी दोनों बोलती है, स्विच पैनल चलाती है, और ऑक्सीजन व तापमान की जांच करती है!"},
    {"id": "c4", "beat": 4, "text": "दो हज़ार सत्ताईस की शुरुआत में ये गगनयान जी-वन मिशन पर उड़ान भरकर इंसानों का रास्ता साफ़ करेगी!"},
    # Modular Endings (strictly tailored per platform — 1 single debatable question!)
    {"id": "end_yt", "beat": 5, "text": "क्या ए-आई रोबोट अंतरिक्ष में इंसानों की जगह ले लेंगे? कमेंट में बताएं — क्योंकि—"},
    {"id": "end_ig", "beat": 5, "text": "इस जानकारी को अभी सेव करें, अपने दोस्त को शेयर करें और रोज़ ऐसे डेटा के लिए फॉलो करें!"},
    {"id": "end_fb", "beat": 5, "text": "क्या ए-आई रोबोट अंतरिक्ष में इंसानों की जगह ले लेंगे? हाँ या नहीं, कमेंट में अपनी राय लिखें!"}
]

VOICE = "hi-IN-SwaraNeural"

async def synth_one(text: str, mp3: str):
    for attempt in range(5):
        try:
            comm = edge_tts.Communicate(text, VOICE)
            await comm.save(mp3)
            if os.path.exists(mp3) and os.path.getsize(mp3) > 1000:
                return
        except Exception as e:
            print(f"Retry {attempt+1} for {os.path.basename(mp3)}: {e}", flush=True)
            await asyncio.sleep(2.0 * (attempt + 1))
    raise RuntimeError(f"Failed to synthesize {mp3}")

async def synth_all():
    chunks = []
    meta = {"sr": SR, "items": []}
    cur = 0.0
    for it in LINES:
        mp3 = os.path.join(WORK, f"{it['id']}.mp3")
        wav = os.path.join(WORK, f"{it['id']}.wav")
        if not (os.path.exists(wav) and os.path.getsize(wav) > 5000):
            await synth_one(it["text"], mp3)
            subprocess.run(["ffmpeg", "-y", "-v", "warning", "-i", mp3, "-ar", str(SR), "-ac", "1", wav], check=True)
            await asyncio.sleep(0.6)
        y, _ = sf.read(wav, dtype="float32")
        dur = len(y) / SR
        meta["items"].append({
            "id": it["id"], "beat": it["beat"],
            "start": round(cur, 4), "end": round(cur + dur, 4),
            "dur": round(dur, 4), "text": it["text"]
        })
        chunks.append(y)
        cur += dur
    full_wav = os.path.join(WORK, "loop4_raw.wav")
    meta_json = os.path.join(WORK, "loop4_meta.json")
    sf.write(full_wav, np.concatenate(chunks), SR)
    with open(meta_json, "w", encoding="utf-8") as f:
        json.dump(meta, f, ensure_ascii=False, indent=2)
    print(f"LOOP4 VOICE READY ({VOICE}): {cur:.2f}s", flush=True)

asyncio.run(synth_all())
