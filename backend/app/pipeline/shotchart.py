"""Bird's-eye shot chart: a top-down half court with the player's shooting zones (by distance from the rim)
coloured by FG%, each labelled with FG% and share of attempts. Zones ripple out from the rim, labels pop in,
the highlighted zone pulses.

Data-linked: every number comes from a Z# "shooting" source (Basketball-Reference shooting-by-distance table),
never from the script. No per-shot dots are drawn unless real shot coordinates are supplied (spec["shots"]),
so the chart never implies shot locations that weren't measured.
"""
from __future__ import annotations

import math
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

from .charts import GOLD, MUTED, TEXT, W, H, _bg, _bgf, _footer, _header
from .procedural import FramePipe, ease, font

K = 18.0                              # px per foot
CX = W / 2
TOP = 380                             # baseline y
HOOP_Y = TOP + 5.25 * K
ZONES = ["0-3", "3-10", "10-16", "16-3P", "3P"]
ZONE_NAME = {"0-3": "AT THE RIM", "3-10": "3–10 FT", "10-16": "10–16 FT", "16-3P": "LONG TWO", "3P": "THREES"}
# label pill centre (px) and the point (ft from the rim: x right, y away from the baseline) its leader points to
PILLS = {"0-3": ((170, 520), (-1.8, 1.2)), "3-10": ((910, 560), (5.0, 4.0)), "10-16": ((170, 770), (-9.0, 9.5)),
         "16-3P": ((910, 850), (14.0, 13.0)), "3P": ((540, 1050), None)}
RING_FT = [0, 3, 10, 16, 23.75, 31]


def _px(fx, fy):
    return (CX + fx * K, HOOP_Y + fy * K)


def _fg_color(fg):
    stops = [(0.30, (58, 112, 236)), (0.45, (246, 182, 44)), (0.62, (236, 62, 52))]
    if fg <= stops[0][0]:
        return stops[0][1]
    for (a, ca), (b, cb) in zip(stops, stops[1:]):
        if fg <= b:
            k = (fg - a) / (b - a)
            return tuple(int(ca[i] + (cb[i] - ca[i]) * k) for i in range(3))
    return stops[-1][1]


def _zone_map():
    ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
    fx, fy = (xs - CX) / K, (ys - HOOP_Y) / K
    dist = np.hypot(fx, fy)
    court = (fy >= -5.25) & (np.abs(fx) <= 25) & (fy <= 41.75)
    inside3 = ((np.abs(fx) <= 22) & (fy <= 8.95)) | (dist <= 23.75)
    z = np.full((H, W), -1, np.int8)
    z[court & (dist >= 0)] = 4
    z[court & inside3] = 3
    z[court & (dist < 16)] = 2
    z[court & (dist < 10)] = 1
    z[court & (dist < 3)] = 0
    z[court & ~inside3 & (dist >= 31)] = -1
    return z, dist


def _court_lines():
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    c, w = (236, 240, 248, 175), 4

    def box(x0, y0, x1, y1):
        d.rectangle([*_px(x0, y0), *_px(x1, y1)], outline=c, width=w)

    def arc(cx_, cy_, r, a0, a1):
        x, y = _px(cx_, cy_)
        d.arc([x - r * K, y - r * K, x + r * K, y + r * K], a0, a1, fill=c, width=w)

    box(-25, -5.25, 25, 41.75)                              # half court
    box(-8, -5.25, 8, 13.75)                                # paint
    arc(0, 13.75, 6, 0, 180)                                # free-throw circle
    arc(0, 0, 4, 0, 180)                                    # restricted area
    d.line([_px(-3, -1.25), _px(3, -1.25)], fill=c, width=w + 2)   # backboard
    arc(0, 0, 0.75, 0, 360)                                 # rim
    a = math.degrees(math.asin(8.95 / 23.75))               # three-point line
    arc(0, 0, 23.75, a, 180 - a)
    d.line([_px(-22, -5.25), _px(-22, 8.95)], fill=c, width=w)
    d.line([_px(22, -5.25), _px(22, 8.95)], fill=c, width=w)
    arc(0, 41.75, 6, 180, 360)                              # centre circle
    return im


def render_shot_chart(spec: dict, duration: float, out: Path, fps: int = 30) -> Path:
    """spec: title, subtitle, source, zones = {zone: {"share": 0-1, "fg": 0-1}}, highlight (zone key, optional),
    shots (optional list of {x_ft, y_ft, made} real coordinates)."""
    zones = spec["zones"]
    missing = [z for z in ZONES if z not in zones]
    if missing:
        raise ValueError(f"shot_chart: missing zones {missing}")
    nframes = max(2, int(duration * fps))
    base = _bg(seed=41)
    zmap, dist = _zone_map()
    fill = np.zeros((H, W, 4), np.uint8)
    for i, z in enumerate(ZONES):
        col = _fg_color(zones[z]["fg"])
        m = zmap == i
        fill[m, :3] = col
        fill[m, 3] = 200
    # thin dark seams between zones
    edge = np.zeros((H, W), bool)
    edge[1:, :] |= zmap[1:, :] != zmap[:-1, :]
    edge[:, 1:] |= zmap[:, 1:] != zmap[:, :-1]
    edge &= zmap >= 0
    fill[edge] = (10, 12, 20, 230)
    lines = _court_lines()
    hl = spec.get("highlight")
    glow = None
    if hl in ZONES:
        m = Image.fromarray(((zmap == ZONES.index(hl)) * 255).astype(np.uint8))
        ring = Image.fromarray(np.array(m.filter(ImageFilter.MaxFilter(9))) - np.array(m))
        glow = ring.filter(ImageFilter.GaussianBlur(4))
    reveal_end = 0.15 + 0.5 * duration
    pill_t = {z: 0.15 + (reveal_end - 0.15) * (min(RING_FT[i + 1], 30) / 31) for i, z in enumerate(ZONES)}
    big, mid, small = font("Anton-Regular.ttf", 64), font("DejaVuSans-Bold.ttf", 22), font("DejaVuSans-Bold.ttf", 24)
    pipe = FramePipe(out, W, H, fps)
    try:
        for fi in range(nframes):
            t = fi / fps
            im = _bgf(base, fi).convert("RGBA")
            # zones ripple out from the rim
            R = 31.5 * ease(min(1.0, max(0.0, (t - 0.15) / (reveal_end - 0.15))))
            a = np.clip((R - dist) * 1.2, 0, 1)
            lay = fill.copy()
            lay[..., 3] = (lay[..., 3] * a).astype(np.uint8)
            im.alpha_composite(Image.fromarray(lay, "RGBA"))
            im.alpha_composite(lines)
            if glow is not None and t > reveal_end:
                p = 0.55 + 0.45 * math.sin((t - reveal_end) * 5.5)
                gl = Image.new("RGBA", (W, H), GOLD + (0,))
                gl.putalpha(glow.point(lambda v: int(v * p)))
                im.alpha_composite(gl)
            d = ImageDraw.Draw(im)
            _header(d, spec.get("title", ""), spec.get("subtitle", ""))
            # rim dot
            d.ellipse([CX - 9, HOOP_Y - 9, CX + 9, HOOP_Y + 9], outline=(255, 120, 40), width=5)
            for z in ZONES:
                k = (t - pill_t[z]) / 0.35
                if k <= 0:
                    continue
                kk = ease(min(1.0, k))
                (px, py), anchor = PILLS[z]
                zd = zones[z]
                if anchor:
                    ax, ay = _px(*anchor)
                    d.line([(px, py), (px + (ax - px) * kk, py + (ay - py) * kk)], fill=(236, 240, 248), width=3)
                    d.ellipse([ax - 7, ay - 7, ax + 7, ay + 7], fill=(236, 240, 248))
                wdt, hgt = 236 * (0.7 + 0.3 * kk), 148 * (0.7 + 0.3 * kk)
                is_hl = z == hl
                d.rounded_rectangle([px - wdt / 2, py - hgt / 2, px + wdt / 2, py + hgt / 2], radius=22,
                                    fill=(14, 17, 28), outline=GOLD if is_hl else _fg_color(zd["fg"]), width=5)
                if kk > 0.5:
                    d.text((px, py - 48), ZONE_NAME[z], font=mid, anchor="mm", fill=MUTED)
                    d.text((px, py + 2), f"{round(zd['fg'] * 100 * min(1.0, k * 1.4)):d}%", font=big, anchor="mm",
                           fill=_fg_color(zd["fg"]))
                    d.text((px, py + 50), f"{round(zd['share'] * 100):d}% OF SHOTS", font=small, anchor="mm", fill=TEXT)
            # legend
            lx0, lx1, ly = CX - 170, CX + 170, 1196
            for i in range(int(lx1 - lx0)):
                fg = 0.30 + 0.32 * i / (lx1 - lx0)
                d.line([(lx0 + i, ly), (lx0 + i, ly + 14)], fill=_fg_color(fg))
            lf = font("DejaVuSans-Bold.ttf", 22)
            d.text((lx0 - 12, ly + 7), "30%", font=lf, anchor="rm", fill=MUTED)
            d.text((lx1 + 12, ly + 7), "62%+", font=lf, anchor="lm", fill=MUTED)
            d.text((lx0 - 70, ly + 7), "FG%", font=lf, anchor="rm", fill=MUTED)
            _footer(d, spec.get("source", ""))
            pipe.write(im.convert("RGB"))
    finally:
        pipe.close()
    return out
