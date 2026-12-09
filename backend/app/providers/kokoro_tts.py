"""Free local narration with Kokoro (Apache-2.0 open-weight TTS), via kokoro-onnx on CPU.
Model files (~350 MB) download once from GitHub into data/models.

Kokoro doesn't return word timestamps, so caption timing is estimated from word length and
punctuation pauses within each scene (scenes are 1–2 sentences, so drift stays small)."""
from __future__ import annotations

import re
from functools import lru_cache
from pathlib import Path

import httpx

from .. import media
from ..config import env

BASE = "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0"
FILES = ["kokoro-v1.0.onnx", "voices-v1.0.bin"]
SENTENCE_PAUSE, CLAUSE_PAUSE = 0.18, 0.06     # short, human-like breaths (Kokoro defaults feel robotic)


def _model_dir() -> Path:
    d = env.data_dir / "models" / "kokoro"
    d.mkdir(parents=True, exist_ok=True)
    for f in FILES:
        p = d / f
        if not p.exists() or p.stat().st_size < 1_000_000:
            tmp = p.with_suffix(".part")
            with httpx.stream("GET", f"{BASE}/{f}", follow_redirects=True, timeout=600) as r:
                r.raise_for_status()
                with open(tmp, "wb") as fh:
                    for chunk in r.iter_bytes():
                        fh.write(chunk)
            tmp.rename(p)
    return d


@lru_cache(maxsize=1)
def _engine():
    from kokoro_onnx import Kokoro
    d = _model_dir()
    return Kokoro(str(d / FILES[0]), str(d / FILES[1]))


def estimate_words(text: str, duration: float, lead: float = 0.05) -> list[dict]:
    words = text.split()
    if not words:
        return []
    pauses = sum(SENTENCE_PAUSE if re.search(r"[.!?]$", w) else CLAUSE_PAUSE if re.search(r"[,;:—]$", w) else 0
                 for w in words[:-1])
    weights = [len(re.sub(r"[^\w]", "", w)) + 1.5 for w in words]
    speak = max(0.1, duration - lead - pauses - 0.05)
    t, out = lead, []
    for w, wt in zip(words, weights):
        d = speak * wt / sum(weights)
        out.append({"word": w, "start": round(t, 3), "end": round(t + d, 3)})
        t += d + (SENTENCE_PAUSE if re.search(r"[.!?]$", w) else CLAUSE_PAUSE if re.search(r"[,;:—]$", w) else 0)
    return out


def _with_ipa(text: str, lang: str) -> str:
    """Phonemize text, splicing in exact IPA for ⟦…⟧ segments (see tts.apply_pronunciations)."""
    from kokoro_onnx.tokenizer import Tokenizer
    tok = Tokenizer()
    out = []
    for i, part in enumerate(re.split(r"⟦(.*?)⟧", text)):
        if i % 2:
            out.append(part)
        elif part.strip():
            ph = tok.phonemize(part, lang)
            out.append((" " if part[:1].isspace() else "") + ph.strip() + (" " if part[-1:].isspace() else ""))
        else:
            out.append(part)
    return "".join(out).strip()


def _voice(eng, voice: str):
    """'am_fenrir' or a blend like 'am_fenrir*0.65+am_onyx*0.35' (weighted mix of Kokoro voice styles)."""
    if "+" not in voice and "*" not in voice:
        return voice
    mix = None
    for part in voice.split("+"):
        name, _, w = part.strip().partition("*")
        v = eng.get_voice_style(name.strip()) * float(w or 1)
        mix = v if mix is None else mix + v
    return mix


# broadcast "debate show" chain: tighter dynamics, chest + presence lift, a little room
FX = {"broadcast": "acompressor=threshold=-20dB:ratio=3.5:attack=5:release=80:makeup=3,"
                   "equalizer=f=140:t=q:w=1:g=2.5,equalizer=f=3200:t=q:w=1.2:g=3,aecho=0.8:0.5:18:0.08,"
                   "alimiter=limit=0.95"}


# Human pacing (owner request 2026-12-08: "pauses and coherence, flow like a human").
# NB: kokoro-onnx's sentence_pause/clause_pause do nothing with the v1.0 model (no duration output), so the old
# single-call read had no real pauses at all. Real pauses add ~15-20% to a video's length: write ~10% fewer words.
# Each sentence/phrase is voiced on its own, then joined with a pause chosen by how it ends, the way a host
# breathes: a beat after a question, a dramatic hold on "...", a short setup beat on ":" before a payoff.
PAUSE_AFTER = {"...": 0.4, "…": 0.4, "?": 0.34, "!": 0.26, ".": 0.22}   # tightened 2026-12-08 (owner: less pause)
CLAUSE_BEAT = 0.14   # ":" / "—" / "," inside a sentence: Kokoro's own clause pause (short phrases voiced alone drag)
PHRASE_RE = re.compile(r"(.+?(?:\.\.\.|…|[.!?]|$))(?:\s+|$)", re.S)


def phrases(text: str) -> list[str]:
    """Split narration into spoken sentences (ending . ! ? or a dramatic "..."). IPA segments stay whole."""
    out, buf = [], ""
    for chunk in re.split(r"(⟦.*?⟧)", text):
        if chunk.startswith("⟦"):
            buf += chunk
            continue
        for m in PHRASE_RE.finditer(chunk):
            piece = m.group(1)
            if not piece.strip():
                continue
            buf += piece if not buf or buf.endswith(("⟧", " ")) else " " + piece
            if re.search(r"(\.\.\.|…|[.!?])$", piece.strip()):
                # don't break on decimals/abbreviations like "16.7" (no space after the dot, so never matched) or "vs."
                if not re.search(r"\b(vs|Jr|Sr|St|Mr|No)\.$", piece.strip()):
                    out.append(re.sub(r" {2,}", " ", buf).strip())
                    buf = ""
            else:
                buf += " "
    if buf.strip():
        out.append(re.sub(r" {2,}", " ", buf).strip())
    return [p for p in out if p.strip()]


def beats(text: str, max_words: int = 1) -> list[str]:
    """Group sentences into spoken beats: a beat ends after a question, an exclamation or a dramatic "...", or
    once it is long enough. Inside a beat Kokoro reads fluently (one breath); between beats we hold a real pause."""
    out, cur = [], []
    for sen in phrases(text):
        cur.append(sen)
        end = sen.rstrip()
        if end.endswith(("?", "!", "...", "…")) or sum(len(x.split()) for x in cur) >= max_words:
            out.append(" ".join(cur))
            cur = []
    if cur:
        out.append(" ".join(cur))
    return out


def _phrase_speed(p: str, base: float) -> float:
    """Numbers a touch slower (clarity), short punchy lines a touch quicker, like a real read."""
    words = len(p.split())
    if re.search(r"\d", p) and len(p.split()) <= 10:
        return base * 0.97
    if words <= 4 and p.rstrip().endswith("!"):
        return base * 1.04
    return base


def _pause_for(p: str) -> float:
    t = p.rstrip()
    for k in ("...", "…"):
        if t.endswith(k):
            return PAUSE_AFTER[k]
    return PAUSE_AFTER.get(t[-1:], 0.18)


def synthesize(text: str, dest: Path, voice: str, speed: float = 1.0, fx: str = "", phrased: bool = True) -> dict:
    import numpy as np
    import soundfile as sf
    lang = "en-gb" if voice.startswith("b") else "en-us"
    eng = _engine()
    vstyle = _voice(eng, voice)
    parts = beats(text, max_words=1) if phrased else [text]   # one sentence per call: real pauses between them
    chunks, spans, t, sr = [], [], 0.0, 24000
    for k, p in enumerate(parts):
        ipa = "⟦" in p
        samples, sr = eng.create(_with_ipa(p, lang) if ipa else p, voice=vstyle, speed=_phrase_speed(p, speed) if phrased else speed,
                                 lang=lang, is_phonemes=ipa, sentence_pause=0.26 if phrased else SENTENCE_PAUSE, clause_pause=CLAUSE_BEAT if phrased else CLAUSE_PAUSE)
        samples = _trim_edges(np.asarray(samples, dtype=np.float32), sr)
        chunks.append(samples)
        d = len(samples) / sr
        spans.append((round(t, 3), round(t + d, 3)))
        t += d
        if k < len(parts) - 1:
            gap = _pause_for(p)
            chunks.append(np.zeros(int(gap * sr), dtype=np.float32))
            t += gap
    wav = dest.with_suffix(".wav")
    sf.write(str(wav), np.concatenate(chunks) if chunks else np.zeros(1, dtype=np.float32), sr)
    af = "aresample=44100"
    if not phrased:      # legacy single-call read: shorten Kokoro's internal pauses
        af = ("silenceremove=stop_periods=-1:stop_duration=0.55:stop_threshold=-42dB:stop_silence=0.38")
    if FX.get(fx):
        af += "," + FX[fx]
    media.run(["-i", str(wav), "-af", af, "-c:a", "libmp3lame", "-b:a", "192k", str(dest)])
    wav.unlink(missing_ok=True)
    plain = re.sub(r"⟦.*?⟧", "name", text)   # timing estimate only
    return {"path": str(dest), "words": estimate_words(plain, media.duration(dest), lead=0.0), "voice_id": f"kokoro:{voice}",
            "phrases": [{"text": p, "start": a, "end": b} for p, (a, b) in zip(parts, spans)]}


def _trim_edges(x, sr: int, thr: float = 0.006):
    """Cut leading/trailing near-silence of one phrase, keeping a natural 40 ms tail."""
    import numpy as np
    idx = np.where(np.abs(x) > thr)[0]
    if not len(idx):
        return x[:int(0.05 * sr)]
    a = max(0, idx[0] - int(0.02 * sr))
    b = min(len(x), idx[-1] + int(0.04 * sr))
    return x[a:b]
