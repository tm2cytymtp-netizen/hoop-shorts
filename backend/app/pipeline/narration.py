"""Narration: one TTS file per scene (request-stitched for continuous prosody) with word timings."""
from __future__ import annotations

from pathlib import Path

from sqlalchemy.orm import Session

from .. import media
from ..events import emit, video_dir
from ..models import Asset, Video
from ..providers import tts


def _display_words(text: str, duration: float) -> list[dict]:
    """Caption words as WRITTEN ("2015-16"), timed by how long each takes to SAY ("twenty-fifteen sixteen")."""
    import re
    words = text.split()
    if not words:
        return []
    weights = [len(re.sub(r"[^A-Za-z0-9]", "", tts.speakable(w))) + 1.5 for w in words]
    pauses = [0.22 if re.search(r"[.!?]$", w) else 0.09 if re.search(r"[,;:—]$", w) else 0 for w in words[:-1]] + [0]
    speak = max(0.1, duration - sum(pauses) - 0.03)
    t, out = 0.0, []
    for w, wt, p in zip(words, weights, pauses):
        dd = speak * wt / sum(weights)
        out.append({"word": w, "start": round(t, 3), "end": round(t + dd, 3)})
        t += dd + p
    return out


def _phrase_words(text: str, phrases: list | None, duration: float) -> list[dict] | None:
    """Caption timing from the real audio: each spoken phrase's start/end (kokoro phrased mode), words spread
    inside it by how long they take to say. Returns None if the phrase split doesn't line up with the text."""
    if not phrases:
        return None
    from ..providers.kokoro_tts import beats as split
    disp = split(text)
    if len(disp) != len(phrases):
        return None
    out = []
    for ptxt, ph in zip(disp, phrases):
        for w in _display_words(ptxt, max(0.1, ph["end"] - ph["start"])):
            out.append({**w, "start": round(w["start"] + ph["start"], 3), "end": round(min(duration, w["end"] + ph["start"]), 3)})
    return out if len(out) == len(text.split()) else None


def _groups(scenes) -> list[list]:
    """All consecutive narrated scenes are recorded as ONE take, so the voice flows like a single read instead of
    restarting every sentence. Silent scenes break the take."""
    groups, cur = [], []
    for sc in scenes:
        if not sc.narration.strip():
            if cur:
                groups.append(cur)
                cur = []
            groups.append([sc])
            continue
        cur.append(sc)
    if cur:
        groups.append(cur)
    return groups


def _pauses(path) -> list[tuple[float, float]]:
    """Silences in a take (start, end), for cutting between scenes exactly at a breath."""
    import re
    import subprocess
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(path), "-af", "silencedetect=n=-36dB:d=0.09", "-f", "null",
                        "-"], capture_output=True, text=True)
    st = [float(x) for x in re.findall(r"silence_start: ([0-9.]+)", r.stderr)]
    en = [float(x) for x in re.findall(r"silence_end: ([0-9.]+)", r.stderr)]
    return list(zip(st, en))


def _snap(t: float, pauses, lo: float, hi: float) -> float:
    """Move an estimated scene boundary to the middle of the nearest real pause (within +-0.9 s)."""
    best = None
    for a, b in pauses:
        m = (a + b) / 2
        if lo < m < hi and abs(m - t) < 0.9 and (best is None or abs(m - t) < abs(best - t)):
            best = m
    return round(best if best is not None else t, 3)


def run(db: Session, video: Video) -> None:
    from .. import settings_store
    d = video_dir(video.id) / "audio"
    scenes = video.scenes
    vs = settings_store.get(db, "voice")
    # global fixes first, then per-script ones override
    pron = {**vs.get("pronunciations", {}), **(video.script.get("pronunciations") or {})}
    toon = vs.get("provider") in ("supertonic", "michael")      # voices that check themselves with Whisper
    if vs.get("provider") == "supertonic":            # this voice has its own respellings (it can't read Kokoro IPA)
        pron = {**vs.get("supertonic_pronunciations", {}), **(video.script.get("pronunciations") or {})}
    preset = vs.get("format_voice", {}).get(video.script.get("format", ""), vs["preset"])
    for g in _groups(scenes):
        if all(sc.audio_path and Path(sc.audio_path).exists() and sc.alignment for sc in g):
            continue  # resume: never pay twice for the same audio
        sc0 = g[0]
        if not sc0.narration.strip():
            hold = float(sc0.visual.get("hold_seconds", 2.0))
            dest = d / f"scene_{sc0.idx:03d}.mp3"
            media.run(["-f", "lavfi", "-i", "anullsrc=r=44100:cl=mono", "-t", f"{hold:.2f}", "-c:a", "libmp3lame",
                       "-b:a", "64k", str(dest)])
            sc0.audio_path, sc0.audio_duration, sc0.alignment = str(dest), media.duration(dest), {"words": [], "silent": True}
            db.commit()
            continue
        text = " ".join(sc.narration.strip() for sc in g)
        take = d / f"take_{sc0.idx:03d}.mp3"
        if toon:        # calm read for tribute/tragedy scenes: chart.extra.calm or visual.calm
            from ..providers.kokoro_tts import beats as _beats
            calm, bi = [], 0
            for sc in g:
                nb = len(_beats(sc.narration.strip()))
                if (sc.visual or {}).get("calm") or ((sc.visual or {}).get("chart") or {}).get("extra", {}).get("calm"):
                    calm += range(bi, bi + nb)
                bi += nb
            settings_store.update(db, "voice", {"calm_beats": calm})
        res = tts.synthesize(db, video.id, tts.apply_pronunciations(text, pron, ipa=vs.get("provider") in ("kokoro", "michael")), take, preset=preset,
                             previous_text=tts.apply_pronunciations(text, {}, ipa=False) if toon else "")
        if toon:
            video.script = {**video.script, "voice_report": res.get("report")}
        dur = media.duration(take)
        words = _phrase_words(text, res.get("phrases"), dur) or _display_words(text, dur)
        phrase_timed = bool(res.get("phrases")) and len(words) == len(text.split())
        # Split the take at the word boundaries between scenes (the audio stays continuous).
        bounds, wi = [0.0], 0
        for sc in g[:-1]:
            wi += len(sc.narration.split())
            bounds.append(round((words[wi - 1]["end"] + words[wi]["start"]) / 2, 3))
        bounds.append(dur)
        if len(g) > 1 and not phrase_timed:  # snap estimated cuts to the real breaths in the audio
            ps = _pauses(take)
            for j in range(1, len(bounds) - 1):
                bounds[j] = _snap(bounds[j], ps, bounds[j - 1] + 0.3, dur - 0.3)
            # re-time words inside each scene so captions stay locked to the snapped cuts
            wi = 0
            for j, sc in enumerate(g):
                n = len(sc.narration.split())
                seg = _display_words(sc.narration, bounds[j + 1] - bounds[j])
                for k, w in enumerate(seg):
                    words[wi + k] = {**w, "start": w["start"] + bounds[j], "end": w["end"] + bounds[j]}
                wi += n
        wi = 0
        for j, sc in enumerate(g):
            a, b = bounds[j], bounds[j + 1]
            dest = d / f"scene_{sc.idx:03d}.mp3"
            if len(g) == 1:
                import shutil
                shutil.copy(take, dest)
            else:
                media.run(["-i", str(take), "-af", f"atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS", "-c:a", "libmp3lame",
                           "-b:a", "192k", str(dest)])
            n = len(sc.narration.split())
            sc.audio_path = str(dest)
            sc.audio_duration = media.duration(dest)
            sc.alignment = {"words": [{**w, "start": max(0.0, w["start"] - a), "end": max(0.0, w["end"] - a)}
                                      for w in words[wi:wi + n]],
                            "continues": j < len(g) - 1}
            wi += n
        free = str(res["voice_id"]).startswith("kokoro")
        db.add(Asset(video_id=video.id, kind="narration", path=str(take),
                     source=("Kokoro TTS " if free else "Supertonic 3 TTS " if toon else "ElevenLabs voice ") + str(res["voice_id"]),
                     license="Kokoro-82M, Apache-2.0" if free else "Supertonic 3 weights, OpenRAIL-M (commercial use permitted)" if toon
                     else "ElevenLabs paid plan — commercial use permitted",
                     commercial_use=True, ai_generated=True))
        db.commit()
    total = sum(s.audio_duration for s in scenes)
    emit(db, video, f"Narration complete: {total:.1f}s across {len(scenes)} scenes")
