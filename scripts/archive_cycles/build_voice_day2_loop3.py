"""
Day 2 Loop 3 (Cycle 7) — INDIA POWER • PART 1: AMCA 5th-Gen Stealth Fighter
100% Section 9 Human-Feel Voice Engineering (~30–32s sweet spot, zero mispronunciations!)
"""
import asyncio
import json
import os
import subprocess
import edge_tts
import numpy as np
import soundfile as sf

BASE = r"C:\Users\HP\.gemini\antigravity\scratch\Project-Golden-Star"
OUT_DIR = os.path.join(BASE, "workspace", "02_hanger", "day2_loop3_voice")
os.makedirs(OUT_DIR, exist_ok=True)

VOICE = "hi-IN-SwaraNeural"
SR = 48000

COMMON_LINES = [
    {
        "scene": 1,
        "display": "सोचिए... दुश्मन के राडार पर दिखे बिना हमला करने वाला भारत का नया स्टील्थ जेट आ रहा है!",
        "spoken": "सोचिए... दुश्मन के राडार पर दिखे बिना... हमला करने वाला भारत का नया स्टील्थ जेट आ रहा है!",
        "rate": "+18%",
        "pitch": "+2Hz",
        "pre_pause": 0.0,
    },
    {
        "scene": 2,
        "display": "15,000 करोड़ के AMCA प्रोजेक्ट में ऐसी स्टील्थ कोटिंग है कि दुश्मन को सिर्फ़ एक चिड़िया दिखेगी!",
        "spoken": "पंद्रह हज़ार करोड़ के ऐमका प्रोजेक्ट में ऐसी स्टील्थ कोटिंग है, कि दुश्मन के राडार को सिर्फ़ एक छोटी चिड़िया दिखेगी!",
        "rate": "+17%",
        "pitch": "-2Hz",
        "pre_pause": 0.18,
    },
    {
        "scene": 3,
        "display": "इसकी सारी मिसाइलें पेट के अंदर छिपी रहेंगी— और AI इलेक्ट्रॉनिक पायलट खुद ख़तरा पहचान लेगा!",
        "spoken": "इसकी सारी मिसाइलें पेट के अंदर छिपी रहेंगी— और ए, आई इलेक्ट्रॉनिक पायलट खुद ख़तरा पहचान लेगा!",
        "rate": "+17%",
        "pitch": "+1Hz",
        "pre_pause": 0.14,
    },
    {
        "scene": 4,
        "display": "Mach 2.15 की स्पीड यानी 2,600 km/h पर यह बिना आफ्टरबर्नर सुपरक्रूज़ उड़ान भरेगा!",
        "spoken": "मैक दो दशमलव एक पाँच यानी दो हज़ार छह सौ की स्पीड पर... यह बिना आफ्टरबर्नर सुपरक्रूज़ उड़ान भरेगा!",
        "rate": "+17%",
        "pitch": "+0Hz",
        "pre_pause": 0.14,
    },
    {
        "scene": 5,
        "display": "USA, Russia और China के बाद, भारत 5th-Gen स्टील्थ फाइटर बनाने वाला दुनिया का चौथा देश बनेगा!",
        "spoken": "अमेरिका, रूस और चीन के बाद... भारत फिफ्थ जनरेशन स्टील्थ फाइटर बनाने वाला दुनिया का चौथा देश बनेगा!",
        "rate": "+17%",
        "pitch": "-1Hz",
        "pre_pause": 0.16,
    },
]

ENDINGS = {
    "yt": {
        "scene": 6,
        "display": "बताइए— भारत को देसी AMCA बनाना चाहिए या विदेशी F-35 खरीदना चाहिए? कमेंट करें, और एक पल...",
        "spoken": "बताइए— भारत को देसी ऐमका बनाना चाहिए, या विदेशी एफ़ पैंतीस खरीदना चाहिए? कमेंट करें, और एक पल...",
        "rate": "+17%",
        "pitch": "+2Hz",
        "pre_pause": 0.14,
    },
    "ig": {
        "scene": 6,
        "display": "बताइए— भारत को देसी AMCA बनाना चाहिए या विदेशी F-35 खरीदना चाहिए? सेव करें और कमेंट करें!",
        "spoken": "बताइए— भारत को देसी ऐमका बनाना चाहिए, या विदेशी एफ़ पैंतीस खरीदना चाहिए? सेव करें और कमेंट करें!",
        "rate": "+17%",
        "pitch": "+2Hz",
        "pre_pause": 0.14,
    },
    "fb": {
        "scene": 6,
        "display": "भारत को देसी AMCA बनाना चाहिए या विदेशी F-35 खरीदना चाहिए? कमेंट में अपनी राय लिखें!",
        "spoken": "भारत को देसी ऐमका बनाना चाहिए, या विदेशी एफ़ पैंतीस खरीदना चाहिए? कमेंट में अपनी राय लिखें!",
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
        for meta, wpath in common_wavs + [(end_item, wav)]:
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

        pieces.append(np.zeros(int(0.08 * SR), dtype=np.float32))
        cur_t += 0.08
        full_wav = os.path.join(OUT_DIR, f"voice_{plat}_raw.wav")
        sf.write(full_wav, np.clip(np.concatenate(pieces), -0.95, 0.95), SR)

        for idx in range(len(lines_meta) - 1):
            lines_meta[idx]["end"] = lines_meta[idx + 1]["start"]
        lines_meta[-1]["end"] = round(cur_t, 3)

        with open(os.path.join(OUT_DIR, f"voice_{plat}_meta.json"), "w", encoding="utf-8") as f:
            json.dump({"duration": round(cur_t, 3), "lines": lines_meta}, f, ensure_ascii=False, indent=2)

        print(f"[DAY2-L3 VOICE {plat.upper()}] {cur_t:.2f}s -> {full_wav}")


if __name__ == "__main__":
    asyncio.run(build_all())
