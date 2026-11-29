"""Bobblehead stickman animations: a cartoon stick body in team colours with the player's licensed photo as a
big bobbling head, doing a jumper, a dunk, or a celebration on the animated background.

Clearly a cartoon (no realistic likeness is generated, the face is an attributed Commons photo), so it is not
"altered or synthetic realistic content". Writes <clip>.sfx.json with timed sound cues (dribble, rim, swish,
crowd...) that the audio mix lays exactly on the action.
"""
from __future__ import annotations

import json
import math
import random
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

from .charts import GOLD, TEXT, W, _bg, _bgf, _photo_disc, team_colors
from .procedural import FramePipe, ease, font

G = 1250                          # floor line (captions live below ~1290)
SEG = {"torso": 175, "neck": 16, "uarm": 98, "farm": 92, "thigh": 118, "shin": 118}
HEAD = 225                        # photo disc diameter (bobblehead)


def _lerp(a, b, k):
    return a + (b - a) * k


def _smooth(k):
    k = max(0.0, min(1.0, k))
    return k * k * (3 - 2 * k)


def _dir(deg):                    # 0 = straight down, 90 = right, 180 = up
    r = math.radians(deg)
    return math.sin(r), math.cos(r)


POSES = {
    "idle":     dict(torso=178, rsh=25, rel=35, lsh=-25, lel=-35, rhip=8, rkn=-4, lhip=-8, lkn=4),
    "dribble":  dict(torso=172, rsh=55, rel=-45, lsh=-30, lel=-40, rhip=18, rkn=-22, lhip=-14, lkn=18),
    "gather":   dict(torso=170, rsh=120, rel=55, lsh=-120, lel=-55, rhip=30, rkn=-55, lhip=-22, lkn=45),
    "rise":     dict(torso=180, rsh=165, rel=12, lsh=-158, lel=-20, rhip=6, rkn=-10, lhip=-4, lkn=8),
    "follow":   dict(torso=181, rsh=150, rel=-12, lsh=-60, lel=-30, rhip=4, rkn=-6, lhip=-6, lkn=6),
    "arms_up":  dict(torso=180, rsh=150, rel=15, lsh=-150, lel=-15, rhip=12, rkn=-6, lhip=-12, lkn=6),
    "arms_up2": dict(torso=180, rsh=170, rel=-10, lsh=-170, lel=10, rhip=4, rkn=-2, lhip=-4, lkn=2),
    "run_a":    dict(torso=165, rsh=-35, rel=70, lsh=40, lel=60, rhip=40, rkn=-60, lhip=-35, lkn=25),
    "run_b":    dict(torso=165, rsh=40, rel=60, lsh=-35, lel=70, rhip=-35, rkn=25, lhip=40, lkn=-60),
    "leap":     dict(torso=168, rsh=175, rel=5, lsh=-80, lel=-40, rhip=60, rkn=-80, lhip=-10, lkn=40),
    "hang":     dict(torso=185, rsh=172, rel=0, lsh=-40, lel=-20, rhip=20, rkn=-30, lhip=-15, lkn=20),
    "flex":     dict(torso=180, rsh=95, rel=95, lsh=-95, lel=-95, rhip=18, rkn=-8, lhip=-18, lkn=8),
}


def _blend(a: dict, b: dict, k: float) -> dict:
    return {key: _lerp(a[key], b[key], k) for key in a}


def _track(keys, t):
    """keys: [(t, value)] sorted; smooth-interpolated value (dict poses or numbers)."""
    if t <= keys[0][0]:
        return keys[0][1]
    for (t0, v0), (t1, v1) in zip(keys, keys[1:]):
        if t <= t1:
            k = _smooth((t - t0) / max(1e-6, t1 - t0))
            return _blend(v0, v1, k) if isinstance(v0, dict) else _lerp(v0, v1, k)
    return keys[-1][1]


def _skeleton(root, p):
    """Forward kinematics -> joint positions."""
    x, y = root
    tx, ty = _dir(p["torso"])
    sh = (x + tx * SEG["torso"], y + ty * SEG["torso"])
    neck = (sh[0] + tx * SEG["neck"], sh[1] + ty * SEG["neck"])
    head = (neck[0] + tx * HEAD / 2, neck[1] + ty * HEAD / 2)
    J = {"hip": (x, y), "sh": sh, "neck": neck, "head": head}
    for side in ("r", "l"):
        a = p[f"{side}sh"]
        ex, ey = _dir(a)
        el = (sh[0] + ex * SEG["uarm"], sh[1] + ey * SEG["uarm"])
        hx, hy = _dir(a + p[f"{side}el"])
        J[f"{side}el"] = el
        J[f"{side}hand"] = (el[0] + hx * SEG["farm"], el[1] + hy * SEG["farm"])
        b = p[f"{side}hip"]
        kx, ky = _dir(b)
        kn = (x + kx * SEG["thigh"], y + ky * SEG["thigh"])
        fx, fy = _dir(b + p[f"{side}kn"])
        J[f"{side}knee"] = kn
        J[f"{side}foot"] = (kn[0] + fx * SEG["shin"], kn[1] + fy * SEG["shin"])
    return J


def _stand_y(p):
    """Pelvis height that puts the lower foot on the floor for pose p."""
    J = _skeleton((0, 0), p)
    return G - max(J["rfoot"][1], J["lfoot"][1]) - 8


def _ball(d, c, r=34, spin=0.0):
    x, y = c
    d.ellipse([x - r, y - r, x + r, y + r], fill=(232, 110, 32), outline=(40, 20, 10), width=4)
    for k in (0, 1):
        a = spin + k * math.pi / 2
        dx, dy = math.cos(a) * r, math.sin(a) * r
        d.line([(x - dx, y - dy), (x + dx, y + dy)], fill=(40, 20, 10), width=3)
    d.arc([x - r * 0.55 - r, y - r, x - r * 0.55 + r, y + r], -60, 60, fill=(40, 20, 10), width=3)
    d.arc([x + r * 0.55 - r, y - r, x + r * 0.55 + r, y + r], 120, 240, fill=(40, 20, 10), width=3)


def _hoop(d, rim, bend=0.0, net_wiggle=0.0):
    rx, ry = rim
    d.rectangle([rx + 70, ry - 150, rx + 84, ry + 40], fill=(225, 230, 240))            # backboard
    d.rectangle([rx + 84, ry - 20, rx + 150, ry - 6], fill=(140, 145, 160))              # arm to pole
    d.rectangle([rx + 140, ry - 20, rx + 158, G], fill=(110, 115, 130))                 # pole
    d.rectangle([rx + 20, ry - 110, rx + 70, ry - 60], outline=(225, 60, 60), width=5)  # target box
    y = ry + bend
    top = [(rx - 62 + i * 124 / 6, y) for i in range(7)]
    bot = [(rx - 38 + i * 76 / 6 + math.sin(net_wiggle * 9 + i) * 9 * net_wiggle, y + 95) for i in range(7)]
    for a, b in zip(top, bot):
        d.line([a, b], fill=(240, 240, 240), width=3)
    for k in (0.33, 0.66):
        d.line([(_lerp(top[i][0], bot[i][0], k), _lerp(top[i][1], bot[i][1], k)) for i in range(7)],
               fill=(240, 240, 240), width=2)
    d.ellipse([rx - 66, y - 12, rx + 66, y + 12], outline=(240, 90, 30), width=8)        # rim


def _limb(d, pts, color, w):
    d.line(pts, fill=color, width=w, joint="curve")
    for p in pts:
        d.ellipse([p[0] - w / 2, p[1] - w / 2, p[0] + w / 2, p[1] + w / 2], fill=color)


def _figure(im, J, team, disc, head_tilt):
    prim, sec = team
    d = ImageDraw.Draw(im)
    white = (245, 247, 252)
    for s in ("l", "r"):          # legs and shoes
        _limb(d, [J["hip"], J[f"{s}knee"], J[f"{s}foot"]], white, 22)
        fx, fy = J[f"{s}foot"]
        d.ellipse([fx - 26, fy - 12, fx + 30, fy + 12], fill=(25, 25, 30))
    hx, hy = J["hip"]             # shorts
    d.polygon([(hx - 42, hy - 24), (hx + 42, hy - 24), (hx + 48, hy + 40), (hx - 48, hy + 40)], fill=sec)
    d.line([J["hip"], J["sh"]], fill=prim, width=84)                     # jersey torso
    d.line([J["hip"], J["sh"]], fill=sec, width=10)
    for s in ("l", "r"):
        _limb(d, [J["sh"], J[f"{s}el"], J[f"{s}hand"]], white, 20)
        x, y = J[f"{s}hand"]
        d.ellipse([x - 13, y - 13, x + 13, y + 13], fill=white)
    rot = disc.rotate(head_tilt, resample=Image.BICUBIC)
    im.paste(rot, (int(J["head"][0] - rot.width / 2), int(J["head"][1] - rot.height / 2)), rot)


def render_stickman(spec: dict, duration: float, out: Path, fps: int = 30) -> Path:
    """spec: action (shoot|dunk|celebrate), player, team, photo, text (big caption that pops on the payoff),
    kicker (small label at the top)."""
    action = spec.get("action", "shoot")
    team = team_colors(spec.get("team", ""))
    nframes = max(2, int(duration * fps))
    base = _bg(seed=23)
    ring = team[1] if sum(team[1]) > 220 else (team[0] if sum(team[0]) > 220 else GOLD)   # keep the ring visible
    if spec.get("photo"):
        disc = _photo_disc(spec["photo"], HEAD, ring)
    else:                         # no licensed photo -> initials head
        disc = Image.new("RGBA", (HEAD + 120, HEAD + 120), (0, 0, 0, 0))
        dd = ImageDraw.Draw(disc)
        dd.ellipse([60, 60, 60 + HEAD, 60 + HEAD], fill=team[0], outline=team[1], width=10)
        ini = "".join(w[0] for w in spec.get("player", "?").split()[:2]).upper()
        dd.text((60 + HEAD / 2, 60 + HEAD / 2), ini, font=font("Anton-Regular.ttf", 80), anchor="mm", fill=TEXT)
    rnd = random.Random(5)
    rim = (790, 640) if action != "dunk" else (800, 690)
    events, ev_done = [], set()

    def cue(key, t_s, name, gain=0):
        if key not in ev_done:
            ev_done.add(key)
            events.append({"t": round(t_s, 3), "sfx": name, "gain_db": gain})

    # ---------------- choreography (normalised time u in [0,1]) ----------------
    if action == "dunk":
        pose_keys = [(0.0, POSES["run_a"])] + [(0.04 * i, POSES["run_a" if i % 2 else "run_b"]) for i in range(1, 9)] + \
                    [(0.38, POSES["gather"]), (0.47, POSES["leap"]), (0.55, POSES["hang"]), (0.70, POSES["hang"]),
                     (0.78, POSES["idle"]), (0.86, POSES["flex"]), (1.0, POSES["flex"])]
        x_keys = [(0.0, 150), (0.36, 560), (0.55, rim[0] - 70), (0.72, rim[0] - 80), (0.80, rim[0] - 170), (1.0, rim[0] - 190)]
        lift_keys = [(0.0, 0), (0.36, 0), (0.40, -30), (0.55, -235), (0.70, -225), (0.78, 0), (1.0, 0)]
    elif action == "celebrate":
        pose_keys = [(0.0, POSES["idle"])] + [(0.08 + 0.12 * i, POSES["arms_up" if i % 2 else "arms_up2"]) for i in range(8)]
        x_keys = [(0.0, 430), (1.0, 470)]
        lift_keys = [(0.0, 0)] + [(0.08 + 0.06 * i, -70 if i % 2 else 0) for i in range(16)]
    else:  # shoot
        pose_keys = [(0.0, POSES["dribble"]), (0.10, POSES["idle"]), (0.18, POSES["dribble"]), (0.26, POSES["gather"]),
                     (0.36, POSES["rise"]), (0.44, POSES["follow"]), (0.56, POSES["follow"]), (0.62, POSES["idle"]),
                     (0.75, POSES["arms_up"]), (0.87, POSES["arms_up2"]), (1.0, POSES["arms_up"])]
        x_keys = [(0.0, 300), (1.0, 320)]
        lift_keys = [(0.0, 0), (0.26, 20), (0.38, -125), (0.50, -40), (0.56, 0), (0.80, -50), (0.88, 0), (1.0, 0)]

    pipe = FramePipe(out, W, 1920, fps)
    head_v, head_a, prev_y = 0.0, 0.0, None
    confetti = []
    try:
        for fi in range(nframes):
            ts = fi / fps
            u = fi / (nframes - 1)
            p = _track(pose_keys, u)
            x = _track(x_keys, u)
            y = _stand_y(p) + _track(lift_keys, u)
            J = _skeleton((x, y), p)
            # bobblehead spring: the head lags vertical motion and wobbles back
            if prev_y is not None:
                head_v += -(y - prev_y) * 0.9
            head_v += -head_a * 0.35
            head_v *= 0.78
            head_a += head_v
            prev_y = y
            tilt = max(-22, min(22, head_a * 0.6))
            ball, spin, bend, wiggle, flash, shake = None, ts * 7, 0.0, 0.0, 0.0, 0.0

            if action == "shoot":
                if u < 0.26:                                       # dribble
                    ph = (u * 9.5) % 1.0
                    hand = J["rhand"]
                    ball = (hand[0] + 10, _lerp(hand[1] + 30, G - 34, 1 - abs(1 - 2 * ph)))
                    if ph > 0.45 and ph < 0.55:
                        cue(f"b{int(u * 9.5)}", ts, "bounce", -2)
                elif u < 0.42:
                    ball = (J["rhand"][0], J["rhand"][1] - 30)
                elif u < 0.72:                                     # flight
                    k = (u - 0.42) / 0.30
                    s = (J["rhand"][0], J["rhand"][1] - 30) if u < 0.43 else (x + 60, _stand_y(POSES["rise"]) - 150 - 330)
                    tx, ty = rim
                    ball = (_lerp(s[0], tx, k), _lerp(s[1], ty, k) - math.sin(math.pi * k) * 330)
                    if u > 0.425:
                        cue("release", ts, "whoosh", -4)
                else:                                              # through the net and down
                    k = min(1, (u - 0.72) / 0.12)
                    ball = (rim[0] + k * 25, _lerp(rim[1] + 10, G - 34, k * k))
                    wiggle = max(0, 1 - (u - 0.72) / 0.25)
                    cue("swish", ts, "swish", 2)
                    cue("crowd", ts + 0.1, "crowd", -3)
                    if u < 0.76:
                        flash = 1 - (u - 0.72) / 0.04
            elif action == "dunk":
                if u < 0.36:
                    ph = (u * 11) % 1.0
                    hand = J["rhand"]
                    ball = (hand[0] + 14, _lerp(hand[1] + 25, G - 34, 1 - abs(1 - 2 * ph)))
                    if 0.45 < ph < 0.55:
                        cue(f"d{int(u * 11)}", ts, "bounce", -3)
                elif u < 0.555:
                    ball = (J["rhand"][0] + 8, J["rhand"][1] - 34)
                    cue("leap", ts, "riser", -6)
                elif u < 0.68:
                    k = min(1, (u - 0.555) / 0.05)
                    ball = (rim[0], _lerp(rim[1] - 50, rim[1] + 70, k)) if k < 1 else \
                           (rim[0] + 20, _lerp(rim[1] + 70, G - 34, min(1, (u - 0.605) / 0.08)))
                    bend = 26 * max(0, 1 - (u - 0.555) / 0.1) * math.cos((u - 0.555) * 120)
                    wiggle = max(0, 1 - (u - 0.555) / 0.2)
                    cue("slam", ts, "boom", 0)
                    cue("rim", ts, "rim", -1)
                    cue("crowd", ts + 0.15, "crowd", -1)
                    shake = max(0, 1 - (u - 0.555) / 0.06) * 18
                    flash = max(0, 1 - (u - 0.555) / 0.05)
                else:
                    ball = (rim[0] + 30 + (u - 0.68) * 200, G - 34)
            else:  # celebrate
                if not confetti:
                    confetti = [(rnd.uniform(80, W - 80), rnd.uniform(-600, -50), rnd.uniform(-60, 60),
                                 rnd.choice([GOLD, team[0], team[1], (255, 255, 255)])) for _ in range(90)]
                cue("cheer", 0.15, "crowd", 0)
                cue("horn", 0.1, "airhorn", -6)

            im = _bgf(base, fi).convert("RGBA")
            d = ImageDraw.Draw(im)
            # floor glow
            d.ellipse([x - 140, G - 18, x + 140, G + 22], fill=(0, 0, 0, 110))
            if action != "celebrate":
                _hoop(d, rim, bend, wiggle)
            if action == "dunk" and 0.36 < u < 0.56:                 # speed lines
                for i in range(6):
                    yy = J["sh"][1] + i * 40 - 60
                    d.line([(x - 220 - i * 18, yy), (x - 90, yy)], fill=(255, 255, 255, 120), width=5)
            _figure(im, J, team, disc, tilt)
            d = ImageDraw.Draw(im)
            if ball:
                _ball(d, ball, spin=spin)
            if confetti:
                for i, (cx, cy, vx, col) in enumerate(confetti):
                    yy = cy + ts * 520 + math.sin(ts * 4 + i) * 20
                    xx = cx + vx * ts + math.sin(ts * 3 + i) * 15
                    if yy < G:
                        d.rectangle([xx, yy, xx + 14, yy + 7], fill=col)
            if flash > 0:                                              # impact burst at the rim
                r = 60 + (1 - flash) * 160
                d.ellipse([rim[0] - r, rim[1] - r, rim[0] + r, rim[1] + r], outline=GOLD + (int(255 * flash),), width=10)
            # text: kicker always, payoff text pops on the moment
            if spec.get("kicker"):
                kf = font("DejaVuSans-Bold.ttf", 40)
                tw = d.textlength(spec["kicker"].upper(), font=kf)
                d.rounded_rectangle([W / 2 - tw / 2 - 30, 130, W / 2 + tw / 2 + 30, 198], radius=34, fill=GOLD)
                d.text((W / 2, 164), spec["kicker"].upper(), font=kf, anchor="mm", fill=(12, 12, 20))
            pay = {"shoot": 0.72, "dunk": 0.555, "celebrate": 0.08}[action]
            if spec.get("text") and u >= pay:
                k = min(1, (u - pay) / 0.06)
                sz = int(_lerp(160, 112, ease(k)))
                d.text((W / 2, 275), spec["text"].upper(), font=font("Anton-Regular.ttf", sz), anchor="mm",
                       fill=GOLD, stroke_width=6, stroke_fill=(0, 0, 0))
            frame = im.convert("RGB")
            if shake:
                frame = frame.transform(frame.size, Image.AFFINE,
                                        (1, 0, rnd.uniform(-shake, shake), 0, 1, rnd.uniform(-shake, shake)))
            pipe.write(frame)
    finally:
        pipe.close()
    out.with_suffix(".sfx.json").write_text(json.dumps(sorted(events, key=lambda e: e["t"])))
    return out
