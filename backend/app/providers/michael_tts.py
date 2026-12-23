"""Owner pick 2026-12-23: Kokoro's "Michael", made deep-bodied AND high-energy, fast like the "In this town..." storytellers.
Deep = longer vocal tract (formants down) + chest EQ. High = melody raised with bigger ups and downs. Fast = time-stretched AFTER the read,
so no sound is swallowed. Nothing is trimmed tighter than real silence (the Dec 23 complaint was words being cut off), every sentence is
checked for a clean start and end, and Whisper must hear the right words."""
from __future__ import annotations

import hashlib
import json
import subprocess
from pathlib import Path

from .. import media
from ..config import env
from . import kokoro_tts as K
from . import supertonic_tts as S

# semitones up, melody stretch, vocal-tract scale (<1 = deeper body), tempo after the read
# "capcut": the recipe the owner found (Dec 23): a natural deep read, then the whole clip sped up 1.35x WITH its pitch (CapCut's speed + audio
# pitch), so it is deep-voiced, fast and high all at once. No other processing. TAPE = that speed-up.
TAPE = {"michael_capcut": 1.35, "michael_capcut_fast": 1.42, "michael_capcut_deep": 1.28}
STYLES = {**{k: (0, 1, 1, v) for k, v in TAPE.items()}, "michael_town": (3.5, 1.4, 0.97, 1.32), "michael_deep": (0.5, 1.4, 0.96, 1.32), "michael_high": (5.5, 1.4, 0.98, 1.32)}
FX_TAPE = "highpass=f=70,equalizer=f=170:t=q:w=1:g=2,equalizer=f=3300:t=q:w=1.2:g=2,acompressor=threshold=-21dB:ratio=3:attack=8:release=110:makeup=2.5,alimiter=limit=0.92"
FX = ("highpass=f=60,equalizer=f=140:t=q:w=1:g=1.5,equalizer=f=1700:t=q:w=1:g=2.5,equalizer=f=3400:t=q:w=1.1:g=4,"
      "acompressor=threshold=-21dB:ratio=3:attack=8:release=110:makeup=2.5,alimiter=limit=0.92")
VER = "m4"
GAP = {"?": 0.1, "!": 0.07, ".": 0.07}     # on top of the 175 ms of quiet edges each sentence already has
SR = 44100


def _edges(x, sr):
    """Remove only true silence: 45 ms kept before the first sound, 130 ms after the last one, faded at the very end."""
    import numpy as np
    w = int(0.01 * sr)
    e = np.sqrt(np.convolve(x ** 2, np.ones(w) / w, "same"))
    k = np.where(e > 0.0022 * max(1.0, np.abs(x).max() / 0.4))[0]
    if not len(k):
        return x
    a, b = k[0] - int(0.045 * sr), k[-1] + int(0.13 * sr)
    y = np.concatenate([np.zeros(max(0, -a)), x[max(0, a):min(len(x), b)], np.zeros(max(0, b - len(x)))])
    n = int(0.03 * sr)
    y[-n:] *= np.linspace(1, 0, n)
    return y


def clean(y, sr) -> bool:
    """True when the sentence starts and ends quietly, i.e. nothing is chopped."""
    import numpy as np
    r = lambda v: float(np.sqrt((v ** 2).mean()) + 1e-9)
    p = np.sort(np.abs(y))[int(len(y) * 0.98)]
    return bool(r(y[:int(0.012 * sr)]) < 0.06 * p and r(y[-int(0.02 * sr):]) < 0.06 * p)


def take(text: str, want: str, style: str, speed: float, calm: bool = False, tries: int = 5):
    import numpy as np
    import soundfile as sf
    from scipy.signal import resample_poly
    st, rng, fm, tempo = STYLES[style]
    if calm:
        st, rng, tempo = st * 0.4, 1.1, 1.18 if style in TAPE else 1.04
    cache = env.data_dir / "voice_cache"
    cache.mkdir(parents=True, exist_ok=True)
    key = hashlib.sha1(json.dumps([VER, text, want, STYLES[style], speed, calm]).encode()).hexdigest()[:20]
    wav, js = cache / f"{key}.wav", cache / f"{key}.json"
    if wav.exists() and js.exists():
        return sf.read(str(wav), dtype="float64")[0], json.loads(js.read_text())
    eng, best = K._engine(), None
    for k in range(tries):
        ipa = "⟦" in text
        x, sr = eng.create(K._with_ipa(text, "en-us") if ipa else text, voice="am_michael", speed=speed * (1 - 0.035 * k), lang="en-us", is_phonemes=ipa)
        x = np.concatenate([np.zeros(2400), np.asarray(x, dtype=np.float64), np.zeros(4800)])
        x = resample_poly(x, 147, 80)            # 24 kHz -> 44.1 kHz
        if style in TAPE:
            y = x
        else:
            f, t, _ = S._f0(x, SR)
            y = S.shift(x, f, t, SR, st, rng, fm)
        a, b = cache / f"{key}_a.wav", cache / f"{key}_b.wav"
        sf.write(str(a), y, SR, subtype="FLOAT")
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(a), "-af", f"asetrate={int(SR * tempo)},aresample={SR}" if style in TAPE else f"atempo={tempo}", "-c:a", "pcm_f32le", str(b)], check=True)
        y = _edges(sf.read(str(b), dtype="float64")[0], SR)
        a.unlink(), b.unlink()
        got = S.hear(y, SR)
        s, ok = S.score(want, got), clean(y, SR)
        rank = s + (0.2 if ok else 0) - 0.004 * k
        if best is None or rank > best[0]:
            best = (rank, y, {"score": round(float(s), 3), "clean": ok, "heard": got, "want": want})
        if s >= 0.97 and ok:
            break
    y, info = best[1], best[2]
    y = y / (np.sqrt((y ** 2).mean()) + 1e-9) * 0.09
    sf.write(str(wav), y, SR, subtype="FLOAT")
    js.write_text(json.dumps(info))
    return y, info


def synthesize(text: str, dest: Path, style: str = "michael_capcut", speed: float = 1.0, plain: str | None = None, calm_beats: set | None = None) -> dict:
    import numpy as np
    import soundfile as sf
    parts, want = K.beats(text, max_words=1), K.beats(plain or text, max_words=1)
    if len(want) != len(parts):
        want = parts
    chunks, spans, t, report = [], [], 0.0, []
    for k, p in enumerate(parts):
        y, info = take(p, want[k], style, speed, calm=bool(calm_beats and k in calm_beats))
        report.append(info)
        chunks.append(y)
        d = len(y) / SR
        spans.append((round(t + 0.04, 3), round(t + d - 0.11, 3)))     # captions follow the speech, not the silent edges
        t += d
        if k < len(parts) - 1:
            gap = GAP.get(p.rstrip()[-1:], 0.13) * (0.7 if len(want[k].split()) <= 3 else 1)
            chunks.append(np.zeros(int(gap * SR)))
            t += int(gap * SR) / SR
    wav = dest.with_suffix(".wav")
    sf.write(str(wav), np.concatenate(chunks) if chunks else np.zeros(1), SR, subtype="FLOAT")
    media.run(["-i", str(wav), "-af", FX_TAPE if style in TAPE else FX, "-ar", "44100", "-c:a", "libmp3lame", "-b:a", "192k", str(dest)])
    wav.unlink(missing_ok=True)
    print("VOICE CHECK (what Whisper heard; CUT = a start or end is clipped):", flush=True)
    for r in report:
        print(f"  {'ok ' if r['score'] >= 0.9 and r['clean'] else 'LOW' if r['clean'] else 'CUT'} {r['score']:.2f} | {r['want']} | heard: {r['heard']}", flush=True)
    cut = [r["want"] for r in report if not r["clean"]]
    if cut:
        raise RuntimeError(f"voice clipped at the start or end of: {cut}. Reword those sentences.")
    return {"path": str(dest), "words": [], "voice_id": f"kokoro:{style}", "report": report,
            "phrases": [{"text": p, "start": a, "end": b} for p, (a, b) in zip(parts, spans)]}
