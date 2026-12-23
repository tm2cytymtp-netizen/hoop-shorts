"""Tight square face crops for the toy characters' photo badges, always from the player's own licensed photo.
Order: hand-checked box in assets/photos/<slug>.json ("face": [cx, cy, r] as fractions of width) -> OpenCV detector -> upper-centre crop."""
from __future__ import annotations

import json
from pathlib import Path

from PIL import Image, ImageEnhance, ImageOps, ImageStat


def detect(im: Image.Image) -> list[float] | None:
    try:
        import cv2
        import numpy as np
        g = cv2.equalizeHist(cv2.cvtColor(np.array(im), cv2.COLOR_RGB2GRAY))
        m = min(im.size) // 9
        best = None
        for f in ("haarcascade_frontalface_default.xml", "haarcascade_frontalface_alt2.xml", "haarcascade_profileface.xml"):
            c = cv2.CascadeClassifier(str(Path(__file__).resolve().parents[3] / "assets/cv" / f))
            for x, y, w, h in c.detectMultiScale(g, 1.07, 6, minSize=(m, m)):
                cx, cy = (x + w / 2) / im.width, (y + h / 2) / im.height
                s = w / im.width * (1.4 - abs(cx - 0.5)) * (1.4 if cy < 0.6 else 0.6)
                if best is None or s > best[0]:
                    best = (s, [cx, (y + h * 0.46) / im.width, w * 0.66 / im.width])
            if best:
                break
        return best[1] if best else None
    except Exception:
        return None


def crop(photo: str | Path, out: Path, name: str = "", size: int = 640) -> Path:
    from ..providers import commons
    im = ImageOps.exif_transpose(Image.open(photo)).convert("RGB")
    box = None
    cache = commons._cache_dir()
    if name and cache and (cache / f"{commons._slug(name)}.json").exists():
        box = json.loads((cache / f"{commons._slug(name)}.json").read_text()).get("face")
    box = box or detect(im) or [0.5, 0.36 * min(1.2, im.height / im.width), 0.3]
    cx, cy, r = (v * im.width for v in box)
    r = min(r, im.width / 2, im.height / 2)
    cx, cy = min(max(cx, r), im.width - r), min(max(cy, r), im.height - r)
    f = im.crop((round(cx - r), round(cy - r), round(cx + r), round(cy + r))).resize((size, size), Image.LANCZOS)
    lum = ImageStat.Stat(f.convert("L")).mean[0]
    f = ImageEnhance.Brightness(f).enhance(min(1.45, max(0.95, 122 / max(lum, 1))))     # the badge is lit by the scene, so even out dark photos
    f.save(out)
    return out
