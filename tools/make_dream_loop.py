"""Original background loop for the channel ("Town Lights"): dreamy bedroom-pop mood. Written from scratch in code: own chords, own melody,
synthesized sounds, no samples. We own it, so it can never get a copyright claim. 88 BPM, 16 bars, seamless loop."""
import subprocess
import sys

import numpy as np

SR, BPM = 44100, 88
B = 60 / BPM
BARS = 16
N = int(BARS * 4 * B * SR)
rs = np.random.RandomState(7)
out = np.zeros((N, 2))
hz = lambda m: 440 * 2 ** ((m - 69) / 12)


def put(x, t, gain=1.0, pan=0.0):
    i = (int(t * SR) + np.arange(len(x))) % N          # wraps round, so the loop is seamless
    np.add.at(out, i, np.stack([x * gain * (1 - max(0, pan)), x * gain * (1 + min(0, pan))], 1))


def lp(x, fc):
    f = np.fft.rfft(x)
    q = np.fft.rfftfreq(len(x), 1 / SR)
    return np.fft.irfft(f / (1 + (q / fc) ** 4) ** 0.5, len(x))


def ep(m, d, v=1.0):       # soft electric piano
    t = np.arange(int((d + 0.9) * SR)) / SR
    f = hz(m) * (1 + 0.0016 * np.sin(2 * np.pi * 4.6 * t))
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.sin(ph + 1.3 * np.exp(-t * 5) * np.sin(ph)) + 0.22 * np.exp(-t * 9) * np.sin(4 * ph)
    return x * np.exp(-t * 1.25) * np.minimum(1, t / 0.006) * np.clip((d + 0.9 - t) / 0.7, 0, 1) * v


def pad(m, d):
    t = np.arange(int((d + 0.8) * SR)) / SR
    x = sum(2 * ((hz(m) * (1 + k) * t + p) % 1) - 1 for k, p in ((-0.003, 0), (0.0035, 0.4), (0.001, 0.7))) / 3
    return lp(x, 850) * np.clip(t / 0.5, 0, 1) * np.clip((d + 0.8 - t) / 0.8, 0, 1)


def lead(m, d, m0=None):   # mellow whistle-like synth with a small glide
    t = np.arange(int((d + 0.25) * SR)) / SR
    g = np.clip(t / 0.05, 0, 1)
    f = hz((m0 or m) * (1 - g) + m * g) * (1 + 0.006 * np.clip((t - 0.18) / 0.2, 0, 1) * np.sin(2 * np.pi * 5.3 * t))
    ph = 2 * np.pi * np.cumsum(f) / SR
    return (np.sin(ph) + 0.28 * np.sin(2 * ph) + 0.09 * np.sin(3 * ph)) * np.clip(t / 0.02, 0, 1) * np.exp(-t * 0.9) * np.clip((d + 0.25 - t) / 0.2, 0, 1)


def bass(m, d):
    t = np.arange(int(d * SR)) / SR
    ph = 2 * np.pi * hz(m) * t
    return np.tanh(1.5 * (np.sin(ph) + 0.25 * np.sin(2 * ph))) * np.exp(-t * 1.6) * np.clip(t / 0.008, 0, 1) * np.clip((d - t) / 0.05, 0, 1)


kt = np.arange(int(0.32 * SR)) / SR
KICK = np.sin(2 * np.pi * (48 * kt + 9 * (1 - np.exp(-kt * 28)))) * np.exp(-kt * 13)
st = np.arange(int(0.24 * SR)) / SR
SNARE = lp(rs.randn(len(st)), 4200) * np.exp(-st * 21) * 0.8 + 0.4 * np.sin(2 * np.pi * 186 * st) * np.exp(-st * 26)
ht = np.arange(int(0.06 * SR)) / SR
HAT = np.diff(rs.randn(len(ht) + 1)) * np.exp(-ht * 70)

# Fmaj9 - Em7 - Dm9 - G6 | Fmaj9 - Am9 - Dm9 - Cmaj7/G
CH = [(41, [57, 60, 64, 67]), (40, [55, 59, 62, 67]), (38, [53, 57, 60, 64]), (43, [55, 59, 62, 64]),
      (41, [57, 60, 64, 67]), (45, [55, 59, 60, 64]), (38, [53, 57, 60, 64]), (43, [55, 59, 60, 64])]
for bar in range(BARS):
    t0, (r, c) = bar * 4 * B, CH[bar % 8]
    for m in c:
        put(pad(m, 4 * B), t0, 0.030, 0.25 * (-1) ** m)
    for k, (bt, sw) in enumerate(((0, 1), (1.5, 0.7), (2.5, 0.85), (3.25, 0.55))):
        for j, m in enumerate(c):
            put(ep(m, 1.1 * B, sw), t0 + bt * B + j * 0.012, 0.052, -0.2 + 0.13 * j)
    for bt, m, d in ((0, r, 1.4), (1.5, r + 12, 0.45), (2, r, 0.9), (3, r + 7, 0.45), (3.5, r + 12, 0.45)):
        put(bass(m, d * B), t0 + bt * B, 0.17)
    if bar % 8 != 7 or bar == 15:
        for bt in (0, 1.75, 2.5):
            put(KICK, t0 + bt * B, 0.34)
    for bt in (1, 3):
        put(SNARE, t0 + bt * B + 0.008, 0.13, 0.05)
    for k in range(8):
        put(HAT, t0 + (k * 0.5 + (0.06 if k % 2 else 0)) * B, 0.028 if k % 2 else 0.018, 0.3)
MEL = [(0, 76, .5), (.5, 79, .5), (1, 81, 1.5), (3, 79, .5), (3.5, 76, .5), (4, 74, 1), (5.5, 71, .5), (6, 74, 1.6), (8, 72, .75), (9, 76, .75), (10, 77, 1),
       (11.5, 76, .5), (12, 74, 2.4), (16, 84, .75), (17, 81, .5), (17.5, 79, 1.2), (19, 76, .75), (20, 79, 1), (21.5, 76, .5), (22, 72, 1.6),
       (24, 74, .5), (24.5, 76, .5), (25, 77, 1), (26.5, 81, .5), (27, 79, 1), (28, 76, 2.8)]
for rep in range(2):
    prev = None
    for bt, m, d in MEL:
        put(lead(m, d * B, prev), (rep * 32 + bt) * B, 0.075, -0.1)
        put(lead(m, d * B, prev), (rep * 32 + bt) * B + 0.75 * B, 0.020, 0.45)       # echo
        prev = m
rev = np.zeros_like(out)                                                                 # small room
for d, g in ((0.031, .22), (0.047, .18), (0.071, .15), (0.103, .11), (0.149, .08), (0.211, .05)):
    rev += np.roll(out[:, ::-1], int(d * SR), 0) * g
out += rev
out /= np.abs(out).max() / 0.9
p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af",
                      "highpass=f=35,lowpass=f=13000,acompressor=threshold=-18dB:ratio=2,loudnorm=I=-16:TP=-1.5", "-ar", str(SR), "-b:a", "192k", sys.argv[1]], stdin=subprocess.PIPE)
p.communicate((out if len(sys.argv) < 3 else np.tile(out, (int(sys.argv[2]), 1))).astype("f4").tobytes())
print("loop", round(N / SR, 2), "s")
