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
        "build": bspec, "text": spec.get("text", ""), "kicker": spec.get("kicker", ""),
        "consts": {"G": S.G, "FY": S.FY, "PY": S.PY, "RIM": list(S.RIM), "FLY_T": S.FLY_T, "SNAP_T": S.SNAP_T},
        "events": [e for e in sc.events if e["t"] < duration - 0.05],
    }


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
