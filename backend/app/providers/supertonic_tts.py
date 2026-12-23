"""Free local narration with Supertonic 3 (OpenRAIL-M weights, via sherpa-onnx), then re-pitched with WORLD into the
channel's high-energy cartoon voice (owner pick 2026-12-22: "super high, the most cartoony ... correct pronunciations").

Every spoken beat is recorded in several takes; Whisper (base.en) transcribes each one and the take whose words match the
script best wins, so slurred names and swallowed words are thrown away automatically. Takes are cached by text."""
from __future__ import annotations

import difflib
import hashlib
import json
import re
import subprocess
import unicodedata
import urllib.request
from functools import lru_cache
from pathlib import Path

from .. import media
from ..config import env
from .kokoro_tts import _pause_for, beats

REL = "https://github.com/k2-fsa/sherpa-onnx/releases/download"
TTS = "sherpa-onnx-supertonic-3-tts-int8-2026-05-11"
ASR = "sherpa-onnx-whisper-base.en"
# name -> (Supertonic speaker, semitones up, pitch-range stretch, formant shift)
# town_kid: owner pick 2026-12-23, the style of "In this town..." storytellers: a natural, warm, young male read with lively ups and downs.
# Our own synthetic voice tuned by general pitch/warmth/pace numbers; it is not a copy of any real narrator.
VOICES = {"town_kid": (5, 3.0, 1.35, 1.03), "cartoon_hype": (7, 7.5, 1.4, 1.13), "hype_high": (7, 5.0, 1.35, 1.08), "hype_mid": (7, 3.0, 1.25, 1.04)}
CALM = 0.55     # how much of the pitch-up is kept on calm lines (tributes, deaths, illness)
FX = ("highpass=f=95,equalizer=f=280:t=q:w=1.2:g=-2,equalizer=f=3600:t=q:w=1:g=3,treble=g=2:f=8000,"
      "acompressor=threshold=-24dB:ratio=4:attack=4:release=70:makeup=3,alimiter=limit=0.92")
FX_WARM = ("highpass=f=70,equalizer=f=220:t=q:w=1:g=1.5,equalizer=f=3000:t=q:w=1.2:g=1.5,"
           "acompressor=threshold=-22dB:ratio=3:attack=6:release=90:makeup=2.5,alimiter=limit=0.92")
VER = "2"


def _dir() -> Path:
    d = env.data_dir / "models"
    d.mkdir(parents=True, exist_ok=True)
    for tag, name in (("tts-models", TTS), ("asr-models", ASR)):
        if not (d / name).exists():
            tar = d / f"{name}.tar.bz2"
            urllib.request.urlretrieve(f"{REL}/{tag}/{name}.tar.bz2", tar)
            subprocess.run(["tar", "xjf", str(tar), "-C", str(d)], check=True)
            tar.unlink(missing_ok=True)
    return d


@lru_cache(maxsize=1)
def _tts():
    import sherpa_onnx as so
    s = f"{_dir() / TTS}/"
    return so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(supertonic=so.OfflineTtsSupertonicModelConfig(
        duration_predictor=s + "duration_predictor.int8.onnx", text_encoder=s + "text_encoder.int8.onnx",
        vector_estimator=s + "vector_estimator.int8.onnx", vocoder=s + "vocoder.int8.onnx", tts_json=s + "tts.json",
        unicode_indexer=s + "unicode_indexer.bin", voice_style=s + "voice.bin"), num_threads=2)))


@lru_cache(maxsize=1)
def _asr():
    import sherpa_onnx as so
    w = f"{_dir() / ASR}/"
    return so.OfflineRecognizer.from_whisper(encoder=w + "base.en-encoder.int8.onnx", decoder=w + "base.en-decoder.int8.onnx",
                                             tokens=w + "base.en-tokens.txt", num_threads=2)


def say(text: str, sid: int, speed: float):
    import numpy as np
    import sherpa_onnx as so
    g = so.GenerationConfig()
    g.sid, g.num_steps, g.speed, g.extra = sid, 24, speed, {"lang": "en"}
    r = _tts().generate(text, g)
    x = np.array(r.samples, dtype=np.float32)
    e = np.convolve(np.abs(x), np.ones(480) / 480, "same")
    k = np.where(e > 0.012 * max(1e-3, e.max() / 0.2))[0]
    if not len(k):
        return x.astype(np.float64), r.sample_rate
    y = x[max(0, k[0] - 500):k[-1] + 5200].astype(np.float64)      # keep the natural tail: a clipped "Shay" sounds like "shape"
    n = min(len(y), 1800)
    y[-n:] *= np.linspace(1, 0, n) ** 1.5
    return y, r.sample_rate


def hear(x, sr: int) -> str:
    import numpy as np
    from scipy.signal import resample_poly
    y = resample_poly(np.concatenate([np.zeros(sr // 4), x, np.zeros(sr // 4)]), 160, 441) if sr == 44100 else x
    y = (y / (np.abs(y).max() + 1e-6) * 0.7).astype(np.float32)
    s = _asr().create_stream()
    s.accept_waveform(16000 if sr == 44100 else sr, y)
    _asr().decode_stream(s)
    return s.result.text


_O = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
_T = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()


def _num(n: int) -> str:
    if n < 20:
        return _O[n]
    if n < 100:
        return _T[n // 10] + ("" if n % 10 == 0 else " " + _O[n % 10])
    if 1100 <= n < 2000 or 2010 <= n < 2100:
        return _num(n // 100) + (" hundred" if n % 100 == 0 else " " + _num(n % 100))
    if n < 1000:
        return _O[n // 100] + " hundred" + ("" if n % 100 == 0 else " " + _num(n % 100))
    return _num(n // 1000) + " thousand" + ("" if n % 1000 == 0 else " " + _num(n % 1000)) if n < 10 ** 6 else str(n)


def norm(t: str) -> str:
    """Letters only, numbers spelled out: what the listener hears, however the transcriber writes it."""
    t = unicodedata.normalize("NFD", t.lower())
    t = "".join(c for c in t if not unicodedata.combining(c)).replace(",", "").replace("%", " percent")
    t = re.sub(r"(\d+)\.(\d+)", lambda m: _num(int(m[1])) + " point " + " ".join(_O[int(c)] for c in m[2]), t)
    t = re.sub(r"(\d+)(st|nd|rd|th)\b", r"\1", t)
    t = re.sub(r"\d+", lambda m: " " + _num(int(m[0])) + " ", t)
    return re.sub(r"[^a-z]", "", t.replace(" and ", " "))


def score(want: str, got: str) -> float:
    return difflib.SequenceMatcher(None, norm(want), norm(got), autojunk=False).ratio()


def _f0(x, sr):
    import numpy as np
    import pyworld as pw
    f, t = pw.harvest(x, sr, f0_floor=60, f0_ceil=380)
    f = pw.stonemask(x, f, t, sr)
    v = f[f > 0]
    return f, t, (float(np.std(np.log2(v)) * 12) if len(v) > 5 else 0.0)


def shift(x, f, t, sr, st, rng, fm):
    """Raise pitch by `st` semitones, widen the intonation by `rng`, shrink the vocal tract by `fm`."""
    import numpy as np
    import pyworld as pw
    if not (f > 0).any():
        return x
    sp, ap = pw.cheaptrick(x, f, t, sr), pw.d4c(x, f, t, sr)
    v, g = f > 0, f.copy()
    med = np.median(np.log2(f[v]))
    g[v] = 2 ** (med + st / 12 + np.clip((np.log2(f[v]) - med) * rng, -0.75, 0.85))
    n = sp.shape[1]
    i = np.arange(n) / fm
    sp = np.stack([np.interp(i, np.arange(n), r) for r in sp])
    ap = np.stack([np.interp(i, np.arange(n), r) for r in ap])
    return pw.synthesize(g, sp.copy(order="C"), ap.copy(order="C"), sr)


def take(text: str, want: str, voice: str, speed: float, calm: bool = False, tries: int = 6):
    """Best of several reads of one beat. text = what the voice is given (respelled names), want = what should be heard."""
    import numpy as np
    import soundfile as sf
    sid, st, rng, fm = VOICES[voice]
    if calm:
        st, rng, fm = st * CALM, 1.1, 1 + (fm - 1) * CALM
    key = hashlib.sha1(json.dumps([VER, text, want, voice, speed, calm]).encode()).hexdigest()[:20]
    cache = env.data_dir / "voice_cache"
    cache.mkdir(parents=True, exist_ok=True)
    wav, js = cache / f"{key}.wav", cache / f"{key}.json"
    if wav.exists() and js.exists():
        return sf.read(str(wav), dtype="float64")[0], json.loads(js.read_text())
    best = None
    for k in range(tries):
        x, sr = say(text, sid, speed * (1 - 0.02 * k))
        f, t, lively = _f0(x, sr)
        y = shift(x, f, t, sr, st, rng, fm)
        got = hear(y, sr)
        s = max(score(want, got), score(text, got))
        rank = s + 0.004 * min(lively, 6)
        if best is None or rank > best[0]:
            best = (rank, y, {"score": round(s, 3), "heard": got, "want": want})
        if s >= 0.97 and k >= 1:
            break
    y, info = best[1], best[2]
    y = y / (np.sqrt((y ** 2).mean()) + 1e-9) * 0.09
    sf.write(str(wav), y, 44100, subtype="FLOAT")
    js.write_text(json.dumps(info))
    return y, info


def synthesize(text: str, dest: Path, voice: str, speed: float = 1.1, plain: str | None = None, calm_beats: set | None = None) -> dict:
    """Same contract as kokoro_tts.synthesize. `plain` = the narration without respellings (what Whisper should hear)."""
    import numpy as np
    import soundfile as sf
    sr = 44100
    parts = beats(text, max_words=1)
    want = beats(plain or text, max_words=1)
    if len(want) != len(parts):
        want = parts
    chunks, spans, t, report = [], [], 0.0, []
    for k, p in enumerate(parts):
        y, info = take(p, want[k], voice, speed * (0.97 if len(p.split()) <= 3 else 1.0), calm=bool(calm_beats and k in calm_beats))
        report.append(info)
        chunks.append(y)
        spans.append((round(t, 3), round(t + len(y) / sr, 3)))
        t += len(y) / sr
        if k < len(parts) - 1:
            gap = max(0.02, _pause_for(p) * 0.72 - 0.1)      # quick storytelling pace; each read already ends in a short tail
            chunks.append(np.zeros(int(gap * sr)))
            t += gap
    wav = dest.with_suffix(".wav")
    sf.write(str(wav), np.concatenate(chunks) if chunks else np.zeros(1), sr, subtype="FLOAT")
    media.run(["-i", str(wav), "-af", FX_WARM if voice == "town_kid" else FX, "-ar", "44100", "-c:a", "libmp3lame", "-b:a", "192k", str(dest)])
    wav.unlink(missing_ok=True)
    print("VOICE CHECK (what Whisper heard; fix any name that is wrong with a respelling):", flush=True)
    for r in report:
        print(f"  {'ok ' if r['score'] >= 0.9 else 'LOW'} {r['score']:.2f} | {r['want']} | heard: {r['heard']}", flush=True)
    return {"path": str(dest), "words": [], "voice_id": f"supertonic:{voice}", "report": report,
            "phrases": [{"text": p, "start": a, "end": b} for p, (a, b) in zip(parts, spans)]}
