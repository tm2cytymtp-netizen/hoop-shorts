"""Bobblehead stickman animations, v2.

A cartoon stick body in team colours with the player's licensed (attributed) Commons photo as a big bobbling
head. v2 is a small animation rig rather than pose-blending:

* two-bone IK for arms and legs, so feet stay planted on the floor (no sliding) and hands hold the ball;
* keyframes interpolated with time-aware Catmull-Rom splines, so motion keeps its momentum through keys
  (anticipation dip -> rise -> follow-through -> landing absorption) instead of stopping on each pose;
* the ball is simulated: dribble bounces, a real parabola to the rim, through the net, floor bounces;
* a spring-driven bobblehead, contact shadows, dust on landings, a ball trail, camera punch-in on the payoff;
* the actor layer is drawn at 2x and downsampled (anti-aliased lines).

Moves (spec["action"]): shoot, three (step-back), dunk, layup (finger roll), block (swats a faceless grey
opponent), crossover (grey defender falls), celebrate (jump + flex). The opponent is a generic grey figure with a
blank head, never a real person.

Clearly a cartoon, not "altered or synthetic realistic content". Writes <clip>.sfx.json with timed sound cues
(dribbles, squeaks, swish, rim, landings, crowd) that the audio mix lays exactly on the action.
"""
from __future__ import annotations

import json
import math
import random
from pathlib import Path

from PIL import Image, ImageDraw

from .charts import GOLD, TEXT, W, _bg, _bgf, _photo_disc, team_colors
from .procedural import FramePipe, ease, font

H = 1920
G = 1250                    # floor line (captions live below ~1290)
FY = G - 12                 # ankle height when standing
TORSO, NECK = 175, 14
UA, FA, TH, SH = 98, 92, 118, 118
PY = FY - 226               # standing pelvis height (knees a touch soft)
HEAD = 210                  # bobblehead diameter
RIM = (820, 470)
BALL_R = 34
GRAV = 2600.0               # px / s^2
SS = 2                      # supersampling of the actor layer
Y0, Y1 = 150, 1310          # actor layer band
ACTIONS = ("shoot", "fadeaway", "three", "dunk", "layup", "block", "crossover", "celebrate")
OUTLINE = (12, 14, 24)


# ------------------------------------------------------------------ maths helpers
def _smooth(k):
    k = max(0.0, min(1.0, k))
    return k * k * (3 - 2 * k)


def _ev(v, t):
    return v(t) if callable(v) else v


def _op(f, *vals):
    if isinstance(vals[0], tuple):
        return tuple(f(*xs) for xs in zip(*vals))
    return f(*vals)


def _mix(a, b, k):
    return _op(lambda x, y: x + (y - x) * k, a, b)


def _add(a, b):
    return (a[0] + b[0], a[1] + b[1])


class Track:
    """Keyframed value over time. Values: numbers, (x, y) tuples, or callables t -> value (sources that move,
    e.g. "40 px in front of the shoulder"). mode 'cr' = time-aware Catmull-Rom (keeps momentum through keys);
    'ease' = smoothstep per segment (comes to rest on each key: planted feet, anchor switches).
    arc > 0 lifts a foot that moves between two planted positions."""

    def __init__(self, keys, mode="cr", arc=0.0):
        self.k = sorted(keys, key=lambda kv: kv[0])
        self.mode, self.arc = mode, arc

    def __call__(self, t):
        k = self.k
        if t <= k[0][0]:
            return _ev(k[0][1], t)
        if t >= k[-1][0]:
            return _ev(k[-1][1], t)
        i = 0
        while not (k[i][0] <= t < k[i + 1][0]):
            i += 1
        (t0, v0), (t1, v1) = k[i], k[i + 1]
        u = (t - t0) / (t1 - t0)
        a, b = _ev(v0, t), _ev(v1, t)
        if self.mode == "ease":
            out = _mix(a, b, _smooth(u))
            if self.arc and isinstance(a, tuple) and not callable(v0) and not callable(v1):
                dx = abs(b[0] - a[0])
                if dx > 3:
                    out = (out[0], out[1] - min(self.arc, 0.5 * dx) * math.sin(math.pi * u))
            return out
        dt = t1 - t0
        m0 = _op(lambda p, q: (q - p) * dt / (t1 - k[i - 1][0]), _ev(k[i - 1][1], t), b) if i > 0 else _op(lambda x: 0.0, a)
        m1 = _op(lambda p, q: (q - p) * dt / (k[i + 2][0] - t0), a, _ev(k[i + 2][1], t)) if i + 2 < len(k) else _op(lambda x: 0.0, a)
        h00, h10, h01, h11 = 2 * u**3 - 3 * u**2 + 1, u**3 - 2 * u**2 + u, -2 * u**3 + 3 * u**2, u**3 - u**2
        return _op(lambda p0, p1, a0, a1: h00 * p0 + h10 * a0 + h01 * p1 + h11 * a1, a, b, m0, m1)


def _ik(a, target, l1, l2, side):
    """Two-bone IK: joint and (reach-clamped) end position. side picks the bend (elbows back, knees forward)."""
    dx, dy = target[0] - a[0], target[1] - a[1]
    d = math.hypot(dx, dy) or 1e-6
    dc = max(abs(l1 - l2) + 1, min(l1 + l2 - 0.5, d))
    base = math.atan2(dy, dx)
    A = math.acos(max(-1.0, min(1.0, (l1 * l1 + dc * dc - l2 * l2) / (2 * l1 * dc))))
    j = None
    for ang in (base + A, base - A):
        j = (a[0] + math.cos(ang) * l1, a[1] + math.sin(ang) * l1)
        if ((dx * (j[1] - a[1]) - dy * (j[0] - a[0])) > 0) == (side > 0):
            break
    return j, (a[0] + math.cos(base) * dc, a[1] + math.sin(base) * dc)


# ------------------------------------------------------------------ rig
class Rig:
    """One figure. Pelvis x/y and torso lean are tracks; hands and feet are IK targets."""

    def __init__(self, facing=1):
        self.f = facing
        self.kx, self.ky, self.kl = [], [], []
        self.kfeet = {"n": [], "f": []}
        self.khands = {"n": [], "f": []}
        self.jumps, self.bobs = [], []
        self.xmode = "ease"

    # sources in the figure's facing frame (dx > 0 = in front of the player)
    def R(self, dx, dy):
        return lambda t: _add(self.shoulder(t), (dx * self.f, dy))

    def P(self, dx, dy):
        return lambda t: _add(self.pelvis(t), (dx * self.f, dy))

    def plant(self, t, dx):
        return (self.x(t) + dx * self.f, FY)

    def finalize_body(self):
        self.x = Track(self.kx, self.xmode)
        self.y = Track(self.ky, "cr")
        self.lean = Track(self.kl, "cr")

    def finalize_limbs(self):
        self.feet = {s: Track(k, "ease", arc=68) for s, k in self.kfeet.items()}
        self.hands = {s: Track(k, "cr") for s, k in self.khands.items()}

    def pelvis(self, t):
        x, y = self.x(t), self.y(t)
        for t0, t1, h in self.jumps:
            if t0 < t < t1:
                u = (t - t0) / (t1 - t0)
                y -= 4 * h * u * (1 - u)
        for t0, t1, amp, per in self.bobs:
            if t0 <= t < t1:
                env = min(1.0, (t - t0) / 0.25, (t1 - t) / 0.25)
                y += amp * env * (0.5 - 0.5 * math.cos(2 * math.pi * (t - t0) / per))
        return (x, y)

    def up(self, t):
        a = math.radians(self.lean(t)) * self.f
        return (math.sin(a), -math.cos(a))

    def shoulder(self, t):
        (px, py), (ux, uy) = self.pelvis(t), self.up(t)
        return (px + ux * TORSO, py + uy * TORSO)

    def joints(self, t):
        hip, sh, up = self.pelvis(t), self.shoulder(t), self.up(t)
        J = {"hip": hip, "sh": sh, "up": up, "neck": (sh[0] + up[0] * NECK, sh[1] + up[1] * NECK)}
        for s in ("n", "f"):
            J[s + "el"], J[s + "hand"] = _ik(sh, self.hands[s](t), UA, FA, self.f)
            ft = self.feet[s](t)
            ft = (ft[0], min(ft[1], FY))
            J[s + "knee"], J[s + "foot"] = _ik(hip, ft, TH, SH, -self.f)
        return J


class Dribble:
    """Ball bouncing under a hand. segs: [(t_start, period, ahead, top_off)], each spanning whole periods so
    the ball is back in the hand at every segment boundary."""

    def __init__(self, rig, segs, until=None):
        self.rig, self.segs, self.until = rig, segs, until

    def _seg(self, t):
        s = self.segs[0]
        for sg in self.segs:
            if t >= sg[0]:
                s = sg
        return s

    def __call__(self, t):
        if self.until is not None:
            t = min(t, self.until)
        ts, per, ahead, top_off = self._seg(t)
        px, py = self.rig.pelvis(t)
        top, floor = py + top_off, G - BALL_R
        ph = max(0.0, t - ts) / per
        return (px + ahead * self.rig.f, floor - (floor - top) * abs(math.cos(math.pi * ph)))

    def hand(self, t):
        if self.until is not None:
            t = min(t, self.until)
        bx, by = self(t)
        top = self.rig.pelvis(t)[1] + self._seg(t)[3]
        reach = top - BALL_R + 6 + 46 * _smooth((by - top) / 150)
        return (bx - 8 * self.rig.f, min(by - BALL_R + 6, reach))

    def bounces(self, t_end):
        out = []
        for i, (ts, per, _a, _o) in enumerate(self.segs):
            te = self.segs[i + 1][0] if i + 1 < len(self.segs) else t_end
            k = 0
            while ts + per * (k + 0.5) < min(te, t_end):
                out.append(ts + per * (k + 0.5))
                k += 1
        return out


def _fall(ts, p, v, vx_decay=0.75, rest=0.55):
    """Free ball from time ts at p with velocity v: gravity, floor bounces, then rolls to rest.
    Returns (source, bounce_times)."""
    floor = G - BALL_R
    segs, t, (x, y), (vx, vy) = [], ts, p, v
    bounces = []
    for _ in range(6):
        disc = vy * vy + 2 * GRAV * (floor - y)
        dt = (-vy + math.sqrt(max(0.0, disc))) / GRAV
        segs.append((t, dt, x, y, vx, vy))
        t, x = t + dt, x + vx * dt
        vy_imp = vy + GRAV * dt
        bounces.append((t, min(1.0, vy_imp / 1600)))
        vy, vx, y = -vy_imp * rest, vx * vx_decay, floor
        if abs(vy) < 160:
            break
    roll = (t, x, vx)

    def src(tt):
        for t0, dt, x0, y0, vx0, vy0 in segs:
            if tt < t0 + dt:
                s = max(0.0, tt - t0)
                return (x0 + vx0 * s, y0 + vy0 * s + 0.5 * GRAV * s * s)
        t0, x0, vx0 = roll
        s = tt - t0
        return (x0 + vx0 * (1 - math.exp(-2.5 * s)) / 2.5, floor)
    return src, bounces


def _shot(p0, t0, p1, T):
    """Parabola from p0 at t0 that arrives at p1 after T seconds, then through the net and down."""
    vx = (p1[0] - p0[0]) / T
    vy = (p1[1] - p0[1] - 0.5 * GRAV * T * T) / T
    tn, net = t0 + T, 0.13
    exit_ = (p1[0] + 6, p1[1] + 92)
    fall, bounces = _fall(tn + net, exit_, (-70.0, 380.0))

    def src(t):
        if t <= tn:
            s = t - t0
            return (p0[0] + vx * s, p0[1] + vy * s + 0.5 * GRAV * s * s)
        if t <= tn + net:
            return _mix(p1, exit_, (t - tn) / net)
        return fall(t)
    src.vel = (vx, vy)
    return src, tn, bounces


# ------------------------------------------------------------------ choreography
class Scene:
    def __init__(self):
        self.hero = None
        self.opp = None
        self.ball = None
        self.ball_back = []          # (t0, t1): ball drawn behind the body (far hand)
        self.in_net = []             # (t0, t1): ball drawn inside the net
        self.events = []
        self.rim_hits = []           # (t, strength, bend)
        self.rings, self.dust = [], []
        self.payoff = 0.0
        self.hoop = True
        self.three_x = None
        self.focus = (W / 2, 900)
        self.shake_t = None
        self.confetti = False

    def cue(self, t, sfx, gain=0.0):
        self.events.append({"t": round(max(0.0, t), 3), "sfx": sfx, "gain_db": gain})


REST_N, REST_F = (24, 168), (-12, 170)


def _stand(rig, x, t_end, y=PY + 14, lean=8):
    rig.kx += [(0.0, x)]
    rig.ky += [(0.0, y)]
    rig.kl += [(0.0, lean)]


def _timing(D, M, post=0.7):
    S = 1.0
    if D < M + post + 0.3:
        S = max(0.62, (D - post - 0.3) / M)
    pre = max(0.3, min(1.3, D - S * M - post))
    return pre, S


def _period(pre, target=0.46):
    n = max(1, round(pre / target))
    return pre / n


def build(action, D, min_pre=0.0):
    sc = Scene()
    M = {"shoot": 2.7, "fadeaway": 2.7, "three": 2.9, "dunk": 3.2, "layup": 2.9, "block": 2.5, "crossover": 1.6,
         "celebrate": 1.4}[action]
    pre, S = _timing(D, M)
    if action == "celebrate":
        pre = 0.15
    if min_pre:
        pre = max(pre, min_pre)
        S = min(S, max(0.62, (D - pre - 0.6) / M))
    T = lambda u: pre + S * u           # noqa: E731
    pd = _period(pre)
    end = D + 1.0
    getattr(_MOVES, action)(sc, T, S, pre, pd, end, D)
    return sc


class _MOVES:
    # ---------------------------------------------------------- jumpers
    @staticmethod
    def _jumper(sc, T, S, pre, pd, end, D, three=False, fade=False):
        h = sc.hero = Rig(1)
        dl = -60 if fade else 12                         # in-air drift (fadeaway drifts back)
        x0 = 520 if three else 330
        xs = 352 if three else x0                        # where the shot goes up
        o = 0.12 if three else 0.0                       # extra lead-in for the step-back
        h.kx += [(0, x0), (T(0), x0)]
        if three:
            h.kx += [(T(0.16), x0 + 28), (T(0.40), xs)]
            h.jumps.append((T(0.20), T(0.40), 34))
        h.kx += [(T(0.50 + o), xs), (T(1.04 + o), xs + dl), (end, xs + dl)]
        h.ky += [(0, PY + 14), (T(0), PY + 14)]
        if three:
            h.ky += [(T(0.16), PY + 28), (T(0.40), PY + 30)]
        else:
            h.ky += [(T(0.28), PY + 30)]
        h.ky += [(T(0.40 + o), PY + 46), (T(0.50 + o), PY - 6), (T(1.04 + o), PY - 6), (T(1.16 + o), PY + 36),
                 (T(1.45 + o), PY + 4), (end, PY + 4)]
        h.jumps.append((T(0.50 + o), T(1.04 + o), 120 if not three else 128))
        h.bobs.append((0, T(0), 7, pd))
        h.kl += [(0, 8), (T(0), 8)]
        if three:
            h.kl += [(T(0.16), 18), (T(0.30), 2)]
        h.kl += [(T(0.38 + o), 13), (T(0.52 + o), -14 if fade else 1), (T(1.04 + o), -8 if fade else 3), (T(1.2 + o), 7),
                 (T(1.8 + o), 2), (end, 2)]
        h.finalize_body()
        # feet
        nf, ff = h.kfeet["n"], h.kfeet["f"]
        nf += [(0, (x0 + 34, FY)), (T(0), (x0 + 34, FY))]
        ff += [(0, (x0 - 26, FY)), (T(0), (x0 - 26, FY))]
        if three:
            nf += [(T(0.03), (x0 + 34, FY)), (T(0.15), (x0 + 104, FY)), (T(0.22), (x0 + 104, FY)),
                   (T(0.40), (xs + 34, FY))]
            ff += [(T(0.20), (x0 - 26, FY)), (T(0.38), (xs - 26, FY))]
            sc.cue(T(0.15), "squeak", -4)
            sc.cue(T(0.40), "squeak", -6)
            sc.cue(T(0.40), "thud", -9)
            sc.three_x = xs + 34 + 54
        nf += [(T(0.50 + o), (xs + 34, FY)), (T(0.62 + o), h.P(30, 212)), (T(0.95 + o), h.P(28, 214)),
               (T(1.04 + o), (xs + dl + 34, FY)), (end, (xs + dl + 34, FY))]
        ff += [(T(0.50 + o), (xs - 26, FY)), (T(0.62 + o), h.P(-22, 220)), (T(0.95 + o), h.P(-20, 220)),
               (T(1.06 + o), (xs + dl - 26, FY)), (end, (xs + dl - 26, FY))]
        sc.dust += [(T(1.04 + o), xs + dl + 4)]
        sc.cue(T(1.04 + o), "thud", -8)
        # ball
        segs = [(0, pd, 74, 6)]
        if three:
            segs.append((T(0), 0.30 * S, 84, 18))        # one hard dribble on the jab
        until = T(0.30) if three else T(0)
        drib = Dribble(h, segs, until=until)
        for b in drib.bounces(until):
            sc.cue(b, "bounce", -3)
        tr = T(0.74 + o)
        carry_off = Track([(until, (80 if three else 72, 112)), (T(0.28 + o) + (0.14 * S if three else 0), (50, 72)),
                           (T(0.48 + o), (40, 10)), (T(0.66 + o), (26, -120)), (tr, (40, -165)), (end, (40, -165))], "cr")
        carry = lambda t: _add(h.shoulder(t), carry_off(t))       # noqa: E731
        rel = carry(tr)
        tgt = (RIM[0], RIM[1] - 8)
        flight, tn, bounces = _shot(rel, tr, tgt, (0.84 if three else 0.80) * S)
        sc.ball = Track([(0, drib), (until, drib), (until + 0.24 * S, carry), (tr, carry), (tr, flight), (end, flight)], "ease")
        sc.in_net.append((tn - 0.02, tn + 0.14))
        sc.payoff = tn
        sc.cue(tr, "whoosh", -6)
        sc.cue(tn, "swish", 2)
        sc.cue(tn + 0.08, "crowd", -3)
        for b, s in bounces:
            sc.cue(b, "bounce", -4 - 10 * (1 - s))
        sc.rim_hits.append((tn, 1.0, 0.0))
        sc.rings.append((tn, (RIM[0], RIM[1] + 20)))
        sc.focus = ((xs + RIM[0]) / 2 + 40, 780)
        # hands
        C = lambda dx, dy: (lambda t: _add(carry(t), (dx, dy)))   # noqa: E731
        hn, hf = h.khands["n"], h.khands["f"]
        hn += [(0, drib.hand), (until, drib.hand), (until + 0.24 * S, C(-24, 26)), (tr, C(-20, 28)),
               (T(0.84 + o), h.R(66, -170)), (T(1.45 + o), h.R(62, -166))]
        hf += [(0, h.R(*REST_F)), (until, h.R(-8, 160)), (until + 0.24 * S, C(26, -4)), (T(0.68 + o), C(28, -2)),
               (T(0.84 + o), h.R(30, -110)), (T(1.3 + o), h.R(*REST_F))]
        tp = sc.payoff
        if three:          # arm up, three fingers
            hn += [(tp + 0.15, h.R(34, -188)), (tp + 1.2, h.R(36, -186)), (tp + 1.6, h.R(*REST_N)), (end, h.R(*REST_N))]
        else:              # fist pumps
            hn += [(max(T(1.5), tp + 0.15), h.R(50, -150)), (tp + 0.38, h.R(40, -40)), (tp + 0.6, h.R(46, -130)),
                   (tp + 0.85, h.R(38, -46)), (tp + 1.2, h.R(*REST_N)), (end, h.R(*REST_N))]
        hf += [(end, h.R(*REST_F))]
        h.bobs.append((T(1.6 + o), end, 5, 0.9))

    @staticmethod
    def shoot(sc, T, S, pre, pd, end, D):
        _MOVES._jumper(sc, T, S, pre, pd, end, D, three=False)

    @staticmethod
    def fadeaway(sc, T, S, pre, pd, end, D):
        _MOVES._jumper(sc, T, S, pre, pd, end, D, fade=True)

    @staticmethod
    def three(sc, T, S, pre, pd, end, D):
        _MOVES._jumper(sc, T, S, pre, pd, end, D, three=True)

    # ---------------------------------------------------------- dunk
    @staticmethod
    def dunk(sc, T, S, pre, pd, end, D):
        h = sc.hero = Rig(1)
        RX, RY = RIM
        x0 = 140
        h.xmode = "cr"
        h.kx += [(0, x0), (T(0), x0), (T(0.2), 196), (T(0.6), 380), (T(1.0), 555), (T(1.2), 600), (T(1.52), RX - 95),
                 (T(1.62), RX - 80), (T(1.85), RX - 70), (T(2.0), RX - 80), (T(2.38), RX - 120), (T(2.8), RX - 140),
                 (end, RX - 142)]
        h.ky += [(0, PY + 14), (T(0), PY + 14), (T(0.3), PY + 22), (T(0.95), PY + 24), (T(1.14), PY + 50),
                 (T(1.22), PY - 12), (T(1.38), PY - 175), (T(1.52), PY - 228), (T(1.62), PY - 214), (T(1.8), PY - 208),
                 (T(2.0), PY - 212), (T(2.12), PY - 190), (T(2.38), PY + 2), (T(2.5), PY + 58), (T(2.9), PY + 6),
                 (end, PY + 6)]
        h.bobs += [(0, T(0), 7, pd), (T(0.05), T(0.95), 10, 0.2 * S)]
        h.kl += [(0, 8), (T(0), 8), (T(0.3), 20), (T(0.95), 18), (T(1.15), 10), (T(1.3), 4), (T(1.55), -2),
                 (T(2.0), 2), (T(2.5), 14), (T(2.9), 2), (end, 0)]
        h.finalize_body()
        nf, ff = h.kfeet["n"], h.kfeet["f"]
        # running steps: plant ahead of the pelvis, stay planted, swing to the next plant
        nf += [(0, (x0 + 34, FY)), (T(0.04), (x0 + 34, FY))]
        ff += [(0, (x0 - 26, FY)), (T(0.22), (x0 - 26, FY))]
        for tl, foot in ((0.22, nf), (0.42, ff), (0.62, nf), (0.82, ff), (1.02, nf)):
            p = h.plant(T(tl), 44)
            foot += [(T(tl), p), (T(tl + 0.2 if tl < 1.0 else 1.2), p)]
            sc.cue(T(tl), "squeak" if tl >= 0.8 else "thud", -8 if tl >= 0.8 else -14)
        # last swing of the far foot (the knee drive) and the takeoff off the near foot
        ff += [(T(1.30), h.P(48, 150)), (T(1.62), h.P(8, 222)), (T(1.85), h.P(18, 222)), (T(2.0), h.P(-2, 224)),
               (T(2.25), h.P(-14, 216))]
        nf += [(T(1.34), h.P(-20, 222)), (T(1.62), h.P(-6, 226)), (T(1.85), h.P(10, 226)), (T(2.0), h.P(-8, 226)),
               (T(2.25), h.P(14, 216))]
        pl = h.x(T(2.38))
        nf += [(T(2.38), (pl + 34, FY)), (end, (pl + 34, FY))]
        ff += [(T(2.40), (pl - 26, FY)), (end, (pl - 26, FY))]
        sc.dust.append((T(2.38), pl))
        sc.cue(T(2.38), "thud", -2)
        # ball: dribble while driving, gather, cock it back, slam
        drib = Dribble(h, [(0, pd, 74, 6), (T(0), 0.4 * S, 86, 6)], until=T(0.8))
        for b in drib.bounces(T(0.8)):
            sc.cue(b, "bounce", -3)
        carry_off = Track([(T(0.8), (86, 112)), (T(1.0), (50, 68)), (T(1.18), (40, 20)), (T(1.36), (-10, -150)),
                           (T(1.46), (-24, -170)), (end, (-24, -170))], "cr")
        carry = lambda t: _add(h.shoulder(t), carry_off(t))       # noqa: E731
        tp = T(1.56)
        fall, bounces = _fall(T(1.64), (RX + 4, RY + 84), (-60.0, 650.0))
        sc.ball = Track([(0, drib), (T(0.8), drib), (T(1.0), carry), (T(1.46), carry), (tp, (RX, RY - 20)),
                         (T(1.60), (RX, RY + 40)), (T(1.64), (RX + 4, RY + 84)), (T(1.64), fall), (end, fall)], "ease")
        sc.in_net.append((tp - 0.01, T(1.66)))
        sc.payoff = tp
        sc.cue(T(1.18), "riser", -7)
        sc.cue(tp, "boom", 0)
        sc.cue(tp, "rim", -1)
        sc.cue(tp + 0.12, "crowd", -1)
        for b, s in bounces:
            sc.cue(b, "bounce", -3 - 10 * (1 - s))
        sc.rim_hits.append((tp, 1.0, 1.0))
        sc.rings.append((tp, (RX, RY)))
        sc.shake_t = tp
        sc.focus = (RX - 120, 640)
        C = lambda dx, dy: (lambda t: _add(carry(t), (dx, dy)))   # noqa: E731
        hn, hf = h.khands["n"], h.khands["f"]
        hn += [(0, drib.hand), (T(0.8), drib.hand), (T(1.0), C(-24, 26)), (T(1.36), C(-26, 12)), (T(1.46), C(-30, 8)),
               (tp, (RX - 24, RY - 30)), (T(1.62), (RX - 30, RY - 4)), (T(2.0), (RX - 30, RY - 4)),
               (T(2.2), h.R(40, -150)), (T(2.6), h.R(40, 120)), (T(2.95), h.R(70, -95))]
        hf += [(0, h.R(*REST_F)), (T(0.22), h.R(34, 128)), (T(0.42), h.R(-34, 150)), (T(0.62), h.R(34, 128)),
               (T(0.82), h.R(-10, 150)), (T(1.0), C(26, -4)), (T(1.3), C(20, -10)), (T(1.42), h.R(30, -150)),
               (T(1.58), (RX + 12, RY - 4)), (T(2.0), (RX + 12, RY - 4)), (T(2.2), h.R(-20, -140)),
               (T(2.6), h.R(-10, 150)), (T(2.95), h.R(-58, -95))]
        _flex_pulses(h, T(2.95), end)

    # ---------------------------------------------------------- layup
    @staticmethod
    def layup(sc, T, S, pre, pd, end, D):
        h = sc.hero = Rig(1)
        RX, RY = RIM
        x0 = 160
        h.xmode = "cr"
        h.kx += [(0, x0), (T(0), x0), (T(0.2), 210), (T(0.6), 380), (T(0.9), 540), (T(1.05), 590), (T(1.4), 680),
                 (T(1.6), 700), (T(1.9), 690), (T(2.5), 620), (T(2.9), 600), (end, 598)]
        h.ky += [(0, PY + 14), (T(0), PY + 14), (T(0.3), PY + 22), (T(0.88), PY + 30), (T(0.98), PY + 46),
                 (T(1.06), PY - 10), (T(1.58), PY - 10), (T(1.70), PY + 34), (T(2.0), PY + 6), (end, PY + 6)]
        h.jumps.append((T(1.06), T(1.58), 150))
        h.bobs += [(0, T(0), 7, pd), (T(0.05), T(0.9), 9, 0.2 * S)]
        h.kl += [(0, 8), (T(0), 8), (T(0.4), 18), (T(0.95), 12), (T(1.1), -2), (T(1.4), -4), (T(1.7), 8),
                 (T(2.2), -4), (end, -2)]
        h.finalize_body()
        nf, ff = h.kfeet["n"], h.kfeet["f"]
        nf += [(0, (x0 + 34, FY)), (T(0.05), (x0 + 34, FY))]
        ff += [(0, (x0 - 26, FY)), (T(0.25), (x0 - 26, FY))]
        for tl, foot in ((0.25, nf), (0.45, ff), (0.65, nf), (0.87, ff)):
            p = h.plant(T(tl), 44)
            foot += [(T(tl), p), (T(tl + 0.19), p)]
            sc.cue(T(tl), "thud", -14)
        sc.cue(T(0.87), "squeak", -6)
        nf += [(T(1.18), h.P(46, 140)), (T(1.45), h.P(36, 200))]
        p = h.plant(T(1.58), 34)
        nf += [(T(1.58), p), (T(2.0), p)]
        ff += [(T(1.06), h.plant(T(0.87), 44)), (T(1.25), h.P(-24, 222)), (T(1.55), h.P(-20, 218))]
        p2 = h.plant(T(1.66), -26)
        ff += [(T(1.66), p2), (T(2.2), p2)]
        sc.dust.append((T(1.6), h.x(T(1.6))))
        sc.cue(T(1.6), "thud", -6)
        # backpedal
        for tl, foot, off in ((2.3, nf, 34), (2.55, ff, -26), (2.85, nf, 34), (3.0, ff, -26)):
            p = h.plant(T(tl), off)
            foot += [(T(tl), p), (end, p)] if tl >= 2.85 else [(T(tl), p), (T(tl + 0.2), p)]
        drib = Dribble(h, [(0, pd, 74, 6), (T(0), 0.3 * S, 86, 6)], until=T(0.6))
        for b in drib.bounces(T(0.6)):
            sc.cue(b, "bounce", -3)
        tr = T(1.26)
        carry_off = Track([(T(0.6), (86, 112)), (T(0.82), (50, 70)), (T(1.0), (56, 0)), (tr, (66, -158)),
                           (end, (66, -158))], "cr")
        carry = lambda t: _add(h.shoulder(t), carry_off(t))       # noqa: E731
        flight, tn, bounces = _shot(carry(tr), tr, (RX, RY - 8), 0.44 * S)
        sc.ball = Track([(0, drib), (T(0.6), drib), (T(0.82), carry), (tr, carry), (tr, flight), (end, flight)], "ease")
        sc.in_net.append((tn - 0.02, tn + 0.14))
        sc.payoff = tn
        sc.cue(tn, "swish", 1)
        sc.cue(tn + 0.08, "crowd", -3)
        for b, s in bounces:
            sc.cue(b, "bounce", -4 - 10 * (1 - s))
        sc.rim_hits.append((tn, 0.8, 0.0))
        sc.rings.append((tn, (RX, RY + 20)))
        sc.focus = (RX - 110, 700)
        C = lambda dx, dy: (lambda t: _add(carry(t), (dx, dy)))   # noqa: E731
        hn, hf = h.khands["n"], h.khands["f"]
        hn += [(0, drib.hand), (T(0.6), drib.hand), (T(0.82), C(-20, 28)), (T(1.0), C(-12, 30)), (tr, C(-4, 30)),
               (T(1.38), h.R(72, -172)), (T(1.75), h.R(60, -160)), (T(2.1), h.R(36, -186)), (end, h.R(36, -186))]
        hf += [(0, h.R(*REST_F)), (T(0.25), h.R(-34, 150)), (T(0.45), h.R(34, 128)), (T(0.65), h.R(-30, 150)),
               (T(0.84), C(24, -6)), (T(1.2), h.R(20, 120)), (T(1.8), h.R(*REST_F)), (end, h.R(*REST_F))]
        h.bobs.append((T(2.9), end, 5, 0.9))

    # ---------------------------------------------------------- block
    @staticmethod
    def block(sc, T, S, pre, pd, end, D):
        o = sc.opp = Rig(1)                  # faceless grey shooter
        h = sc.hero = Rig(-1)                # our player, facing left, protecting the rim
        xo, xh = 430, 770
        o.kx += [(0, xo), (T(0.44), xo), (T(0.96), xo + 10), (T(1.05), xo + 4), (T(1.35), xo - 60), (end, xo - 62)]
        o.ky += [(0, PY + 14), (T(0), PY + 14), (T(0.25), PY + 30), (T(0.34), PY + 44), (T(0.44), PY - 6),
                 (T(0.96), PY - 6), (T(1.08), PY + 36), (T(1.4), PY + 10), (end, PY + 12)]
        o.jumps.append((T(0.44), T(0.96), 100))
        o.bobs.append((0, T(0), 7, pd))
        o.kl += [(0, 8), (T(0), 8), (T(0.34), 13), (T(0.46), 1), (T(0.96), -4), (T(1.3), -10), (T(1.7), 10), (end, 12)]
        o.finalize_body()
        drib = Dribble(o, [(0, pd, 74, 6)], until=T(0))
        for b in drib.bounces(T(0)):
            sc.cue(b, "bounce", -3)
        tr = T(0.66)
        carry_off = Track([(T(0), (72, 112)), (T(0.22), (50, 72)), (T(0.42), (40, 10)), (T(0.58), (26, -120)),
                           (tr, (40, -165)), (end, (40, -165))], "cr")
        carry = lambda t: _add(o.shoulder(t), carry_off(t))       # noqa: E731
        shot, _tn, _b = _shot(carry(tr), tr, (RIM[0], RIM[1] - 8), 1.0 * S)
        tc = tr + 0.24 * S
        pc = shot(tc)
        # hero: jump so the swatting hand meets the ball at tc, mid-rise
        air = 0.62 * S
        ta = tc - 0.42 * air
        pel_c = (max(pc[0] + 104, 640), pc[1] + 316)
        hj = max(110.0, min(300.0, (PY - 6 - pel_c[1]) / 0.97))
        h.kx += [(0, xh), (T(0), xh), (ta - 0.25 * S, pel_c[0] + 40), (ta, pel_c[0] + 22), (tc, pel_c[0]),
                 (ta + air, pel_c[0] - 6), (ta + air + 0.5, pel_c[0] + 70), (end, pel_c[0] + 74)]
        h.ky += [(0, PY + 40), (T(0), PY + 40), (ta - 0.12 * S, PY + 52), (ta, PY - 6), (ta + air, PY - 6),
                 (ta + air + 0.12 * S, PY + 40), (ta + air + 0.45 * S, PY + 8), (end, PY + 8)]
        h.jumps.append((ta, ta + air, hj))
        h.bobs.append((0, T(0) + 0.3, 5, 0.6))
        h.kl += [(0, 14), (T(0), 14), (ta - 0.1, 16), (ta + 0.05, 6), (tc, 10), (ta + air, 6),
                 (ta + air + 0.2, 12), (end, -2)]
        h.finalize_body()
        # opponent feet / hands
        onf, off = o.kfeet["n"], o.kfeet["f"]
        onf += [(0, (xo + 34, FY)), (T(0.44), (xo + 34, FY)), (T(0.56), o.P(30, 212)), (T(0.88), o.P(28, 214)),
                (T(0.96), (xo + 44, FY)), (T(1.2), (xo + 44, FY)), (T(1.38), (xo - 26, FY)), (end, (xo - 26, FY))]
        off += [(0, (xo - 26, FY)), (T(0.44), (xo - 26, FY)), (T(0.56), o.P(-22, 220)), (T(0.88), o.P(-20, 220)),
                (T(0.98), (xo - 16, FY)), (T(1.1), (xo - 16, FY)), (T(1.3), (xo - 90, FY)), (end, (xo - 90, FY))]
        C = lambda dx, dy: (lambda t: _add(carry(t), (dx, dy)))   # noqa: E731
        on, of = o.khands["n"], o.khands["f"]
        on += [(0, drib.hand), (T(0), drib.hand), (T(0.24), C(-24, 26)), (tr, C(-20, 28)), (T(0.78), o.R(66, -170)),
               (T(1.1), o.R(60, -150)), (T(1.5), o.R(30, 160)), (end, o.R(28, 165))]
        of += [(0, o.R(*REST_F)), (T(0), o.R(-8, 160)), (T(0.24), C(26, -4)), (T(0.6), C(28, -2)),
               (T(0.78), o.R(30, -110)), (T(1.3), o.R(*REST_F)), (end, o.R(*REST_F))]
        # hero feet: stance, a hard step in, jump, land
        hnf, hff = h.kfeet["n"], h.kfeet["f"]
        hnf += [(0, (xh - 44, FY)), (ta - 0.40 * S, (xh - 44, FY)), (ta - 0.2 * S, h.plant(ta - 0.2 * S, 40)),
                (ta, h.plant(ta - 0.2 * S, 40)), (ta + 0.12 * S, h.P(30, 214)), (ta + air - 0.08 * S, h.P(26, 214))]
        hff += [(0, (xh + 40, FY)), (ta - 0.28 * S, (xh + 40, FY)), (ta - 0.1 * S, h.plant(ta - 0.1 * S, -30)),
                (ta, h.plant(ta - 0.1 * S, -30)), (ta + 0.12 * S, h.P(-22, 220)), (ta + air - 0.08 * S, h.P(-20, 220))]
        lx = h.x(ta + air)
        lx2 = h.x(ta + air + 0.5)
        hnf += [(ta + air, (lx - 40, FY)), (ta + air + 0.3, (lx - 40, FY)), (ta + air + 0.52, (lx2 - 40, FY)),
                (end, (lx2 - 40, FY))]
        hff += [(ta + air + 0.03, (lx + 34, FY)), (ta + air + 0.16, (lx + 34, FY)), (ta + air + 0.4, (lx2 + 34, FY)),
                (end, (lx2 + 34, FY))]
        sc.cue(ta - 0.2 * S, "squeak", -5)
        sc.cue(ta + air, "thud", -4)
        sc.cue(T(0.96), "thud", -9)
        sc.dust += [(ta + air, lx), (T(0.96), xo + 10)]
        hn, hf = h.khands["n"], h.khands["f"]
        swat = (pc[0] + 22, pc[1] + 8)
        hn += [(0, h.R(60, 30)), (T(0), h.R(58, 26)), (ta - 0.05, h.R(50, -60)), (tc - 0.06 * S, h.R(70, -150)),
               (tc, swat), (tc + 0.12 * S, h.R(70, -40)), (ta + air + 0.15, h.R(30, 120))]
        wag0 = ta + air + 0.35
        for i in range(9):
            hn.append((wag0 + i * 0.12, h.R(36 + (14 if i % 2 else -6), -150)))
        hn += [(wag0 + 1.3, h.R(*REST_N)), (end, h.R(*REST_N))]
        hf += [(0, h.R(-30, 40)), (T(0), h.R(-28, 44)), (ta, h.R(-20, 80)), (tc, h.R(-40, -60)),
               (ta + air + 0.2, h.R(-20, 140)), (end, h.R(*REST_F))]
        # ball: dribble -> carry -> shot -> SWAT
        fly, bounces = _fall(tc, pc, (-1150.0, -480.0), vx_decay=0.85)
        sc.ball = Track([(0, drib), (T(0), drib), (T(0.24), carry), (tr, carry), (tr, shot), (tc, shot), (tc, fly),
                         (end, fly)], "ease")
        sc.payoff = tc
        sc.cue(tr, "whoosh", -7)
        sc.cue(tc, "boom", -1)
        sc.cue(tc, "pop", -2)
        sc.cue(tc + 0.08, "crowd", -1)
        sc.cue(tc + 0.25, "ooh", -6)
        sc.rings.append((tc, pc))
        sc.shake_t = tc
        sc.focus = ((pc[0] + pel_c[0]) / 2, pc[1] + 120)

    # ---------------------------------------------------------- crossover (ankle breaker)
    @staticmethod
    def crossover(sc, T, S, pre, pd, end, D):
        h = sc.hero = Rig(1)
        o = sc.opp = Rig(-1)                 # faceless grey defender
        sc.hoop = False
        x0, xd = 330, 640
        pdl = _period(pre, 0.36)
        h.kx += [(0, x0), (T(0), x0), (T(0.14), x0 + 24), (T(0.30), x0 + 18), (T(0.55), x0 - 30), (end, x0 - 32)]
        h.ky += [(0, PY + 34), (T(0), PY + 34), (T(0.14), PY + 44), (T(0.4), PY + 40), (T(0.7), PY + 22),
                 (T(1.2), PY + 10), (end, PY + 10)]
        h.bobs += [(0, T(0), 6, pdl)]
        h.kl += [(0, 14), (T(0), 14), (T(0.14), 22), (T(0.3), 16), (T(0.55), 4), (T(0.9), -4), (end, -2)]
        h.finalize_body()
        o.kx += [(0, xd), (T(0.08), xd), (T(0.26), xd + 22), (T(0.45), xd + 34), (T(0.72), xd + 62), (end, xd + 64)]
        o.ky += [(0, PY + 44), (T(0.08), PY + 44), (T(0.26), PY + 30), (T(0.40), PY + 70), (T(0.60), PY + 150),
                 (T(0.72), G - 62), (T(0.80), G - 54), (end, G - 56)]
        o.bobs.append((0, T(0), 4, pdl * 2))
        o.kl += [(0, 14), (T(0.08), 14), (T(0.26), -6), (T(0.45), -24), (T(0.72), -48), (T(0.9), -30), (end, -32)]
        o.finalize_body()
        # hero feet: jab forward, recover, step back
        nf, ff = h.kfeet["n"], h.kfeet["f"]
        nf += [(0, (x0 + 40, FY)), (T(0.02), (x0 + 40, FY)), (T(0.14), (x0 + 112, FY)), (T(0.30), (x0 + 112, FY)),
               (T(0.50), (x0 + 8, FY)), (end, (x0 + 8, FY))]
        ff += [(0, (x0 - 32, FY)), (T(0.36), (x0 - 32, FY)), (T(0.56), (x0 - 66, FY)), (end, (x0 - 66, FY))]
        sc.cue(T(0.14), "squeak", -3)
        sc.cue(T(0.50), "squeak", -6)
        # defender: feet slide out from under him
        onf, off = o.kfeet["n"], o.kfeet["f"]
        onf += [(0, (xd - 44, FY)), (T(0.30), (xd - 44, FY)), (T(0.62), (xd - 96, FY)), (end, (xd - 96, FY))]
        off += [(0, (xd + 40, FY)), (T(0.34), (xd + 40, FY)), (T(0.66), (xd - 40, FY)), (end, (xd - 40, FY))]
        on, of = o.khands["n"], o.khands["f"]
        on += [(0, o.R(70, 20)), (T(0.1), o.R(68, 24)), (T(0.30), o.R(40, -60)), (T(0.5), o.R(20, -170)),
               (T(0.72), lambda t: (o.pelvis(t)[0] + 70, G - 16)), (end, lambda t: (o.pelvis(t)[0] + 70, G - 16))]
        of += [(0, o.R(-40, 30)), (T(0.1), o.R(-40, 30)), (T(0.32), o.R(-20, -100)), (T(0.5), o.R(-60, -150)),
               (T(0.74), lambda t: (o.pelvis(t)[0] + 104, G - 16)), (end, lambda t: (o.pelvis(t)[0] + 104, G - 16))]
        tp = T(0.72)
        sc.payoff = tp
        sc.cue(tp, "thud", 2)
        sc.cue(tp, "boom", -7)
        sc.cue(T(0.45), "ooh", -2)
        sc.cue(tp + 0.1, "crowd", -2)
        sc.dust.append((tp, xd + 62))
        sc.shake_t = tp
        sc.focus = (xd - 40, 980)
        # ball: low dribbles, hard jab dribble, the crossover (switches to the far hand), keep dribbling
        dn = Dribble(h, [(0, pdl, 80, 40), (T(0), 0.28 * S, 86, 46)], until=T(0.28))
        dc = Dribble(h, [(T(0.28), 0.32 * S, 52, 40), (T(0.60), 0.5 * S, 50, 34)])
        for b in dn.bounces(T(0.28)) + dc.bounces(end):
            sc.cue(b, "bounce", -3)
        x_ball = Track([(T(0.28), 86), (T(0.44), 52)], "ease")

        def cross(t):
            bx, by = dc(t)
            return (h.pelvis(t)[0] + x_ball(t), by)
        sc.ball = Track([(0, dn), (T(0.28), dn), (T(0.28), cross), (T(0.6), cross), (T(0.6), dc), (end, dc)], "ease")
        sc.ball_back.append((T(0.44), end))
        hn, hf = h.khands["n"], h.khands["f"]
        hn += [(0, dn.hand), (T(0.28), dn.hand), (T(0.42), h.R(60, 110)), (T(0.62), h.R(40, 150)),
               (T(0.95), h.R(96, 40)), (T(1.5), h.R(94, 44)), (T(1.8), h.R(*REST_N)), (end, h.R(*REST_N))]
        hf += [(0, h.R(-20, 150)), (T(0.30), h.R(10, 150)), (T(0.44), dc.hand), (end, dc.hand)]
        h.finalize_limbs()
        o.finalize_limbs()

    # ---------------------------------------------------------- celebrate
    @staticmethod
    def celebrate(sc, T, S, pre, pd, end, D):
        h = sc.hero = Rig(1)
        sc.hoop = False
        sc.confetti = True
        x0 = 470
        h.kx += [(0, x0), (end, x0)]
        h.ky += [(0, PY + 6), (T(0.0), PY + 6), (T(0.12), PY + 42), (T(0.2), PY - 8), (T(0.62), PY - 8),
                 (T(0.74), PY + 36), (T(0.95), PY + 6), (end, PY + 6)]
        h.jumps.append((T(0.2), T(0.62), 110))
        h.kl += [(0, 4), (T(0.12), 12), (T(0.3), -6), (T(0.74), 8), (T(0.95), -6), (end, -6)]
        h.finalize_body()
        h.kfeet["n"] += [(0, (x0 + 34, FY)), (T(0.2), (x0 + 34, FY)), (T(0.32), h.P(28, 214)), (T(0.55), h.P(30, 212)),
                         (T(0.62), (x0 + 34, FY)), (end, (x0 + 34, FY))]
        h.kfeet["f"] += [(0, (x0 - 26, FY)), (T(0.2), (x0 - 26, FY)), (T(0.32), h.P(-22, 220)),
                         (T(0.55), h.P(-20, 220)), (T(0.63), (x0 - 26, FY)), (end, (x0 - 26, FY))]
        h.khands["n"] += [(0, h.R(*REST_N)), (T(0.12), h.R(40, 120)), (T(0.32), h.R(30, -182)),
                          (T(0.6), h.R(36, -178)), (T(0.85), h.R(72, -96))]
        h.khands["f"] += [(0, h.R(*REST_F)), (T(0.12), h.R(-30, 130)), (T(0.32), h.R(-24, -182)),
                          (T(0.6), h.R(-28, -176)), (T(0.85), h.R(-60, -96))]
        _flex_pulses(h, T(0.85), end)
        sc.payoff = T(0.25)
        sc.cue(0.1, "airhorn", -6)
        sc.cue(0.15, "crowd", 0)
        sc.cue(T(0.62), "thud", -6)
        sc.dust.append((T(0.62), x0))
        sc.focus = (x0, 860)


def _flex_pulses(h, t0, end, per=0.42):
    """Hold a double flex and pump it on a beat."""
    t, i = t0, 0
    h.bobs.append((t0, end, 9, per))
    while t < end:
        t += per / 2
        i += 1
        lift = -14 if i % 2 else 0
        h.khands["n"].append((t, h.R(72, -96 + lift)))
        h.khands["f"].append((t, h.R(-60, -96 + lift)))


# ------------------------------------------------------------------ drawing
LOOK_OPP = dict(near=(150, 155, 168), far=(108, 113, 126), jersey=(72, 76, 90), trim=(112, 117, 132),
                shorts=(58, 61, 73), shoe=(30, 30, 36))


def _look(team):
    prim, sec = team
    return dict(near=(246, 247, 252), far=(186, 191, 206), jersey=prim, trim=sec, shorts=sec, shoe=(26, 26, 32))


def _S(p):
    return (p[0] * SS, (p[1] - Y0) * SS)


def _limb(d, pts, col, w, shade=True):
    pts = [_S(p) for p in pts]
    for c, ww in ((OUTLINE, w + 8), (col, w)):
        d.line(pts, fill=c, width=ww, joint="curve")
        for x, y in pts:
            r = ww / 2
            d.ellipse([x - r, y - r, x + r, y + r], fill=c)
    if shade and w > 12:                     # rounded "tube" look: a soft highlight along the lit side
        hi = tuple(int(v + (255 - v) * 0.55) for v in col[:3])
        lo = tuple(int(v * 0.72) for v in col[:3])
        off = w * 0.22
        d.line([(x + off, y + off) for x, y in pts], fill=lo, width=max(2, int(w * 0.3)), joint="curve")
        d.line([(x - off, y - off) for x, y in pts], fill=hi, width=max(2, int(w * 0.22)), joint="curve")


def _shoe(d, knee, foot, f, col):
    sx, sy = foot[0] - knee[0], foot[1] - knee[1]
    n = math.hypot(sx, sy) or 1
    sx, sy = sx / n, sy / n
    fx, fy = sy * f, -sx * f                       # forward along the sole
    a = (foot[0] - fx * 16 + sx * 6, foot[1] - fy * 16 + sy * 6)
    b = (foot[0] + fx * 34 + sx * 8, foot[1] + fy * 34 + sy * 8)
    _limb(d, [a, b], col, 24 * SS)


def _torso(d, J, look, f):
    (hx, hy), (sx, sy), (ux, uy) = J["hip"], J["sh"], J["up"]
    px, py = -uy, ux                               # perpendicular
    poly = [(sx + px * 44, sy + py * 44), (sx - px * 44, sy - py * 44), (hx - px * 36, hy - py * 36),
            (hx + px * 36, hy + py * 36)]
    ps = [_S(p) for p in poly]
    d.polygon(ps, fill=look["jersey"], outline=OUTLINE, width=6)
    c = _S((sx, sy))
    d.ellipse([c[0] - 44 * SS, c[1] - 30 * SS, c[0] + 44 * SS, c[1] + 30 * SS], fill=look["jersey"])
    # trim: neckline and side panel
    d.line([_S((sx + px * 28 * f, sy + py * 28 * f)), _S((hx + px * 24 * f, hy + py * 24 * f))],
           fill=look["trim"], width=9 * SS)
    nk = _S(J["neck"])
    d.ellipse([nk[0] - 20 * SS, nk[1] - 14 * SS, nk[0] + 20 * SS, nk[1] + 14 * SS], fill=look["trim"])


def _shorts(d, J, look):
    for s in ("f", "n"):
        hip, kn = J["hip"], J[s + "knee"]
        mid = (hip[0] + (kn[0] - hip[0]) * 0.55, hip[1] + (kn[1] - hip[1]) * 0.55)
        _limb(d, [hip, mid], look["shorts"], 50 * SS)


BLUE = (96, 196, 255)


def _ghost(d, pts, w=5):
    pts = [_S(p) for p in pts]
    d.line(pts, fill=BLUE, width=w * SS, joint="curve")
    for x, y in pts:
        r = w * SS
        d.ellipse([x - r, y - r, x + r, y + r], outline=BLUE, width=2 * SS)


def _figure(layer, J, look, f, head, tilt, head_off, parts=None):
    """parts (build mode): {"arms"|"legs"|"torso"|"head": ("solid"|"ghost", (dx, dy))}. Ghost parts are drawn as
    blueprint wireframe; an offset slides a part in from off its socket."""
    parts = parts or {}

    def mode(p):
        return parts.get(p, ("solid", (0, 0)))

    def mv(p, pts):
        dx, dy = mode(p)[1]
        return [(x + dx, y + dy) for x, y in pts]

    d = ImageDraw.Draw(layer)
    arms = {s: mv("arms", [J["sh"], J[s + "el"], J[s + "hand"]]) for s in "fn"}
    legs = {s: mv("legs", [J["hip"], J[s + "knee"], J[s + "foot"]]) for s in "fn"}
    if mode("arms")[0] == "ghost":
        _ghost(d, arms["f"])
    else:
        _limb(d, arms["f"], look["far"], 19 * SS)
    for s, col, w in (("f", "far", 21), ("n", "near", 22)):
        if mode("legs")[0] == "ghost":
            _ghost(d, legs[s])
        else:
            _limb(d, legs[s], look[col], w * SS)
            _shoe(d, legs[s][1], legs[s][2], f, look["shoe"])
    if mode("torso")[0] == "ghost":
        (hx, hy), (sx, sy) = J["hip"], J["sh"]
        ux, uy = J["up"]
        px, py = -uy, ux
        poly = [(sx + px * 44, sy + py * 44), (sx - px * 44, sy - py * 44), (hx - px * 36, hy - py * 36),
                (hx + px * 36, hy + py * 36)]
        d.polygon([_S(q) for q in poly], outline=BLUE, width=4 * SS)
    else:
        dx, dy = mode("torso")[1]
        JT = dict(J)
        for k in ("hip", "sh", "neck", "fknee", "nknee"):
            JT[k] = (J[k][0] + dx, J[k][1] + dy)
        if mode("legs")[0] != "ghost":
            _shorts(d, JT, look)
        _torso(d, JT, look, f)
    if mode("arms")[0] == "ghost":
        _ghost(d, arms["n"])
    else:
        _limb(d, arms["n"], look["near"], 20 * SS)
        for s in ("f", "n"):
            x, y = _S(arms[s][2])
            r = 14 * SS
            d.ellipse([x - r, y - r, x + r, y + r], fill=look["near" if s == "n" else "far"], outline=OUTLINE, width=6)
    ux, uy = J["up"]
    c = (J["neck"][0] + ux * HEAD * 0.44 + head_off[0], J["neck"][1] + uy * HEAD * 0.44 + head_off[1])
    if mode("head")[0] == "ghost":           # blueprint hologram of the player's real face
        holo = _hologram(head)
        cx, cy = _S(c)
        layer.alpha_composite(holo, (int(cx - holo.width / 2), int(cy - holo.height / 2)))
        return
    dx, dy = mode("head")[1]
    rot = head.rotate(tilt, resample=Image.BICUBIC)
    cx, cy = _S((c[0] + dx, c[1] + dy))
    layer.alpha_composite(rot, (int(cx - rot.width / 2), int(cy - rot.height / 2)))


def _ball_sprite():
    r = BALL_R * SS
    sz = 2 * r + 12
    im = Image.new("RGBA", (sz, sz), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    c = sz / 2
    d.ellipse([c - r, c - r, c + r, c + r], fill=(232, 112, 34), outline=(45, 22, 10), width=7)
    seam = (45, 22, 10)
    d.line([(c, c - r), (c, c + r)], fill=seam, width=5)
    d.line([(c - r, c), (c + r, c)], fill=seam, width=5)
    d.arc([c - r * 1.55, c - r, c + r * 0.45, c + r], -62, 62, fill=seam, width=5)
    d.arc([c - r * 0.45, c - r, c + r * 1.55, c + r], 118, 242, fill=seam, width=5)
    return im


def _shade_sprite():
    r = BALL_R * SS
    sz = 2 * r + 12
    im = Image.new("RGBA", (sz, sz), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    c = sz / 2
    d.ellipse([c - r * 0.62, c - r * 0.72, c - r * 0.05, c - r * 0.25], fill=(255, 220, 180, 70))
    return im


def _hoop_back(d):
    rx, ry = RIM
    S_ = _S
    d.rectangle([*S_((rx + 140, ry - 20)), *S_((rx + 158, G))], fill=(104, 110, 126))            # pole
    d.rectangle([*S_((rx + 84, ry - 20)), *S_((rx + 150, ry - 6))], fill=(136, 142, 158))       # arm
    d.rectangle([*S_((rx + 128, G - 70)), *S_((rx + 170, G))], fill=(70, 74, 90))                # base pad
    d.rectangle([*S_((rx + 70, ry - 120)), *S_((rx + 84, ry + 30))], fill=(226, 231, 241))       # backboard
    d.rectangle([*S_((rx + 66, ry - 78)), *S_((rx + 70, ry - 38))], fill=(225, 60, 60))          # target mark


def _hoop_front(d, bend, wiggle):
    rx, ry = RIM
    y = ry + bend
    top = [(rx - 62 + i * 124 / 6, y) for i in range(7)]
    bot = [(rx - 38 + i * 76 / 6 + math.sin(wiggle * 9 + i) * 10 * wiggle, y + 96 + 6 * wiggle) for i in range(7)]
    net = (238, 240, 245)
    for a, b in zip(top, bot):
        d.line([_S(a), _S(b)], fill=net, width=3 * SS)
    for k in (0.33, 0.66):
        d.line([_S(_mix(top[i], bot[i], k)) for i in range(7)], fill=net, width=2 * SS)
    d.line([_S((rx + 62, y)), _S((rx + 70, ry - 2))], fill=(240, 90, 30), width=7 * SS)          # rim bracket
    d.ellipse([*_S((rx - 66, y - 12)), *_S((rx + 66, y + 12))], outline=(240, 90, 30), width=8 * SS)


def _grey_head(size):
    pad = 60
    im = Image.new("RGBA", (size + 2 * pad, size + 2 * pad), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse([pad, pad, pad + size, pad + size], fill=(96, 100, 114), outline=(60, 63, 75), width=12)
    return im


class _Bobble:
    """Spring-driven head: lags the neck's acceleration and wobbles back."""

    def __init__(self):
        self.o, self.v, self.hist = [0.0, 0.0], [0.0, 0.0], []

    def step(self, neck):
        self.hist = (self.hist + [neck])[-3:]
        acc = (0.0, 0.0)
        if len(self.hist) == 3:
            a, b, c = self.hist
            acc = (c[0] - 2 * b[0] + a[0], c[1] - 2 * b[1] + a[1])
        for i in (0, 1):
            self.v[i] = self.v[i] * 0.82 - self.o[i] * 0.20 - acc[i] * 1.1
            self.o[i] = max(-34.0, min(34.0, self.o[i] + self.v[i]))
        return max(-20.0, min(20.0, -self.o[0] * 0.7)), (self.o[0] * 0.5, self.o[1] * 0.5)


FLY_T, SNAP_T = 0.2, 1.05
FLY_FROM = {"arms": (-760, -260), "legs": (0, 620), "torso": (760, -80), "head": (0, -900)}
PARTS = ("legs", "torso", "arms", "head")


def _build_parts(bspec, t):
    if not bspec:
        return None
    done = set(bspec.get("installed", []))
    out = {}
    for p in PARTS:
        if p == bspec["part"]:
            if t < FLY_T:
                out[p] = ("ghost", (0, 0))
            elif t < SNAP_T:
                k = (t - FLY_T) / (SNAP_T - FLY_T)
                k = k * k * k                                   # accelerate into the socket
                fx, fy = FLY_FROM[p]
                out[p] = ("solid", (fx * (1 - k), fy * (1 - k)))
            else:
                b = max(0.0, 1 - (t - SNAP_T) / 0.25)           # tiny settle bounce
                out[p] = ("solid", (0, -10 * b * math.sin((t - SNAP_T) * 40)))
        else:
            out[p] = ("solid", (0, 0)) if p in done else ("ghost", (0, 0))
    return out


def _blueprint_grid():
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for x in range(0, W, 60):
        d.line([(x, 0), (x, H)], fill=(96, 196, 255, 34 if x % 240 else 60), width=2)
    for y in range(0, H, 60):
        d.line([(0, y), (W, y)], fill=(96, 196, 255, 34 if y % 240 else 60), width=2)
    return im


def _build_ui(d, b, t, tp):
    """Step pill, part name sliding in, stat line on the snap, TEST PASSED stamp on the payoff."""
    k = ease(min(1.0, t / 0.35))
    pill = f"STEP {b['step']} / {b['total']}" if b.get("step") else "BUILD COMPLETE"
    pf = font("DejaVuSans-Bold.ttf", 38)
    tw = d.textlength(pill, font=pf)
    d.rounded_rectangle([W / 2 - tw / 2 - 28, 128, W / 2 + tw / 2 + 28, 192], radius=32, fill=BLUE)
    d.text((W / 2, 160), pill, font=pf, anchor="mm", fill=(8, 16, 30))
    x = W / 2 - 400 * (1 - k)
    d.text((x, 262), b["label"].upper(), font=font("Anton-Regular.ttf", 104), anchor="mm", fill=TEXT,
           stroke_width=5, stroke_fill=(0, 0, 0))
    if t >= SNAP_T:
        ks = ease(min(1.0, (t - SNAP_T) / 0.25))
        sf = font("DejaVuSans-Bold.ttf", int(30 + 14 * ks))
        d.text((W / 2, 352), b["stat"], font=sf, anchor="mm", fill=GOLD, stroke_width=3, stroke_fill=(0, 0, 0))
    if t >= tp and b.get("step"):
        ks = ease(min(1.0, (t - tp) / 0.2))
        sz = int(80 - 26 * ks)
        d.text((150, 440), "TEST PASSED", font=font("Anton-Regular.ttf", sz), anchor="lm",
               fill=(90, 230, 130), stroke_width=4, stroke_fill=(0, 0, 0))


_HOLO = {}


def _hologram(head):
    """Blue-tinted, scan-lined, see-through copy of the face disc (the part not yet 'installed')."""
    key = id(head)
    if key not in _HOLO:
        from PIL import ImageOps
        g = ImageOps.grayscale(head.convert("RGB"))
        tint = ImageOps.colorize(g, black=(4, 22, 48), white=(150, 225, 255)).convert("RGBA")
        a = head.getchannel("A").point(lambda v: int(v * 0.78))
        tint.putalpha(a)
        d = ImageDraw.Draw(tint)
        for y in range(0, tint.height, 6 * SS // 2 + 2):
            d.line([(0, y), (tint.width, y)], fill=(4, 22, 48, 90), width=2)
        _HOLO[key] = tint
    return _HOLO[key]


def _arena():
    """Static arena backdrop for the actor band: spotlight cones and a dim crowd behind the court."""
    import random as _r
    rnd = _r.Random(11)
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for cx in (220, 540, 860):                                   # spotlight cones from the roof
        for i in range(14):
            a = int(10 - i * 0.6)
            if a <= 0:
                break
            spread = 60 + i * 26
            d.polygon([(cx - 18, Y0), (cx + 18, Y0), (cx + spread, G), (cx - spread, G)], fill=(255, 236, 200, a))
    for row in range(5):                                         # crowd silhouettes
        y = 1020 + row * 44
        for x in range(-20, W + 20, 26):
            xx = x + rnd.randint(-6, 6) + (13 if row % 2 else 0)
            r = rnd.randint(11, 15)
            v = 26 + row * 5 + rnd.randint(-6, 6)
            d.ellipse([xx - r, y - r, xx + r, y + r], fill=(v, v + 2, v + 10, 255))
            d.rectangle([xx - r - 2, y + r - 4, xx + r + 2, y + 44], fill=(v, v + 2, v + 10, 255))
    grad = Image.new("L", (1, H), 0)                             # crowd fades into the dark above
    for y in range(H):
        grad.putpixel((0, y), 0 if y < 990 else min(150, int((y - 990) * 1.4)))
    a = im.getchannel("A")
    from PIL import ImageChops
    crowd_mask = grad.resize((W, H))
    base = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    base.alpha_composite(im)
    alpha = ImageChops.multiply(a, crowd_mask.point(lambda v: 255 if v == 0 else v))
    base.putalpha(alpha)
    return base


def _floor(frame):
    """Glossy hardwood: warm planks below the floor line plus a faint mirror reflection of the action."""
    band = 1310 - G
    ref = frame.crop((0, G - band, W, G)).transpose(Image.FLIP_TOP_BOTTOM)
    wood = Image.new("RGBA", (W, band), (92, 60, 36, 255))
    d = ImageDraw.Draw(wood)
    for i in range(-30, 31):                                      # planks converging to a vanishing point
        x0 = W / 2 + i * 34
        x1 = W / 2 + i * 70
        d.line([(x0, 0), (x1, band)], fill=(78, 50, 30, 255), width=2)
    d.line([(0, 0), (W, 0)], fill=(232, 214, 186, 255), width=3)
    ref.putalpha(70)
    wood.alpha_composite(ref)
    shade = Image.new("RGBA", (W, band), (0, 0, 0, 0))
    sd = ImageDraw.Draw(shade)
    for y in range(band):
        sd.line([(0, y), (W, y)], fill=(6, 8, 14, int(40 + 200 * y / band)))
    wood.alpha_composite(shade)
    frame.alpha_composite(wood, (0, G))


def render_stickman(spec: dict, duration: float, out: Path, fps: int = 30) -> Path:
    """spec: action (see ACTIONS), player, team, photo, text (payoff caption), kicker (small label at the top)."""
    action = spec.get("action", "shoot")
    if action not in ACTIONS:
        action = "shoot"
    team = team_colors(spec.get("team", ""))
    nframes = max(2, int(duration * fps))
    bspec = spec.get("build")
    sc = build(action, duration, min_pre=1.35 if bspec else 0.0)
    for r in (sc.hero, sc.opp):
        if r is not None and not hasattr(r, "feet"):
            r.finalize_limbs()
    base = _bg(seed=23)
    ring = team[1] if sum(team[1]) > 220 else (team[0] if sum(team[0]) > 220 else GOLD)
    if spec.get("photo"):
        head = _photo_disc(spec["photo"], HEAD * SS, ring)
    else:                         # no licensed photo -> initials head
        head = Image.new("RGBA", (HEAD * SS + 120, HEAD * SS + 120), (0, 0, 0, 0))
        dd = ImageDraw.Draw(head)
        dd.ellipse([60, 60, 60 + HEAD * SS, 60 + HEAD * SS], fill=team[0], outline=team[1], width=16)
        ini = "".join(w[0] for w in spec.get("player", "?").split()[:2]).upper()
        dd.text((60 + HEAD * SS / 2, 60 + HEAD * SS / 2), ini, font=font("Anton-Regular.ttf", 160), anchor="mm",
                fill=TEXT)
    opp_head = _grey_head(int(HEAD * 0.82) * SS)
    look, bob, obob = _look(team), _Bobble(), _Bobble()
    ball_img, ball_shade = _ball_sprite(), _shade_sprite()
    ghosts = []
    for k in range(4):
        r = int(BALL_R * SS * (0.55 + 0.12 * k))
        g = Image.new("RGBA", (2 * r + 2, 2 * r + 2), (0, 0, 0, 0))
        ImageDraw.Draw(g).ellipse([1, 1, 2 * r, 2 * r], fill=(255, 176, 96, 30 + 22 * k))
        ghosts.append(g)
    rnd = random.Random(5)
    confetti = [(rnd.uniform(60, W - 60), rnd.uniform(-700, -40), rnd.uniform(-60, 60), rnd.uniform(0, 6),
                 rnd.choice([GOLD, team[0], team[1], (255, 255, 255)])) for _ in range(110)] if sc.confetti else []
    tp = sc.payoff
    cam = Track([(0.0, (W / 2, 960.0, 1.03)), (max(0.01, tp - 0.6), (W / 2, 940.0, 1.045)),
                 (tp, (sc.focus[0], sc.focus[1], 1.10)), (tp + 0.4, (sc.focus[0], sc.focus[1] + 40, 1.075)),
                 (duration + 1, ((sc.focus[0] + W / 2) / 2, sc.focus[1] + 60, 1.07))], "cr")
    trail = []
    grid = _blueprint_grid() if bspec else None
    arena = _arena()
    if bspec:
        snap_xy = {"arms": (0, -120), "legs": (0, 120), "torso": (0, -60), "head": (0, -250)}[bspec["part"]]
        hp = sc.hero.pelvis(SNAP_T)
        sc.rings.append((SNAP_T, (hp[0] + snap_xy[0], hp[1] + snap_xy[1])))
        sc.cue(FLY_T, "whoosh", -6)
        sc.cue(SNAP_T, "pop", 0)
        sc.cue(SNAP_T, "thud", -6)
        sc.cue(SNAP_T + 0.12, "ding", -8)
        if bspec.get("part") == "head":
            sc.cue(SNAP_T + 0.1, "crowd", -4)
    pipe = FramePipe(out, W, H, fps)
    try:
        for fi in range(nframes):
            t = fi / fps
            layer = Image.new("RGBA", (W * SS, (Y1 - Y0) * SS), (0, 0, 0, 0))
            d = ImageDraw.Draw(layer, "RGBA")
            # floor
            if sc.three_x:
                d.line([_S((sc.three_x - 16, G + 34)), _S((sc.three_x + 10, G - 2))], fill=(205, 208, 218, 255),
                       width=5 * SS)
            JH = sc.hero.joints(t)
            JO = sc.opp.joints(t) if sc.opp else None
            ball = sc.ball(t) if sc.ball else None
            # contact shadows
            for J in [j for j in (JO, JH) if j]:
                hx, hy = J["hip"]
                lift = max(0.0, (PY + 10) - hy)
                w = max(50.0, 112 - lift * 0.3)
                d.ellipse([*_S((hx - w, G - 12)), *_S((hx + w, G + 14))], fill=(0, 0, 0, int(120 - min(70, lift * 0.25))))
            if ball:
                lift = max(0.0, G - ball[1])
                w = max(14.0, 40 - lift * 0.04)
                d.ellipse([*_S((ball[0] - w, G - 7)), *_S((ball[0] + w, G + 8))], fill=(0, 0, 0, int(110 - min(80, lift * 0.1))))
            if sc.hoop:
                _hoop_back(d)
            in_net = any(a <= t <= b for a, b in sc.in_net)
            behind = any(a <= t <= b for a, b in sc.ball_back)
            spin = t * 7 + (ball[0] / 40 if ball else 0)

            def draw_ball():
                if not ball:
                    return
                for k, (bx, by) in enumerate(trail[:-1]):          # motion trail
                    gs = ghosts[k]
                    gx, gy = _S((bx, by))
                    layer.alpha_composite(gs, (int(gx - gs.width / 2), int(gy - gs.height / 2)))
                im = ball_img.rotate(-math.degrees(spin), resample=Image.BICUBIC)
                cx, cy = _S(ball)
                layer.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))
                layer.alpha_composite(ball_shade, (int(cx - ball_shade.width / 2), int(cy - ball_shade.height / 2)))

            if behind:
                draw_ball()
            if JO:
                tilt, off = obob.step(JO["neck"])
                _figure(layer, JO, LOOK_OPP, sc.opp.f, opp_head, tilt, off)
            # speed lines on a fast drive
            hx_now, hx_prev = sc.hero.pelvis(t)[0], sc.hero.pelvis(max(0, t - 1 / fps))[0]
            if abs(hx_now - hx_prev) > 7 and JH["hip"][1] > PY - 40:
                for i in range(5):
                    yy = JH["sh"][1] + i * 44 - 40
                    x1 = JH["hip"][0] - 70 * sc.hero.f
                    d.line([_S((x1 - (150 + i * 20) * sc.hero.f, yy)), _S((x1, yy))], fill=(96, 101, 118, 255),
                           width=4 * SS)
            tilt, off = bob.step(JH["neck"])
            _figure(layer, JH, look, sc.hero.f, head, tilt, off, parts=_build_parts(bspec, t))
            d = ImageDraw.Draw(layer, "RGBA")
            if not behind and not in_net:
                draw_ball()
            bend = wiggle = 0.0
            for te, s, b in sc.rim_hits:
                if t >= te:
                    k = t - te
                    wiggle += s * math.exp(-k * 4.5)
                    bend += b * 24 * math.exp(-k * 11) * math.cos(k * 48)
            if in_net and ball:
                draw_ball()
            if sc.hoop:
                _hoop_front(d, bend, wiggle)
            fx = Image.new("RGBA", layer.size, (0, 0, 0, 0))
            d = ImageDraw.Draw(fx)
            for te, (rx, ry) in sc.rings:                            # impact rings
                k = (t - te) / 0.32
                if 0 <= k <= 1:
                    r = 50 + 190 * ease(k)
                    d.ellipse([*_S((rx - r, ry - r)), *_S((rx + r, ry + r))], outline=GOLD + (int(255 * (1 - k)),),
                              width=8 * SS)
            for te, x in sc.dust:                                    # dust puffs
                k = (t - te) / 0.45
                if 0 <= k <= 1:
                    for j in (-1, 1):
                        for m in range(3):
                            r = 16 + 40 * k + m * 6
                            cx = x + j * (40 + 120 * ease(k) + m * 22)
                            d.ellipse([*_S((cx - r, G - r * 0.6)), *_S((cx + r, G + r * 0.3))],
                                      fill=(220, 220, 230, int(90 * (1 - k))))
            layer.alpha_composite(fx)
            d = ImageDraw.Draw(layer)
            for i, (cx, cy, vx, ph, col) in enumerate(confetti):
                yy = cy + t * 540 + math.sin(t * 4 + i) * 20
                xx = cx + vx * t + math.sin(t * 3 + i) * 16
                if Y0 < yy < G:
                    wv = abs(math.sin(t * 6 + ph)) * 14 + 3
                    d.rectangle([*_S((xx, yy)), *_S((xx + wv, yy + 7))], fill=col)
            if ball and trail and math.hypot(ball[0] - trail[-1][0], ball[1] - trail[-1][1]) > 30:
                trail = (trail + [ball])[-4:]
            else:
                trail = [ball] if ball else []
            small = layer.resize((W, Y1 - Y0), Image.LANCZOS)
            frame = _bgf(base, fi).convert("RGBA")
            frame.alpha_composite(arena)
            if bspec:
                frame.alpha_composite(grid)
            frame.alpha_composite(small, (0, Y0))
            _floor(frame)
            # camera: gentle push-in, punch on the payoff, shake on impacts
            cx, cy, z = cam(t)
            cw, ch = W / z, H / z
            sx = sy = 0.0
            if sc.shake_t is not None and 0 <= t - sc.shake_t < 0.3:
                amp = 16 * (1 - (t - sc.shake_t) / 0.3)
                sx, sy = rnd.uniform(-amp, amp), rnd.uniform(-amp, amp)
            left = max(0.0, min(W - cw, cx - cw / 2 + sx))
            top = max(0.0, min(H - ch, cy - ch / 2 + sy))
            frame = frame.transform((W, H), Image.EXTENT, (left, top, left + cw, top + ch), Image.BICUBIC)
            d = ImageDraw.Draw(frame)
            if spec.get("kicker"):
                kf = font("DejaVuSans-Bold.ttf", 40)
                tw = d.textlength(spec["kicker"].upper(), font=kf)
                d.rounded_rectangle([W / 2 - tw / 2 - 30, 130, W / 2 + tw / 2 + 30, 198], radius=34, fill=GOLD)
                d.text((W / 2, 164), spec["kicker"].upper(), font=kf, anchor="mm", fill=(12, 12, 20))
            if bspec:
                _build_ui(d, bspec, t, tp)
            if spec.get("text") and t >= tp and not bspec:
                k = min(1.0, (t - tp) / 0.18)
                sz = int(160 + (112 - 160) * ease(k))
                d.text((W / 2, 280), spec["text"].upper(), font=font("Anton-Regular.ttf", sz), anchor="mm",
                       fill=GOLD, stroke_width=6, stroke_fill=(0, 0, 0))
            pipe.write(frame.convert("RGB"))
    finally:
        pipe.close()
    ev = [e for e in sc.events if e["t"] < duration - 0.05]
    out.with_suffix(".sfx.json").write_text(json.dumps(sorted(ev, key=lambda e: e["t"])))
    return out
