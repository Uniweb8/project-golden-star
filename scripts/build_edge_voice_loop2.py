import asyncio
import json
import os
import edge_tts
import soundfile as sf
import numpy as np
import subprocess

import sys
sys.path.insert(0, r"C:\Users\HP\.gemini\antigravity\scratch\Project-Golden-Star\scripts")
from audio_pro_engine import trim_silence_and_speed, build_broadcast_mix, SR

WORK = r"C:\Users\HP\.gemini\antigravity\scratch\Project-Golden-Star\workspace\02_hanger\loop2_edge_build"
ART_DIR = r"C:\Users\HP\.gemini\antigravity\brain\2a11192a-dfa4-417e-9ef2-9474ed1613dd"
os.makedirs(WORK, exist_ok=True)

LINES = [
    {"id": "c1", "beat": 1, "text": "दो अरब लोगों का बाज़ार, और निन्यानवे परसेंट भारतीय सामान टैक्स फ्री!"},
    {"id": "c2", "beat": 2, "text": "दुनिया की चौथी सबसे बड़ी अर्थव्यवस्था भारत ने महज़ पांच दिनों में रच दिया इतिहास!"},
    {"id": "c3", "beat": 3, "text": "सोलह दिसंबर को ब्रुसेल्स में साइन हुई भारत ई-यू एफ-टी-ए, यानी मदर ऑफ ऑल डील्स!"},
    {"id": "c4", "beat": 4, "text": "कपड़ा, लेदर, जेम्स और इंजीनियरिंग एक्सपोर्ट पर यूरोप में टैरिफ़ शून्य!"},
    {"id": "c5", "beat": 5, "text": "सिर्फ यही नहीं, बारह दिसंबर को कनाडा के साथ सी-ई-पी-ए और अमेरिका के साथ अंतरिम ट्रेड पैक्ट भी तैयार!"},
    {"id": "c6", "beat": 6, "text": "चौबीस ट्रिलियन डॉलर की शक्ति के साथ अब सभी जी-सात देशों से जुड़ चुका है भारत!"},
    {"id": "end_yt", "beat": 7, "text": "और यही वो महाडील है, जिसने खोल दिया है भारत के लिए—"},
    {"id": "end_ig", "beat": 7, "text": "इस पूरी लिस्ट को अभी सेव करें, अपने दोस्त को शेयर करें और डेली डेटा के लिए फॉलो करें!"},
    {"id": "end_fb", "beat": 7, "text": "क्या भारत दो हज़ार सत्ताईस में बनेगा नया एक्सपोर्ट सुपरपावर? हाँ या नहीं, कमेंट में अपनी राय लिखें!"}
]

VOICE = "hi-IN-MadhurNeural"

async def synth_one(text: str, mp3: str):
    for attempt in range(4):
        try:
            comm = edge_tts.Communicate(text, VOICE)
            await comm.save(mp3)
            if os.path.exists(mp3) and os.path.getsize(mp3) > 1000:
                return
        except Exception as e:
            print(f"Retry {attempt+1} for {mp3}: {e}")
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
            await asyncio.sleep(1.0)
        y, _ = sf.read(wav, dtype="float32")
        dur = len(y) / SR
        meta["items"].append({"id": it["id"], "beat": it["beat"], "start": round(cur, 4), "end": round(cur + dur, 4), "dur": round(dur, 4), "text": it["text"]})
        chunks.append(y)
        cur += dur
    full_wav = os.path.join(WORK, "edge_master_raw.wav")
    meta_json = os.path.join(WORK, "edge_master_meta.json")
    sf.write(full_wav, np.concatenate(chunks), SR)
    with open(meta_json, "w", encoding="utf-8") as f:
        json.dump(meta, f, ensure_ascii=False, indent=2)
    print(f"Synthesized FULL raw {VOICE}: {cur:.2f}s")

asyncio.run(synth_all())
