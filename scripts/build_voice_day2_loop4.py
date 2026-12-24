"""
Day 2 Loop 4 (Cycle 8 — 4/4 Daily Cycles) — INDIA POWER • PART 2: BrahMos-2 Mach 8 Hypersonic Missile
100% Section 9 Human-Feel Voice Engineering (~33–35s sweet spot, zero mispronunciations!)
"""
import asyncio, json, os, subprocess, edge_tts
import numpy as np
import soundfile as sf

BASE = r"C:\Users\HP\.gemini\antigravity\scratch\Project-Golden-Star"
OUT_DIR = os.path.join(BASE, "workspace", "02_hanger", "day2_loop4_voice")
os.makedirs(OUT_DIR, exist_ok=True)
VOICE = "hi-IN-SwaraNeural"
SR = 48000

COMMON_LINES = [
    {
        "scene": 1,
        "display": "सोचिए... 9,800 km/h की स्पीड से आने वाली भारत की इस मिसाइल को दुनिया का कोई सिस्टम नहीं रोक सकता!",
        "spoken": "सोचिए... नौ हज़ार आठ सौ की स्पीड से आने वाली... भारत की इस मिसाइल को दुनिया का कोई डिफ़ेंस सिस्टम नहीं रोक सकता!",
        "rate": "+18%",
        "pitch": "+2Hz",
        "pre_pause": 0.0,
    },
    {
        "scene": 2,
        "display": "ब्रह्मोस-2 हाइपरसोनिक की रफ़्तार Mach 8 होगी— यानी एक सेकंड में लगभग तीन किलोमीटर!",
        "spoken": "ब्रह्मोस टू हाइपरसोनिक की रफ़्तार मैक आठ होगी— यानी एक सेकंड में... लगभग तीन किलोमीटर!",
        "rate": "+17%",
        "pitch": "-2Hz",
        "pre_pause": 0.18,
    },
    {
        "scene": 3,
        "display": "1,500 km रेंज वाली यह मिसाइल ज़मीन, युद्धपोत, पनडुब्बी और फाइटर जेट— चारों से दागी जा सकेगी!",
        "spoken": "पंद्रह सौ किलोमीटर रेंज वाली यह मिसाइल, ज़मीन, युद्धपोत, पनडुब्बी और फाइटर जेट— चारों से दागी जा सकेगी!",
        "rate": "+17%",
        "pitch": "+1Hz",
        "pre_pause": 0.14,
    },
    {
        "scene": 4,
        "display": "स्क्रैमजेट इंजन के साथ यह हवा में अचानक रास्ता बदलती है— दुश्मन के राडार को संभलने का मौका नहीं मिलता!",
        "spoken": "स्क्रैमजेट इंजन के साथ यह हवा में अचानक रास्ता बदलती है— दुश्मन के राडार को संभलने का मौका तक नहीं मिलता!",
        "rate": "+17%",
        "pitch": "+0Hz",
        "pre_pause": 0.14,
    },
    {
        "scene": 5,
        "display": "DRDO के स्वदेशी HSTDV टेस्ट के बाद, भारत दुनिया के टॉप हाइपरसोनिक देशों के क्लब में शामिल हो रहा है!",
        "spoken": "डी आर डी ओ के स्वदेशी स्क्रैमजेट टेस्ट के बाद... भारत दुनिया के टॉप हाइपरसोनिक देशों के क्लब में शामिल हो रहा है!",
        "rate": "+17%",
        "pitch": "-1Hz",
        "pre_pause": 0.16,
    },
]

ENDINGS = {
    "yt": {
        "scene": 6,
        "display": "बताइए— भविष्य के युद्ध में हाइपरसोनिक मिसाइल ज़्यादा ख़तरनाक होगी या स्टील्थ फाइटर जेट? कमेंट करें, और एक पल...",
        "spoken": "बताइए— भविष्य के युद्ध में हाइपरसोनिक मिसाइल ज़्यादा ख़तरनाक होगी, या स्टील्थ फाइटर जेट? कमेंट करें, और एक पल...",
        "rate": "+17%",
        "pitch": "+2Hz",
        "pre_pause": 0.14,
    },
    "ig": {
        "scene": 6,
        "display": "बताइए— भविष्य के युद्ध में हाइपरसोनिक मिसाइल ज़्यादा ख़तरनाक होगी या स्टील्थ फाइटर जेट? सेव करें और कमेंट करें!",
        "spoken": "बताइए— भविष्य के युद्ध में हाइपरसोनिक मिसाइल ज़्यादा ख़तरनाक होगी, या स्टील्थ फाइटर जेट? सेव करें और कमेंट करें!",
        "rate": "+17%",
        "pitch": "+2Hz",
        "pre_pause": 0.14,
    },
    "fb": {
        "scene": 6,
        "display": "भविष्य के युद्ध में हाइपरसोनिक मिसाइल ज़्यादा ख़तरनाक होगी या स्टील्थ फाइटर जेट? कमेंट में लिखें!",
        "spoken": "भविष्य के युद्ध में हाइपरसोनिक मिसाइल ज़्यादा ख़तरनाक होगी, या स्टील्थ फाइटर जेट? कमेंट में लिखें!",
        "rate": "+16%",
        "pitch": "+2Hz",
        "pre_pause": 0.14,
    },
}

async def synth_one(spoken_text: str, rate: str, pitch: str, out_mp3: str, out_wav: str):
    comm = edge_tts.Communicate(spoken_text, VOICE, rate=rate, pitch=pitch)
    await comm.save(out_mp3)
    subprocess.run([
        "ffmpeg", "-y", "-v", "warning", "-i", out_mp3,
        "-af", "silenceremove=start_periods=1:start_duration=0.015:start_threshold=-42dB:stop_periods=-1:stop_duration=0.14:stop_threshold=-42dB,aresample=48000",
        "-ac", "1", out_wav,
    ], check=True)

async def build_all():
    common_wavs = []
    for i, item in enumerate(COMMON_LINES, start=1):
        mp3, wav = os.path.join(OUT_DIR, f"c{i}.mp3"), os.path.join(OUT_DIR, f"c{i}.wav")
        await synth_one(item["spoken"], item["rate"], item["pitch"], mp3, wav)
        common_wavs.append((item, wav))
    for plat, end_item in ENDINGS.items():
        mp3, wav = os.path.join(OUT_DIR, f"end_{plat}.mp3"), os.path.join(OUT_DIR, f"end_{plat}.wav")
        await synth_one(end_item["spoken"], end_item["rate"], end_item["pitch"], mp3, wav)
        pieces, lines_meta, cur_t = [], [], 0.0
        for meta, wpath in common_wavs + [(end_item, wav)]:
            pre_s = meta.get("pre_pause", 0.0)
            if pre_s > 0:
                pieces.append(np.zeros(int(pre_s * SR), dtype=np.float32))
                cur_t += pre_s
            y, _ = sf.read(wpath, dtype="float32")
            if y.ndim > 1: y = np.mean(y, axis=1)
            dur = len(y) / SR
            lines_meta.append({"scene": meta["scene"], "start": round(cur_t, 3), "end": round(cur_t + dur, 3), "text": meta["display"]})
            pieces.append(y)
            cur_t += dur
        pieces.append(np.zeros(int(0.08 * SR), dtype=np.float32))
        cur_t += 0.08
        full_wav = os.path.join(OUT_DIR, f"voice_{plat}_raw.wav")
        sf.write(full_wav, np.clip(np.concatenate(pieces), -0.95, 0.95), SR)
        for idx in range(len(lines_meta) - 1): lines_meta[idx]["end"] = lines_meta[idx + 1]["start"]
        lines_meta[-1]["end"] = round(cur_t, 3)
        with open(os.path.join(OUT_DIR, f"voice_{plat}_meta.json"), "w", encoding="utf-8") as f:
            json.dump({"duration": round(cur_t, 3), "lines": lines_meta}, f, ensure_ascii=False, indent=2)
        print(f"[DAY2-L4 VOICE {plat.upper()}] {cur_t:.2f}s -> {full_wav}")

if __name__ == "__main__":
    asyncio.run(build_all())
