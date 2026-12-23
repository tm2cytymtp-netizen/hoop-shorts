"""3D stickman scenes: the same choreography as stickman.py (every move, opponents, ball physics, build steps),
exported frame by frame and rendered in 3D (three.js, rigged Mixamo X Bot, headless Chrome with software WebGL).

render_stickman3d() has the same signature as stickman.render_stickman(); visuals.py tries 3D first and falls back
to 2D if Chrome / three.js are missing or the render fails, so a day is never lost.
"""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

from . import stickman as S
from .charts import GOLD, _photo_disc, team_colors

REPO = Path(__file__).resolve().parents[3]
D3 = REPO / "3d"
CHROME = os.environ.get("HOOP_CHROME", "/usr/bin/google-chrome")


def available() -> bool:
    if os.environ.get("HOOP_3D", "on") == "off":
        return False
    return Path(CHROME).exists() and (D3 / "node_modules/three/build/three.module.js").exists() \
        and (D3 / "models/Xbot.glb").exists()


def ensure_three() -> None:
    """Install three.js into 3d/ and the Playwright driver once (both from the package registries)."""
    try:
        import playwright  # noqa: F401
    except ImportError:
        subprocess.run([sys.executable, "-m", "pip", "install", "-q", "--break-system-packages", "playwright"],
                       check=False, timeout=300)
    if not (D3 / "node_modules/three/build/three.module.js").exists():
        subprocess.run(["npm", "install", "--no-audit", "--no-fund", "--silent", "three@0.170.0"], cwd=D3, check=False,
                       timeout=300)


def _rig_frame(r, t):
    hip = r.pelvis(t)
    J = r.joints(t)
    return {"p": [round(hip[0], 2), round(hip[1], 2)], "lean": round(r.lean(t), 2), "f": r.f,
            "sh": [round(J["sh"][0], 2), round(J["sh"][1], 2)],
            "hn": [round(v, 2) for v in r.hands["n"](t)], "hf": [round(v, 2) for v in r.hands["f"](t)],
            "fn": [round(v, 2) for v in r.feet["n"](t)], "ff": [round(v, 2) for v in r.feet["f"](t)]}


def export(spec: dict, duration: float, fps: int = 30) -> dict:
    action = spec.get("action", "shoot")
    if action not in S.ACTIONS:
        action = "shoot"
    bspec = spec.get("build")
    sc = S.build(action, duration, min_pre=1.35 if bspec else 0.0)
    for r in (sc.hero, sc.opp):
        if r is not None and not hasattr(r, "feet"):
            r.finalize_limbs()
    if bspec:                                       # same build cues as the 2D renderer
        sc.cue(S.FLY_T, "whoosh", -6)
        sc.cue(S.SNAP_T, "pop", 0)
        sc.cue(S.SNAP_T, "thud", -6)
        sc.cue(S.SNAP_T + 0.12, "ding", -8)
        if bspec.get("part") == "head":
            sc.cue(S.SNAP_T + 0.1, "crowd", -4)
    frames = []
    n = max(2, int(duration * fps))
    for i in range(n):
        t = i / fps
        fr = {"h": _rig_frame(sc.hero, t)}
        if sc.opp is not None:
            fr["o"] = _rig_frame(sc.opp, t)
        if sc.ball is not None:
            b = sc.ball(t)
            fr["b"] = [round(b[0], 2), round(b[1], 2)]
            fr["bb"] = any(a <= t <= c for a, c in sc.ball_back)
        frames.append(fr)
    team = team_colors(spec.get("team", ""))
    return {
        "fps": fps, "duration": duration, "action": action, "frames": frames,
        "payoff": sc.payoff, "hoop": sc.hoop, "three_x": sc.three_x, "focus": list(sc.focus),
        "rings": [[t, list(p)] for t, p in sc.rings], "rim_hits": sc.rim_hits, "shake": sc.shake_t,
        "confetti": sc.confetti, "dust": sc.dust,
        "team": ["#%02x%02x%02x" % tuple(team[0]), "#%02x%02x%02x" % tuple(team[1])],
        "build": bspec, "body": _body(spec.get("body")), "dynamic": bool(spec.get("dynamic")), "title_from": spec.get("title_from"), "model": spec.get("model") or "athlete",   # owner 2026-12-09: realistic athlete bodies by default ("ybot" = old mannequin)
         "skin": spec.get("skin"), "number": spec.get("number"), "text": spec.get("text", ""), "kicker": spec.get("kicker", ""),
        "consts": {"G": S.G, "FY": S.FY, "PY": S.PY, "RIM": list(S.RIM), "FLY_T": S.FLY_T, "SNAP_T": S.SNAP_T},
        "events": _sync_events(sc.events, frames, fps, duration),
    }


def _body(b: dict | None) -> dict | None:
    """chart.body = the player's measured body (e.g. NBA Draft Combine): height_in (barefoot), wingspan_in,
    weight_lb. The 3D rig is scaled to it: height, arm length (so the span matches the wingspan) and girth."""
    if not b or not b.get("height_in"):
        return None
    out = {"height_m": round(b["height_in"] * 0.0254, 4)}
    if b.get("wingspan_in"):
        out["wingspan_m"] = round(b["wingspan_in"] * 0.0254, 4)
    if b.get("weight_lb"):
        out["weight_kg"] = round(b["weight_lb"] * 0.45359237, 2)
    return out


def _sync_events(events: list, frames: list, fps: int, duration: float) -> list:
    """Re-derive contact sounds from the motion that is actually rendered: a bounce on every frame the ball
    meets the floor, a swish/rim exactly when the ball drops through the rim, a thud when a foot lands."""
    keep = [e for e in events if e["sfx"] not in ("bounce", "thud") and e["t"] < duration - 0.05]
    out = []
    floor = S.G - S.BALL_R
    by = [f["b"][1] if "b" in f else None for f in frames]
    bx = [f["b"][0] if "b" in f else None for f in frames]
    for i in range(1, len(frames) - 1):
        if by[i] is None or by[i - 1] is None or by[i + 1] is None:
            continue
        if by[i] >= floor - 28 and by[i] >= by[i - 1] and by[i] > by[i + 1]:          # lowest point = floor hit
            speed = abs(by[i] - by[i - 1]) * fps
            out.append({"t": round(i / fps, 3), "sfx": "bounce", "gain_db": round(-3 - 9 * (1 - min(1, speed / 900)), 1)})
    rim_t = None
    for i in range(1, len(frames)):
        if by[i] is None or by[i - 1] is None:
            continue
        if by[i - 1] < S.RIM[1] <= by[i] and abs(bx[i] - S.RIM[0]) < 70:
            rim_t = round(i / fps, 3)
            break
    for e in keep:                                      # snap swish / rim / boom to the real rim crossing
        if rim_t is not None and e["sfx"] in ("swish", "rim", "boom") and abs(e["t"] - rim_t) < 0.35:
            e = {**e, "t": rim_t}
        out.append(e)
    for key in ("h", "o"):                              # footsteps from the rendered feet
        for foot in ("fn", "ff"):
            air = False
            for i, f in enumerate(frames):
                if key not in f:
                    break
                y = f[key][foot][1]
                if y < S.FY - 14:
                    air = True
                elif air and y >= S.FY - 2:
                    air = False
                    out.append({"t": round(i / fps, 3), "sfx": "thud", "gain_db": -9 if key == "h" else -12})
    out.sort(key=lambda e: e["t"])
    dedup = []
    for e in out:                                       # two feet landing together = one thud
        if dedup and dedup[-1]["sfx"] == e["sfx"] and e["t"] - dedup[-1]["t"] < 0.06:
            continue
        dedup.append(e)
    return dedup


def render_stickman3d(spec: dict, duration: float, out: Path, fps: int = 30) -> Path:
    ensure_three()
    if not available():
        raise RuntimeError("3D renderer unavailable (Chrome or three.js missing)")
    data = export(spec, duration, fps)
    job = Path(out).with_suffix(".3d")
    job.mkdir(parents=True, exist_ok=True)
    team = team_colors(spec.get("team", ""))
    ring = team[1] if sum(team[1]) > 220 else (team[0] if sum(team[0]) > 220 else GOLD)
    if spec.get("photo"):
        disc = _photo_disc(spec["photo"], 440, ring)
    else:
        from PIL import Image, ImageDraw
        from .procedural import font
        disc = Image.new("RGBA", (560, 560), (0, 0, 0, 0))
        dd = ImageDraw.Draw(disc)
        dd.ellipse([60, 60, 500, 500], fill=tuple(team[0]), outline=tuple(team[1]), width=16)
        ini = "".join(w[0] for w in spec.get("player", "?").split()[:2]).upper()
        dd.text((280, 280), ini, font=font("Anton-Regular.ttf", 200), anchor="mm", fill=(245, 245, 250))
    disc.save(job / "face_disc.png")
    S._hologram(disc).save(job / "face_holo.png")
    (job / "data.json").write_text(json.dumps(data))
    rel = job.resolve()
    cmd = [sys.executable, str(D3 / "capture.py"), str(out), str(duration), "--page", "index5.html",
           "--job", str(rel)]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=1800)
    if r.returncode != 0 or not Path(out).exists() or Path(out).stat().st_size < 10000:
        raise RuntimeError("3D render failed: " + (r.stderr or r.stdout)[-800:])
    Path(out).with_suffix(".sfx.json").write_text(json.dumps(sorted(data["events"], key=lambda e: e["t"])))
    shutil.rmtree(job, ignore_errors=True)
    return Path(out)


def render_ant3d(spec: dict, duration: float, out: Path, fps: int = 30) -> Path:
    """'Can <team> beat a dying ant?' comedy beats (intro | play | final), fully scripted in 3d/ant.html."""
    ensure_three()
    if not available():
        raise RuntimeError("3D renderer unavailable (Chrome or three.js missing)")
    from urllib.parse import urlencode
    q = urlencode({"beat": spec.get("beat", "intro"), "dur": f"{duration:.3f}", "rec": spec.get("record", "")})
    ev = Path(out).with_suffix(".sfx.json")
    cmd = [sys.executable, str(D3 / "capture.py"), str(out), str(duration), "--page", "ant.html", "--query", q,
           "--events", str(ev)]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=1800)
    if r.returncode != 0 or not Path(out).exists() or Path(out).stat().st_size < 10000:
        raise RuntimeError("3D ant render failed: " + (r.stderr or r.stdout)[-800:])
    return Path(out)


def render_blocky3d(spec: dict, duration: float, out: Path, fps: int = 30) -> Path:
    """Blocky toy-figure story scenes ("In This Town" style, owner request 2026-12-09), scripted in 3d/blocky.js.
    spec: beat, player, photo, team, number, skin, kicker, text."""
    ensure_three()
    if not available():
        raise RuntimeError("3D renderer unavailable (Chrome or three.js missing)")
    job = Path(out).with_suffix(".3d")
    job.mkdir(parents=True, exist_ok=True)
    team = team_colors(spec.get("team", ""))
    ring = team[1] if sum(team[1]) > 220 else (team[0] if sum(team[0]) > 220 else GOLD)
    if spec.get("photo"):
        disc = _photo_disc(spec["photo"], 440, ring)
    else:
        from PIL import Image, ImageDraw
        from .procedural import font
        disc = Image.new("RGBA", (560, 560), (0, 0, 0, 0))
        dd = ImageDraw.Draw(disc)
        dd.ellipse([60, 60, 500, 500], fill=tuple(team[0]), outline=tuple(team[1]), width=16)
        ini = "".join(w[0] for w in spec.get("player", "?").split()[:2]).upper()
        dd.text((280, 280), ini, font=font("Anton-Regular.ttf", 200), anchor="mm", fill=(245, 245, 250))
    disc.save(job / "face_disc.png")
    for i, ph in enumerate(spec.get("others") or []):   # extra real players in the scene (e.g. brothers): each gets his own licensed photo badge
        if ph:
            _photo_disc(ph, 440, ring).save(job / f"face_{i}.png")
    hexc = lambda c: "#%02x%02x%02x" % tuple(c[:3])
    data = {"beat": spec.get("beat", "hook"), "dur": duration, "team": [hexc(team[0]), hexc(team[1])],
            "team_name": spec.get("team", ""), "number": spec.get("number"), "skin": spec.get("skin") or "#4a2c1e",
            "kicker": spec.get("kicker", ""), "text": spec.get("text", ""), "extra": spec.get("extra") or {},
            "others": [bool(p) for p in (spec.get("others") or [])]}
    (job / "data.json").write_text(json.dumps(data))
    ev = Path(out).with_suffix(".sfx.json")
    cmd = [sys.executable, str(D3 / "capture.py"), str(out), str(duration), "--page", "blocky.html",
           "--job", str(job.resolve()), "--events", str(ev)]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=2400)
    if r.returncode != 0 or not Path(out).exists() or Path(out).stat().st_size < 10000:
        raise RuntimeError("3D blocky render failed: " + (r.stderr or r.stdout)[-800:])
    shutil.rmtree(job, ignore_errors=True)
    return Path(out)


def _beat_source(js: str, beat: str) -> str:
    """scenes.js without the code of the other beats."""
    import re
    head, _, rest = js.partition("const BEATS = {")
    body, _, tail = rest.partition("\n};\n")
    parts = re.split(r"(?m)^(?=  \w+\(\) \{)", body)
    return head + "".join(x for x in parts if x.startswith(f"  {beat}() {{")) + tail


def render_toy3d(spec: dict, duration: float, out: Path, fps: int = 30) -> Path:
    """Smooth toy-character scene (owner approved 2026-12-22), scripted in 3d/toy/scenes.js. Finished clips and single frames are
    cached by content, so a re-run after a fix only renders the scenes that changed, and an interrupted run resumes.
    Raises if a real player has no licensed photo (owner rule: faces in every video)."""
    import hashlib
    from . import faces
    ensure_three()
    if not available():
        raise RuntimeError("3D renderer unavailable (Chrome or three.js missing)")
    if not spec.get("photo"):
        raise RuntimeError(f"no licensed photo for {spec.get('player')!r}: every star needs his real face")
    miss = [n for n, p in spec.get("others") or [] if not p]
    if miss:
        raise RuntimeError(f"no licensed photo for {miss}: leave them out of extra.faces")
    n = int(os.environ.get("HOOP_TOY_SAMPLES", "6"))
    total = max(2, int(round(duration * fps)))
    team = team_colors(spec.get("team", ""))
    hexc = lambda c: "#%02x%02x%02x" % tuple(c[:3])
    data = {"beat": spec["beat"], "dur": round(duration, 3), "team": [hexc(team[0]), hexc(team[1])], "number": spec.get("number"),
            "skin": spec.get("skin") or "#6b4430", "kicker": spec.get("kicker", ""), "text": spec.get("text", ""),
            "extra": spec.get("extra") or {}, "face": True, "others": [True] * len(spec.get("others") or [])}
    T = D3 / "toy"
    h = hashlib.sha1(json.dumps([data, n, spec["player"], spec.get("others") and [x[0] for x in spec["others"]]], sort_keys=True).encode())
    h.update((T / "engine.js").read_bytes() + (T / "toy.bin").read_bytes())
    h.update(_beat_source((T / "scenes.js").read_text(), spec["beat"]).encode())      # editing one beat keeps the others cached
    root = Path(os.environ.get("HOOP_TOY_CACHE", "/tmp/hoop-toy"))
    job = root / h.hexdigest()[:16]
    job.mkdir(parents=True, exist_ok=True)
    clip, ev = job / "clip.mp4", job / "events.json"
    if not clip.exists():
        faces.crop(spec["photo"], job / "face.png", spec["player"])
        for i, (nm, ph) in enumerate(spec.get("others") or []):
            faces.crop(ph, job / f"face_{i}.png", nm)
        (job / "data.json").write_text(json.dumps(data))
        for attempt in range(3):
            if len(list((job / "f").glob("*.jpg"))) >= total:
                break
            half = total // 2
            ps = [subprocess.Popen([sys.executable, str(T / "capture.py"), str(job), "frames", str(a), str(b), str(n)],
                                   stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True) for a, b in ((0, half), (half, total))]
            logs = [p.communicate(timeout=5400)[0] for p in ps]
        if len(list((job / "f").glob("*.jpg"))) < total:
            raise RuntimeError("toy render failed: " + " ".join(logs)[-900:])
        tmp = job / "tmp.mp4"
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-framerate", str(fps), "-i", str(job / "f/%05d.jpg"), "-c:v", "libx264",
                        "-preset", "fast", "-crf", "15", "-pix_fmt", "yuv420p", str(tmp)], check=True)
        tmp.rename(clip)
        shutil.rmtree(job / "f", ignore_errors=True)
    shutil.copy(clip, out)
    shutil.copy(ev, Path(out).with_suffix(".sfx.json"))
    return Path(out)
