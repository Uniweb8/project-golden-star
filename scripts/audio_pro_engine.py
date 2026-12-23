import json
import os
import subprocess
import numpy as np
import soundfile as sf
from pedalboard import Pedalboard, HighpassFilter, PeakFilter, Compressor, Limiter

SR = 48000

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

    # 3. Cinematic Whoosh / Whip Pan (filtered swept noise)
    n = int(0.32 * SR)
    t = np.arange(n, dtype=np.float32) / SR
    rng = np.random.default_rng(42)
    noise = rng.normal(0, 1, n).astype(np.float32)
    # Smooth envelope peaked in center
    win = np.sin(np.pi * np.arange(n) / n) ** 1.6
    # Simple Resonant sweep via AM + lowpass smoothing
    sweep = np.sin(2 * np.pi * (180 + 950 * (t / 0.32)) * t) * 0.25
    whoosh = np.convolve(noise, np.ones(18, dtype=np.float32) / 18.0, mode="same") * 0.55 + sweep
    whoosh = whoosh * win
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

    # 5. Rising Pitch Sweep / Riser (2.2s)
    n = int(2.2 * SR)
    t = np.arange(n, dtype=np.float32) / SR
    u = t / 2.2
    f_rise = 140.0 + 780.0 * (u ** 2.2)
    riser = (0.35 * np.sin(2 * np.pi * np.cumsum(f_rise) / SR) + 0.12 * rng.normal(0, 1, n)) * (u ** 1.4)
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

def build_broadcast_mix(voice_wav: str, sfx_events: list, total_dur: float, work_dir: str, out_final_wav: str) -> str:
    """Layer SFX events, duck BGM under voice with sidechaincompress, and master to -14 LUFS / -1.0 dBTP."""
    sfx_bank = generate_sfx_bank(os.path.join(work_dir, "sfx"))
    bgm_raw = os.path.join(work_dir, "bgm_raw.wav")
    generate_news_pulse_bgm(total_dur, bgm_raw)

    voice, _ = sf.read(voice_wav, dtype="float32")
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

    # Sidechain compress BGM against voice + mix everything, then 2-pass loudnorm to -14 LUFS / -1.0 dBTP
    pre_norm = os.path.join(work_dir, "pre_norm.wav")
    subprocess.run([
        "ffmpeg", "-y", "-v", "warning",
        "-i", voice_wav,
        "-i", bgm_raw,
        "-i", sfx_wav,
        "-filter_complex", (
            f"[0:a]asplit=2[v_sc][v_mix];"
            f"[1:a]atrim=0:{total_dur:.3f},volume=-21dB[bgm_lvl];"
            f"[bgm_lvl][v_sc]sidechaincompress=threshold=0.025:ratio=6:attack=15:release=260[bgm_duck];"
            f"[v_mix][bgm_duck][2:a]amix=inputs=3:duration=first:normalize=0,"
            f"loudnorm=I=-14:TP=-1.0:LRA=7"
        ),
        "-ar", str(SR), "-ac", "1", out_final_wav
    ], check=True)
    return out_final_wav
