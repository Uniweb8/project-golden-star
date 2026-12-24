"""
Day 2 Loop 1 (Cycle 5) — ISRO Gaganyaan Part 3: 1,600°C Re-Entry Heat Shield & 10-Parachute Survival
Section 9 Human-Feel Voice Engineering:
- Separate Display Text vs. Spoken Phonetic Text (ZERO mispronunciations!)
- Conversational spoken Hindi (ZERO bookish 'व'!)
- Line-by-line dynamic rate & pitch modulation (breaks flat monotone AI cadence)
- Dramatic micro-pauses (0.18s–0.24s) before shock facts
"""
import asyncio
import json
import os
import subprocess
import edge_tts
import numpy as np
import soundfile as sf

BASE = r"C:\Users\HP\.gemini\antigravity\scratch\Project-Golden-Star"
OUT_DIR = os.path.join(BASE, "workspace", "02_hanger", "day2_loop1_voice")
os.makedirs(OUT_DIR, exist_ok=True)

VOICE = "hi-IN-SwaraNeural"
SR = 48000

# Mandatory Section 9 Phonetic Pre-Processor (Display vs. Spoken strictly separate)
PHONETIC_MAP = [
    ("1,600°C", "सोलह सौ डिग्री सेल्सियस"),
    ("1600°C", "सोलह सौ डिग्री सेल्सियस"),
    ("28,000 km/h", "अट्ठाईस हज़ार किलोमीटर प्रति घंटा"),
    ("25°C", "पच्चीस डिग्री"),
    ("28 km/h", "अट्ठाईस किलोमीटर प्रति घंटा"),
    ("ISRO", "इसरो"),
    ("SpaceX", "स्पेस, एक्स"),
    ("Gaganyaan", "गगनयान"),
    ("Carbon-Phenolic", "कार्बन... फिनॉलिक"),
    ("Heat Shield", "हीट शील्ड"),
    ("Bay of Bengal", "बंगाल की खाड़ी"),
]

def to_spoken(text: str) -> str:
    s = text
    for k, v in PHONETIC_MAP:
        s = s.replace(k, v)
    return s

# 6-Shot Razor-Sharp Viral Script (~27–29s total — 1 shot every ~4.5s, ZERO static 10s holds!)
COMMON_LINES = [
    {
        "scene": 1,
        "display": "सोचिए... 1,600°C की आग से भारतीय एस्ट्रोनॉट्स कैसे बचेंगे?",
        "spoken": "सोचिए... सोलह सौ डिग्री की आग से... हमारे एस्ट्रोनॉट्स कैसे बचेंगे?",
        "rate": "+16%",
        "pitch": "+2Hz",
        "pre_pause": 0.0,
    },
    {
        "scene": 2,
        "display": "28,000 km/h पर बाहर लोहा पिघल जाए— पर ISRO की Heat Shield अंदर सिर्फ़ 25°C रखती है!",
        "spoken": "अट्ठाईस हज़ार की स्पीड पर बाहर लोहा पिघल जाए— पर इसरो की हीट शील्ड... अंदर सिर्फ़ पच्चीस डिग्री रखती है!",
        "rate": "+14%",
        "pitch": "-2Hz",
        "pre_pause": 0.20,
    },
    {
        "scene": 3,
        "display": "फिर एक नहीं, 10 पैराशूट खुलते हैं— और स्पीड सीधे 28 km/h पर आ जाती है!",
        "spoken": "फिर एक नहीं... पूरे दस पैराशूट खुलते हैं— और स्पीड सीधे अट्ठाईस पर आ जाती है!",
        "rate": "+16%",
        "pitch": "+1Hz",
        "pre_pause": 0.16,
    },
    {
        "scene": 4,
        "display": "बंगाल की खाड़ी में उतरते ही, Indian Navy के जहाज़ और हेलीकॉप्टर रेस्क्यू कर लेते हैं।",
        "spoken": "बंगाल की खाड़ी में उतरते ही, इंडियन नेवी के जहाज़ और हेलीकॉप्टर तुरंत रेस्क्यू कर लेते हैं।",
        "rate": "+15%",
        "pitch": "+0Hz",
        "pre_pause": 0.14,
    },
    {
        "scene": 5,
        "display": "ये पूरा सिस्टम SpaceX से कई गुना सस्ता और 100% मेड इन इंडिया है!",
        "spoken": "ये पूरा सिस्टम... स्पेस, एक्स से कई गुना सस्ता, और सौ परसेंट मेड इन इंडिया है!",
        "rate": "+15%",
        "pitch": "-1Hz",
        "pre_pause": 0.16,
    },
]

ENDINGS = {
    "yt": {
        "scene": 6,
        "display": "बताइए— ISRO का सस्ता सिस्टम स्मार्ट है या SpaceX का महंगा कैप्सूल? कमेंट करें, और एक पल...",
        "spoken": "बताइए— इसरो का सस्ता सिस्टम स्मार्ट है, या स्पेस, एक्स का महंगा कैप्सूल? कमेंट करें, और एक पल...",
        "rate": "+15%",
        "pitch": "+2Hz",
        "pre_pause": 0.14,
    },
    "ig": {
        "scene": 6,
        "display": "बताइए— ISRO का सस्ता सिस्टम स्मार्ट है या SpaceX का महंगा कैप्सूल? सेव करें और कमेंट करें!",
        "spoken": "बताइए— इसरो का सस्ता सिस्टम स्मार्ट है, या स्पेस, एक्स का महंगा कैप्सूल? सेव करें और कमेंट करें!",
        "rate": "+15%",
        "pitch": "+2Hz",
        "pre_pause": 0.14,
    },
    "fb": {
        "scene": 6,
        "display": "ISRO का सस्ता सिस्टम स्मार्ट है या SpaceX का महंगा कैप्सूल? कमेंट में कारण बताएं!",
        "spoken": "इसरो का सस्ता सिस्टम स्मार्ट है, या स्पेस, एक्स का महंगा कैप्सूल? कमेंट में कारण बताएं!",
        "rate": "+14%",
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
        await synth_one(to_spoken(item["spoken"]), item["rate"], item["pitch"], mp3, wav)
        common_wavs.append((item, wav))

    for plat, end_item in ENDINGS.items():
        mp3 = os.path.join(OUT_DIR, f"end_{plat}.mp3")
        wav = os.path.join(OUT_DIR, f"end_{plat}.wav")
        await synth_one(to_spoken(end_item["spoken"]), end_item["rate"], end_item["pitch"], mp3, wav)

        pieces = []
        lines_meta = []
        cur_t = 0.0
        all_items = common_wavs + [(end_item, wav)]

        for idx, (meta, wpath) in enumerate(all_items):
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

        # Enforce ZERO-GAP continuous scene boundaries for captions/scenes
        for idx in range(len(lines_meta) - 1):
            lines_meta[idx]["end"] = lines_meta[idx + 1]["start"]
        lines_meta[-1]["end"] = round(cur_t, 3)

        meta_path = os.path.join(OUT_DIR, f"voice_{plat}_meta.json")
        with open(meta_path, "w", encoding="utf-8") as f:
            json.dump({"duration": round(cur_t, 3), "lines": lines_meta}, f, ensure_ascii=False, indent=2)

        print(f"[DAY2-L1 VOICE {plat.upper()}] {cur_t:.2f}s -> {full_wav}")


if __name__ == "__main__":
    asyncio.run(build_all())
