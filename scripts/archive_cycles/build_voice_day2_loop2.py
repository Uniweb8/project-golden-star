"""
Day 2 Loop 2 (Cycle 6) — ISRO Gaganyaan • Part 4 (Grand Finale):
4 Indian Astronauts & Their Brutal 8G Spaceflight Training
100% Section 9 Human-Feel Voice Engineering:
- Tight ~28–30s viral duration (6 shots x ~4.8s = ZERO static holds!)
- Separate Display Text vs. Spoken Phonetic Text (ZERO mispronunciations!)
- Conversational Hindi (ZERO bookish 'व'!)
- Dynamic per-line rate & pitch + dramatic micro-pauses
"""
import asyncio
import json
import os
import subprocess
import edge_tts
import numpy as np
import soundfile as sf

BASE = r"C:\Users\HP\.gemini\antigravity\scratch\Project-Golden-Star"
OUT_DIR = os.path.join(BASE, "workspace", "02_hanger", "day2_loop2_voice")
os.makedirs(OUT_DIR, exist_ok=True)

VOICE = "hi-IN-SwaraNeural"
SR = 48000

COMMON_LINES = [
    {
        "scene": 1,
        "display": "सोचिए... 560 किलो वज़न झेलकर भी ये 4 भारतीय हीरो बेहोश नहीं होते!",
        "spoken": "सोचिए... पाँच सौ साठ किलो वज़न झेलकर भी... ये चार भारतीय हीरो बेहोश नहीं होते!",
        "rate": "+18%",
        "pitch": "+2Hz",
        "pre_pause": 0.0,
    },
    {
        "scene": 2,
        "display": "रूस में हुई 8G ट्रेनिंग में शरीर 8 गुना भारी हो जाता है— फिर भी रॉकेट कंट्रोल करना होता है!",
        "spoken": "रूस में हुई एट जी ट्रेनिंग में शरीर आठ गुना भारी हो जाता है— फिर भी रॉकेट कंट्रोल करना होता है!",
        "rate": "+17%",
        "pitch": "-2Hz",
        "pre_pause": 0.18,
    },
    {
        "scene": 3,
        "display": "60 फाइटर पायलटों में से चुने गए ये 4 जाँबाज़, Zero-Gravity में तैरकर ट्रेनिंग ले चुके हैं।",
        "spoken": "साठ फाइटर पायलटों में से चुने गए ये चार जाँबाज़, ज़ीरो ग्रेविटी में तैरकर ट्रेनिंग ले चुके हैं।",
        "rate": "+18%",
        "pitch": "+1Hz",
        "pre_pause": 0.14,
    },
    {
        "scene": 4,
        "display": "माइनस 20°C बर्फीले जंगल से +50°C रेगिस्तान तक— हर ख़तरे में सर्वाइवल पास किया है!",
        "spoken": "माइनस बीस डिग्री बर्फीले जंगल से, पचास डिग्री रेगिस्तान तक— हर ख़तरे में सर्वाइवल पास किया है!",
        "rate": "+17%",
        "pitch": "+0Hz",
        "pre_pause": 0.14,
    },
    {
        "scene": 5,
        "display": "400 km ऊपर 3 दिन रहकर, भारत इंसान भेजने वाला दुनिया का चौथा देश बनेगा!",
        "spoken": "चार सौ किलोमीटर ऊपर तीन दिन रहकर... भारत इंसान भेजने वाला दुनिया का चौथा देश बनेगा!",
        "rate": "+17%",
        "pitch": "-1Hz",
        "pre_pause": 0.16,
    },
]

ENDINGS = {
    "yt": {
        "scene": 6,
        "display": "बताइए— भारत को पहले चाँद पर इंसान भेजना चाहिए या स्पेस स्टेशन बनाना चाहिए? कमेंट करें, और एक पल...",
        "spoken": "बताइए— भारत को पहले चाँद पर इंसान भेजना चाहिए, या स्पेस स्टेशन बनाना चाहिए? कमेंट करें, और एक पल...",
        "rate": "+17%",
        "pitch": "+2Hz",
        "pre_pause": 0.14,
    },
    "ig": {
        "scene": 6,
        "display": "बताइए— भारत को पहले चाँद पर इंसान भेजना चाहिए या स्पेस स्टेशन बनाना चाहिए? सेव करें और कमेंट करें!",
        "spoken": "बताइए— भारत को पहले चाँद पर इंसान भेजना चाहिए, या स्पेस स्टेशन बनाना चाहिए? सेव करें और कमेंट करें!",
        "rate": "+17%",
        "pitch": "+2Hz",
        "pre_pause": 0.14,
    },
    "fb": {
        "scene": 6,
        "display": "भारत को पहले चाँद पर इंसान भेजना चाहिए या स्पेस स्टेशन बनाना चाहिए? कमेंट में लिखें!",
        "spoken": "भारत को पहले चाँद पर इंसान भेजना चाहिए, या स्पेस स्टेशन बनाना चाहिए? कमेंट में लिखें!",
        "rate": "+16%",
        "pitch": "+2Hz",
        "pre_pause": 0.14,
    },
}


async def synth_one(spoken_text: str, rate: str, pitch: str, out_mp3: str, out_wav: str):
    comm = edge_tts.Communicate(spoken_text, VOICE, rate=rate, pitch=pitch)
    await comm.save(out_mp3)
    subprocess.run(
        [
            "ffmpeg", "-y", "-v", "warning", "-i", out_mp3,
            "-af", "silenceremove=start_periods=1:start_duration=0.015:start_threshold=-42dB:stop_periods=-1:stop_duration=0.14:stop_threshold=-42dB,aresample=48000",
            "-ac", "1", out_wav,
        ],
        check=True,
    )


async def build_all():
    common_wavs = []
    for i, item in enumerate(COMMON_LINES, start=1):
        mp3 = os.path.join(OUT_DIR, f"c{i}.mp3")
        wav = os.path.join(OUT_DIR, f"c{i}.wav")
        await synth_one(item["spoken"], item["rate"], item["pitch"], mp3, wav)
        common_wavs.append((item, wav))

    for plat, end_item in ENDINGS.items():
        mp3 = os.path.join(OUT_DIR, f"end_{plat}.mp3")
        wav = os.path.join(OUT_DIR, f"end_{plat}.wav")
        await synth_one(end_item["spoken"], end_item["rate"], end_item["pitch"], mp3, wav)

        pieces = []
        lines_meta = []
        cur_t = 0.0
        all_items = common_wavs + [(end_item, wav)]

        for meta, wpath in all_items:
            pre_s = meta.get("pre_pause", 0.0)
            if pre_s > 0:
                pieces.append(np.zeros(int(pre_s * SR), dtype=np.float32))
                cur_t += pre_s
            y, _ = sf.read(wpath, dtype="float32")
            if y.ndim > 1:
                y = np.mean(y, axis=1)
            dur = len(y) / SR
            lines_meta.append({
                "scene": meta["scene"],
                "start": round(cur_t, 3),
                "end": round(cur_t + dur, 3),
                "text": meta["display"],
            })
            pieces.append(y)
            cur_t += dur

        # Seamless 0.08s loop tail
        pieces.append(np.zeros(int(0.08 * SR), dtype=np.float32))
        cur_t += 0.08

        full_wav = os.path.join(OUT_DIR, f"voice_{plat}_raw.wav")
        sf.write(full_wav, np.clip(np.concatenate(pieces), -0.95, 0.95), SR)

        # Enforce ZERO-GAP continuous scene boundaries
        for idx in range(len(lines_meta) - 1):
            lines_meta[idx]["end"] = lines_meta[idx + 1]["start"]
        lines_meta[-1]["end"] = round(cur_t, 3)

        meta_path = os.path.join(OUT_DIR, f"voice_{plat}_meta.json")
        with open(meta_path, "w", encoding="utf-8") as f:
            json.dump({"duration": round(cur_t, 3), "lines": lines_meta}, f, ensure_ascii=False, indent=2)

        print(f"[DAY2-L2 VOICE {plat.upper()}] {cur_t:.2f}s -> {full_wav}")


if __name__ == "__main__":
    asyncio.run(build_all())
