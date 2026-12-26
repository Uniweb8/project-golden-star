import json
import os
import re
import subprocess
import numpy as np
import soundfile as sf
from pedalboard import Pedalboard, HighpassFilter, PeakFilter, Compressor, Limiter

SR = 48000

# P0 Audit Directive #01 (26 Dec 2026) — Official Brand Voice & Documentary Prosody Standard
DEFAULT_VOICE = "hi-IN-MadhurNeural"
SCENE_PROSODY = {
    1: {"rate": "+14%", "pitch": "+2Hz"},   # Curiosity / Visual-Marvel Hook
    2: {"rate": "+10%", "pitch": "+0Hz"},   # Core Fact / Contrast
    3: {"rate": "+10%", "pitch": "-1Hz"},   # Deep Data
    4: {"rate": "+10%", "pitch": "+1Hz"},   # Scale / Impact
    5: {"rate": "+10%", "pitch": "-2Hz"},   # Strategic Takeaway
    6: {"rate": "+12%", "pitch": "+1Hz"},   # CTA / Seamless Loop
}


def phonetic_hinglish(text: str) -> str:
    """Enforce natural spoken Hindi/Hinglish (ZERO bookish 'दशमलव/प्रतिशत', ZERO banned 'रुकिए!' hook)."""
    s = (text or "").strip()
    s = re.sub(r"^\s*रुकिए[!।\s]*", "", s)
    s = s.replace("दशमलव", "पॉइंट").replace("प्रतिशत", "परसेंट")
    s = s.replace("पी-एम", "पीएम").replace("डी-आर-डी-ओ", "डीआरडीओ")
    # Convert decimal percentages like 55.9% -> 55 पॉइंट 9 परसेंट
    s = re.sub(r"(\d+)\.(\d+)\s*%", r"\1 पॉइंट \2 परसेंट", s)
    s = re.sub(r"(\d+)\s*%", r"\1 परसेंट", s)
    return s.strip()

def _env_ad(n: int, attack_s: float = 0.005, release_exp: float = 8.0) -> np.ndarray:
    t = np.arange(n, dtype=np.float32) / SR
    att = np.minimum(1.0, t / max(1e-4, attack_s))
    dec = np.exp(-t * release_exp)
    return (att * dec).astype(np.float32)

def generate_sfx_bank(sfx_dir: str) -> dict:
    """Create crisp studio micro-SFX WAVs at 48kHz."""
    os.makedirs(sfx_dir, exist_ok=True)
    paths = {}

    # 1. Counter tick (short crisp digital click)
    n = int(0.055 * SR)
    t = np.arange(n, dtype=np.float32) / SR
    tick = 0.45 * np.sin(2 * np.pi * 1750 * t) * np.exp(-t * 90.0) + 0.25 * np.sin(2 * np.pi * 3200 * t) * np.exp(-t * 140.0)
    p_tick = os.path.join(sfx_dir, "tick.wav")
    sf.write(p_tick, np.clip(tick, -0.95, 0.95), SR)
    paths["tick"] = p_tick

    # 2. Deep Bass Hit / Boom
    n = int(0.65 * SR)
    t = np.arange(n, dtype=np.float32) / SR
    freq = 115.0 * np.exp(-t * 6.5) + 42.0
    phase = 2 * np.pi * np.cumsum(freq) / SR
    boom = (0.75 * np.sin(phase) + 0.20 * np.sin(2 * phase) * np.exp(-t * 14.0)) * _env_ad(n, 0.004, 5.2)
    p_boom = os.path.join(sfx_dir, "boom.wav")
    sf.write(p_boom, np.clip(boom, -0.95, 0.95), SR)
    paths["boom"] = p_boom

    # 3. Silky Soft Cinematic Air-Sweep (ZERO harsh white-noise friction!)
    n = int(0.24 * SR)
    t = np.arange(n, dtype=np.float32) / SR
    win = np.sin(np.pi * np.arange(n) / n) ** 2.2
    # Warm low-frequency sine sweep (120Hz -> 340Hz) — buttery smooth, never grating
    f_sw = 120.0 + 220.0 * (t / 0.24)
    whoosh = 0.22 * np.sin(2 * np.pi * np.cumsum(f_sw) / SR) * win
    p_whoosh = os.path.join(sfx_dir, "whoosh.wav")
    sf.write(p_whoosh, np.clip(whoosh, -0.95, 0.95), SR)
    paths["whoosh"] = p_whoosh

    # 4. Subtle Pop / Mechanical Click for card highlights
    n = int(0.09 * SR)
    t = np.arange(n, dtype=np.float32) / SR
    f = 420.0 + 900.0 * np.exp(-t * 60.0)
    pop = 0.50 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 48.0)
    p_pop = os.path.join(sfx_dir, "pop.wav")
    sf.write(p_pop, np.clip(pop, -0.95, 0.95), SR)
    paths["pop"] = p_pop

    # 5. Robotic Servo / Mechanical Click (Section 9 Audit SFX)
    n = int(0.14 * SR)
    t = np.arange(n, dtype=np.float32) / SR
    f_sv = 280.0 + 620.0 * (t / 0.14)
    servo = (0.38 * np.sin(2 * np.pi * np.cumsum(f_sv) / SR) + 0.18 * np.sin(2 * np.pi * 1950 * t) * np.exp(-t * 55.0)) * _env_ad(n, 0.004, 18.0)
    p_servo = os.path.join(sfx_dir, "servo.wav")
    sf.write(p_servo, np.clip(servo, -0.95, 0.95), SR)
    paths["servo"] = p_servo

    # 6. Subtle Warm Riser (1.8s, smooth low harmonic swell — zero harsh noise)
    n = int(1.8 * SR)
    t = np.arange(n, dtype=np.float32) / SR
    u = t / 1.8
    f_rise = 110.0 + 310.0 * (u ** 2.0)
    riser = 0.16 * np.sin(2 * np.pi * np.cumsum(f_rise) / SR) * (u ** 1.8) * np.exp(-np.maximum(0, u - 0.85) * 14.0)
    p_riser = os.path.join(sfx_dir, "riser.wav")
    sf.write(p_riser, np.clip(riser, -0.95, 0.95), SR)
    paths["riser"] = p_riser

    return paths

def generate_news_pulse_bgm(duration_s: float, out_wav: str, bpm: float = 114.0) -> str:
    """Create a dark documentary news-pulse / ticking clock BGM track."""
    n = int((duration_s + 0.5) * SR)
    t = np.arange(n, dtype=np.float32) / SR
    beat_period = 60.0 / bpm
    eighth = beat_period / 2.0

    # Deep minor sub-bass pulse (D2 = 73.42 Hz, A1 = 55 Hz progression every 4 beats)
    bar_idx = np.floor(t / (beat_period * 4)).astype(int) % 4
    root_freqs = np.where(bar_idx == 0, 73.42, np.where(bar_idx == 1, 65.41, np.where(bar_idx == 2, 58.27, 55.0)))
    pulse_phase = (t % eighth) / eighth
    pulse_env = np.exp(-pulse_phase * 5.2)
    sub = 0.24 * np.sin(2 * np.pi * np.cumsum(root_freqs) / SR) * (0.45 + 0.55 * pulse_env)

    # Atmospheric dark pad (D3 + F3 + A3 + C4 muted)
    pad = (
        0.055 * np.sin(2 * np.pi * 146.83 * t) +
        0.042 * np.sin(2 * np.pi * 174.61 * t) +
        0.038 * np.sin(2 * np.pi * 220.00 * t) +
        0.024 * np.sin(2 * np.pi * 261.63 * t)
    ) * (0.8 + 0.2 * np.sin(2 * np.pi * 0.35 * t))

    # News-room ticking clock every half-beat
    tick_phase = (t % eighth)
    clock_env = np.exp(-tick_phase * 85.0)
    is_accent = ((np.floor(t / eighth).astype(int) % 2) == 0).astype(np.float32)
    clock = (0.065 * is_accent + 0.035) * np.sin(2 * np.pi * 2400.0 * t) * clock_env

    # Subtle low kick on beats 1 and 3
    kick_phase = t % (beat_period * 2)
    k_freq = 95.0 * np.exp(-kick_phase * 18.0) + 42.0
    kick = 0.16 * np.sin(2 * np.pi * np.cumsum(k_freq) / SR) * np.exp(-kick_phase * 10.0)

    bgm = sub + pad + clock + kick
    fade = int(0.4 * SR)
    if n > 2 * fade:
        bgm[:fade] *= np.linspace(0, 1, fade, dtype=np.float32)
        bgm[-fade:] *= np.linspace(1, 0, fade, dtype=np.float32)

    sf.write(out_wav, np.clip(bgm, -0.95, 0.95).astype(np.float32), SR)
    return out_wav

def trim_silence_and_speed(raw_wav: str, line_meta_json: str, out_voice_wav: str, speed: float = 1.13) -> tuple[float, list]:
    """Process each line independently: trim dead silences > 0.12s, apply studio EQ/comp, speed up crisply, and return exact timestamps."""
    with open(line_meta_json, "r", encoding="utf-8") as f:
        meta = json.load(f)

    # Read raw full wav or use timings to slice cleanly per line, trim silences inside each line, and reassemble with razor-tight 0.08s micro-gaps
    full_audio, sr = sf.read(raw_wav, dtype="float32")
    if full_audio.ndim > 1:
        full_audio = np.mean(full_audio, axis=1)

    tmp_dir = os.path.dirname(out_voice_wav)
    pieces = []
    new_lines = []
    cur_t = 0.0

    board = Pedalboard([
        HighpassFilter(cutoff_frequency_hz=90.0),
        PeakFilter(cutoff_frequency_hz=200.0, gain_db=2.0, q=0.9),
        PeakFilter(cutoff_frequency_hz=4000.0, gain_db=3.0, q=1.0),
        Compressor(threshold_db=-18.0, ratio=3.5, attack_ms=6.0, release_ms=75.0),
    ])

    for i, ln in enumerate(meta["lines"]):
        s_idx = max(0, int(ln["start"] * sr))
        e_idx = min(len(full_audio), int(ln["end"] * sr))
        seg = full_audio[s_idx:e_idx]
        seg_raw = os.path.join(tmp_dir, f"_seg_{i}.wav")
        seg_clean = os.path.join(tmp_dir, f"_seg_clean_{i}.wav")
        sf.write(seg_raw, seg, sr)

        # Remove internal dead silences > 0.12s & speed up at `speed`
        subprocess.run([
            "ffmpeg", "-y", "-v", "warning", "-i", seg_raw,
            "-af", (
                f"silenceremove=start_periods=1:start_duration=0.02:start_threshold=-42dB:"
                f"stop_periods=-1:stop_duration=0.12:stop_threshold=-40dB,"
                f"atempo={speed},aresample={SR}"
            ),
            "-ac", "1", seg_clean
        ], check=True)

        y, _ = sf.read(seg_clean, dtype="float32")
        if len(y) > 0:
            y = board(y[np.newaxis, :], SR)[0]
            # Per-line peak balance
            p = np.max(np.abs(y)) + 1e-9
            y = y * (0.72 / p)

        dur = len(y) / SR
        gap_s = 0.08 if i < len(meta["lines"]) - 1 else 0.03
        gap = np.zeros(int(gap_s * SR), dtype=np.float32)

        new_lines.append({
            "scene": ln["scene"],
            "start": round(cur_t, 3),
            "end": round(cur_t + dur, 3),
            "text": ln["text"]
        })
        pieces.append(y)
        pieces.append(gap)
        cur_t += dur + gap_s

    voice = np.concatenate(pieces)
    sf.write(out_voice_wav, np.clip(voice, -0.95, 0.95).astype(np.float32), SR)
    return cur_t, new_lines

def build_broadcast_mix(voice_wav: str, sfx_events: list, total_dur: float, work_dir: str, out_final_wav: str, pad_tail_sec: float = 0.0) -> str:
    """Layer SFX events, duck BGM under voice with sidechaincompress, and master to -14 LUFS / -1.0 dBTP.
    Pass pad_tail_sec=0.30 for IG/FB Reels so final spoken words never clip under FFmpeg -shortest!"""
    eff_dur = total_dur + max(0.0, float(pad_tail_sec))
    sfx_bank = generate_sfx_bank(os.path.join(work_dir, "sfx"))
    bgm_raw = os.path.join(work_dir, "bgm_raw.wav")
    generate_news_pulse_bgm(eff_dur, bgm_raw)

    voice, _ = sf.read(voice_wav, dtype="float32")
    if pad_tail_sec > 0:
        voice = np.concatenate([voice, np.zeros(int(pad_tail_sec * SR), dtype=np.float32)])
        padded_wav = os.path.join(work_dir, "voice_padded.wav")
        sf.write(padded_wav, np.clip(voice, -0.95, 0.95), SR)
        voice_wav = padded_wav
    n = len(voice)

    # Render SFX track by sample placement
    sfx_track = np.zeros(n, dtype=np.float32)
    for ev in sfx_events:
        kind = ev["type"]
        t_s = ev["time"]
        gain = ev.get("gain", 0.35)
        if kind not in sfx_bank:
            continue
        clip, _ = sf.read(sfx_bank[kind], dtype="float32")
        idx = int(t_s * SR)
        if 0 <= idx < n:
            take = min(len(clip), n - idx)
            sfx_track[idx:idx + take] += clip[:take] * gain

    sfx_wav = os.path.join(work_dir, "sfx_track.wav")
    sf.write(sfx_wav, np.clip(sfx_track, -0.95, 0.95).astype(np.float32), SR)

    # Section 9 Studio Voice EQ + Compressor + Sidechain Auto-Ducking (-21dB rhythmic BGM) + -14 LUFS
    subprocess.run([
        "ffmpeg", "-y", "-v", "warning",
        "-i", voice_wav,
        "-i", bgm_raw,
        "-i", sfx_wav,
        "-filter_complex", (
            f"[0:a]highpass=f=85,"
            f"equalizer=f=180:t=q:w=1.2:g=2.5,"
            f"equalizer=f=350:t=q:w=1.5:g=-2.5,"
            f"equalizer=f=3800:t=q:w=1.2:g=3.0,"
            f"acompressor=threshold=-18dB:ratio=3:attack=10:release=80:makeup=3dB,"
            f"asplit=2[v_sc][v_mix];"
            f"[1:a]atrim=0:{eff_dur:.3f},volume=-21dB[bgm_lvl];"
            f"[bgm_lvl][v_sc]sidechaincompress=threshold=0.02:ratio=4:attack=20:release=250[bgm_duck];"
            f"[2:a]volume=-10dB[sfx_soft];"
            f"[v_mix][bgm_duck][sfx_soft]amix=inputs=3:duration=first:dropout_transition=2:normalize=0,"
            f"loudnorm=I=-14:TP=-1.0:LRA=7"
        ),
        "-ar", str(SR), "-ac", "1", out_final_wav
    ], check=True)
    return out_final_wav
