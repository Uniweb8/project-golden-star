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

WORK = r"C:\Users\HP\.gemini\antigravity\scratch\Project-Golden-Star\workspace\02_hanger\loop3_voice"
os.makedirs(WORK, exist_ok=True)

# 100% natural Hindi phonetics (zero mashed acronyms, zero "जी सात" bugs!)
LINES = [
    {"id": "c1", "beat": 1, "text": "आठ हज़ार से ज़्यादा टेस्ट पूरे! क्या भारत बनने जा रहा है दुनिया का चौथा ह्यूमन स्पेसफ्लाइट सुपरपावर?"},
    {"id": "c2", "beat": 2, "text": "अंतरिक्ष में इंसान भेजने के लिए इसरो ने दिसंबर दो हज़ार छब्बीस में दो बड़े सुरक्षा टेस्ट पास कर लिए!"},
    {"id": "c3", "beat": 3, "text": "पंद्रह दिसंबर को नया पैराशूट सिस्टम और अठारह दिसंबर को छह टन कैप्सूल का समुद्री रिकवरी टेस्ट सफल रहा!"},
    {"id": "c4", "beat": 4, "text": "ह्यूमन-रेटेड एल-वी-एम-थ्री रॉकेट और क्रू एस्केप सिस्टम पूरी तरह जुड़ चुके हैं!"},
    {"id": "c5", "beat": 5, "text": "अब पहला बिना क्रू वाला जी-वन मिशन दो हज़ार सत्ताईस की पहली तिमाही में, और भारतीय अंतरिक्ष यात्री नवंबर दो हज़ार अट्ठाईस में उड़ान भरेंगे!"},
    {"id": "c6", "beat": 6, "text": "रूस, अमेरिका और चीन के बाद भारत होगा दुनिया का चौथा देश, जो खुद इंसान को अंतरिक्ष में भेजेगा!"},
    # Modular Endings (strictly tailored per platform)
    {"id": "end_yt", "beat": 7, "text": "और इसी इतिहास के लिए इसरो ने कर लिए हैं—"},
    {"id": "end_ig", "beat": 7, "text": "गगनयान की इस पूरी टाइमलाइन को अभी सेव करें, अपने दोस्त को शेयर करें और डेली स्पेस डेटा के लिए फॉलो करें!"},
    {"id": "end_fb", "beat": 7, "text": "क्या सुरक्षा के लिए दो हज़ार अट्ठाईस तक इंतज़ार सही फैसला है? हाँ या नहीं, कमेंट में अपनी राय लिखें!"}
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
            await asyncio.sleep(0.8)
        y, _ = sf.read(wav, dtype="float32")
        dur = len(y) / SR
        meta["items"].append({
            "id": it["id"], "beat": it["beat"],
            "start": round(cur, 4), "end": round(cur + dur, 4),
            "dur": round(dur, 4), "text": it["text"]
        })
        chunks.append(y)
        cur += dur
    full_wav = os.path.join(WORK, "loop3_raw.wav")
    meta_json = os.path.join(WORK, "loop3_meta.json")
    sf.write(full_wav, np.concatenate(chunks), SR)
    with open(meta_json, "w", encoding="utf-8") as f:
        json.dump(meta, f, ensure_ascii=False, indent=2)
    print(f"LOOP3 VOICE READY ({VOICE}): {cur:.2f}s", flush=True)

asyncio.run(synth_all())
