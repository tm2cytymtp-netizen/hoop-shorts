"""Designed sound effects, v2: layered numpy synthesis + a short room reverb, rendered once to
assets/sfx/generated/v2/. Original sounds, no third-party rights. Replaces the v1 one-line FFmpeg recipes."""
from __future__ import annotations

import wave
from pathlib import Path

import numpy as np

SR = 48000
RNG = np.random.default_rng(11)


def _t(d):
    return np.arange(int(SR * d)) / SR


def _noise(d, color="white"):
    n = RNG.standard_normal(int(SR * d))
    if color == "pink":
        f = np.fft.rfft(n)
        f /= np.sqrt(np.maximum(1, np.arange(len(f))))
        n = np.fft.irfft(f, len(n))
    return n / (np.abs(n).max() + 1e-9)


def _bandpass(x, lo, hi):
    f = np.fft.rfft(x)
    fr = np.fft.rfftfreq(len(x), 1 / SR)
    f[(fr < lo) | (fr > hi)] = 0
    return np.fft.irfft(f, len(x))


def _sweep_filter(x, f0, f1, width=0.6, bands=14):
    """Band-pass whose centre glides f0 -> f1: a bank of fixed full-length filters, cross-faded over time with
    smooth Gaussian weights (no block edges, so no clicks)."""
    n = len(x)
    t = np.linspace(0, 1, n)
    out = np.zeros(n)
    norm = np.zeros(n)
    for i in range(bands):
        k = i / (bands - 1)
        c = f0 * (f1 / f0) ** k
        w = np.exp(-((t - k) / (1.2 / bands)) ** 2)
        out += _bandpass(x, c * (1 - width), c * (1 + width)) * w
        norm += w
    return out / np.maximum(norm, 1e-6)


def _env(d, a, r, curve=3.0):
    t = _t(d)
    e = np.minimum(1, t / max(a, 1e-4)) * np.exp(-curve * np.maximum(0, t - a) / max(r, 1e-4))
    return e


def _reverb(x, room=0.25, mix=0.18):
    x = np.array(x, dtype=np.float64)
    f = min(len(x), int(SR * 0.012))
    x[-f:] *= np.linspace(1, 0, f)           # no click where the dry sound ends
    ir_t = _t(room)
    ir = RNG.standard_normal(len(ir_t)) * np.exp(-8 * ir_t / room)
    ir = _bandpass(ir, 180, 5000)
    wet = np.convolve(x, ir)[:len(x) + len(ir) // 2]
    wet /= (np.abs(wet).max() + 1e-9)
    dry = np.concatenate([x, np.zeros(len(wet) - len(x))])
    return dry * (1 - mix) + wet * mix * np.abs(x).max()


def _stereo(x, pan=None):
    if pan is None:
        return np.stack([x, x], 1)
    p = np.clip(pan, -1, 1)
    return np.stack([x * np.sqrt((1 - p) / 2), x * np.sqrt((1 + p) / 2)], 1) * 1.41


def _write(path: Path, st):
    st = np.asarray(st, dtype=np.float64)
    if st.ndim == 1:
        st = _stereo(st)
    fade = min(len(st), int(SR * 0.06))
    st[-fade:] *= (np.linspace(1, 0, fade) ** 2)[:, None]
    st = st / (np.abs(st).max() + 1e-9) * 0.89
    path.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(path), "w") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((st * 32767).astype("<i2").tobytes())


def whoosh(d=0.55):
    t = _t(d)
    x = _sweep_filter(_noise(d, "pink"), 400, 3200) * np.sin(np.pi * t / d) ** 1.6
    air = _bandpass(_noise(d), 5000, 11000) * np.sin(np.pi * t / d) ** 3 * 0.25
    return _stereo(_reverb(x + air, 0.18, 0.12)[:len(t)], np.linspace(-0.7, 0.7, len(t)))


def boom(d=1.6):
    t = _t(d)
    f = 34 + 70 * np.exp(-9 * t)
    sub = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-2.4 * t)
    hit = _bandpass(_noise(d), 60, 2200) * np.exp(-28 * t) * 0.8
    crack = _bandpass(_noise(d), 1500, 7000) * np.exp(-60 * t) * 0.35
    return _reverb(np.tanh(1.6 * (sub + hit + crack)), 0.6, 0.22)


def riser(d=1.3):
    t = _t(d)
    x = _sweep_filter(_noise(d, "pink"), 300, 6000, 0.35) * (t / d) ** 2
    f = 180 + 900 * (t / d) ** 2
    tone = np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.25 * (t / d) ** 2.5
    return _reverb(x + tone, 0.3, 0.2)


def ding(d=1.3):
    t = _t(d)
    x = sum(a * np.sin(2 * np.pi * 1318 * r * t) * np.exp(-k * t)
            for a, r, k in ((1, 1, 3.5), (0.5, 2.0, 5), (0.32, 2.76, 7), (0.2, 5.4, 10)))
    return _reverb(x * np.minimum(1, t / 0.002), 0.5, 0.25)


def pop(d=0.22):
    t = _t(d)
    f = 1100 * np.exp(-14 * t) + 220
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-26 * t) + _bandpass(_noise(d), 2000, 6000) * np.exp(-90 * t) * 0.3


def bounce(d=0.35):
    t = _t(d)
    f = 95 + 120 * np.exp(-40 * t)
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-14 * t)
    slap = _bandpass(_noise(d), 900, 5000) * np.exp(-120 * t) * 0.6
    return _reverb(body + slap, 0.35, 0.3)


def rim(d=1.2):
    t = _t(d)
    x = sum(a * np.sin(2 * np.pi * 412 * r * t + RNG.uniform(0, 6)) * np.exp(-k * t)
            for a, r, k in ((1, 1, 4), (0.7, 2.31, 5), (0.5, 3.93, 7), (0.35, 5.62, 9), (0.25, 7.8, 12)))
    clank = _bandpass(_noise(d), 1500, 8000) * np.exp(-70 * t)
    return _reverb(x + clank, 0.4, 0.25)


def swish(d=0.45):
    t = _t(d)
    x = _sweep_filter(_noise(d), 5500, 2500, 0.5) * np.exp(-7 * t) * np.minimum(1, t / 0.01)
    return _reverb(x, 0.25, 0.15)


def crowd(d=2.6):
    t = _t(d)
    x = np.zeros(len(t))
    for i in range(14):        # many voices: band-limited noise with their own swell
        c = RNG.uniform(500, 2400)
        v = _bandpass(_noise(d, "pink"), c * 0.7, c * 1.4)
        sw = np.clip(np.sin(np.pi * np.clip((t - RNG.uniform(0, 0.25)) / RNG.uniform(1.6, 2.4), 0, 1)), 0, 1)
        x += v * sw * (1 + 0.25 * np.sin(2 * np.pi * RNG.uniform(3, 7) * t))
    x = _reverb(x, 0.9, 0.35)[:len(t)]
    return np.stack([x * 0.9 + np.roll(x, 300) * 0.1, np.roll(x, 600) * 0.9 + x * 0.1], 1)


def scratch(d=0.45):
    t = _t(d)
    rate = np.sin(2 * np.pi * 7 * t)
    x = _sweep_filter(_noise(d), 800, 2600, 0.4) * np.abs(rate)
    tone = np.sin(2 * np.pi * np.cumsum(300 + 250 * rate) / SR) * 0.3
    return (x + tone) * np.exp(-2 * t)


def airhorn(d=0.95):
    t = _t(d)
    x = sum(np.sign(np.sin(2 * np.pi * f * t + 0.3 * np.sin(2 * np.pi * 5.5 * t))) for f in (466, 587, 698))
    x = _bandpass(x, 200, 3500) * np.minimum(1, t / 0.02) * np.minimum(1, (d - t) / 0.2)
    return _reverb(x, 0.5, 0.2)


def tick(d=0.08):
    t = _t(d)
    return np.sin(2 * np.pi * 2400 * t) * np.exp(-90 * t)


def squeak(d=0.22):
    """Sneaker squeak: a fast chirping tone with rubbery noise."""
    t = _t(d)
    f = 2300 + 700 * np.sin(2 * np.pi * 9 * t) + 900 * t / d
    tone = np.sin(2 * np.pi * np.cumsum(f) / SR) * (0.6 + 0.4 * np.sin(2 * np.pi * 47 * t))
    env = np.minimum(1, t / 0.008) * np.exp(-9 * t)
    return _reverb((tone + _bandpass(_noise(d), 2500, 6000) * 0.25) * env * 0.7, 0.3, 0.2)


def thud(d=0.5):
    """Sneakers landing on hardwood."""
    t = _t(d)
    f = 60 + 90 * np.exp(-30 * t)
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-11 * t)
    knock = _bandpass(_noise(d), 300, 2200) * np.exp(-60 * t) * 0.5
    return _reverb(body + knock, 0.45, 0.25)


def ooh(d=1.8):
    """Crowd 'ooooh': voices gliding down in pitch together."""
    t = _t(d)
    x = np.zeros(len(t))
    for i in range(16):
        f0 = RNG.uniform(220, 420)
        f = f0 * (1.12 - 0.18 * np.clip(t / d, 0, 1)) * (1 + 0.004 * np.sin(2 * np.pi * RNG.uniform(4, 6) * t))
        ph = 2 * np.pi * np.cumsum(f) / SR
        v = np.sin(ph) + 0.4 * np.sin(2 * ph) + 0.2 * np.sin(3 * ph)
        x += v * np.sin(np.pi * np.clip((t - RNG.uniform(0, 0.15)) / (d * RNG.uniform(0.8, 1.0)), 0, 1))
    x = _bandpass(x + _bandpass(_noise(d, "pink"), 400, 3000) * 3, 150, 4000)
    x = _reverb(x / (np.abs(x).max() + 1e-9), 0.9, 0.35)[:len(t)]
    return np.stack([x * 0.9 + np.roll(x, 300) * 0.1, np.roll(x, 600) * 0.9 + x * 0.1], 1)


def bonk(d=0.6):
    """Cartoon head bonk: hollow knock + a little falling 'boing'."""
    t = _t(d)
    knock = np.sin(2 * np.pi * np.cumsum(520 * np.exp(-25 * t) + 260) / SR) * np.exp(-30 * t)
    boing = np.sin(2 * np.pi * np.cumsum(420 - 180 * np.clip(t / d, 0, 1) + 30 * np.sin(2 * np.pi * 18 * t)) / SR) * np.exp(-6 * t) * 0.45
    return _reverb(knock + boing + _bandpass(_noise(d), 1500, 5000) * np.exp(-150 * t) * 0.4, 0.25, 0.15)


def cough(d=0.55):
    """Tiny raspy cough (the ant)."""
    t = _t(d)
    x = np.zeros(len(t))
    for t0 in (0.0, 0.22):
        k = np.clip(t - t0, 0, None)
        x += _bandpass(_noise(d, "pink"), 700, 3500) * (t >= t0) * np.minimum(1, k / 0.01) * np.exp(-18 * k)
    return _reverb(x * 0.9, 0.2, 0.12)


SOUNDS = {f.__name__: f for f in (whoosh, boom, riser, ding, pop, bounce, rim, swish, crowd, scratch, airhorn, tick, squeak, thud, ooh, bonk, cough)}


def build(dest: Path) -> list[str]:
    names = []
    for name, fn in SOUNDS.items():
        out = dest / f"{name}.wav"
        if not out.exists():
            _write(out, fn())
        names.append(name)
    return names
