"""Synthesize an original, royalty-free background track for the 5-step video.

Usage: python3 make_music.py out.wav [seconds]
Only needs numpy. 100 BPM, C-G-Am-F, arranged around the video's scene times:
pad from 0 s, bass from the title (3.8 s), drums and arpeggio from step 1 (7.4 s),
a lift at the journey scene (30.8 s), drums out at the CTA (35.2 s), fade at the end.
"""
import sys
import wave

import numpy as np

SR = 44100
DUR = float(sys.argv[2]) if len(sys.argv) > 2 else 39.0
N = int(SR * DUR)
t = np.arange(N) / SR
BPM = 100
BEAT = 60 / BPM
BAR = 4 * BEAT
rng = np.random.default_rng(7)

# MIDI notes: C, G, Am, F
CHORDS = [[60, 64, 67], [55, 59, 62], [57, 60, 64], [53, 57, 60]]
ROOTS = [36, 43, 45, 41]


def hz(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def lowpass(x, cutoff):
    """FFT brick-ish low-pass with a soft roll-off."""
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    X *= 1 / (1 + (f / cutoff) ** 4)
    return np.fft.irfft(X, len(x))


def env_window(start, end, attack=0.05, release=0.3):
    e = np.zeros(N)
    a, b = int(start * SR), min(N, int(end * SR))
    if b <= a:
        return e
    seg = np.arange(b - a) / SR
    seg_len = (b - a) / SR
    e[a:b] = np.minimum(1, seg / attack) * np.minimum(1, np.maximum(0, (seg_len - seg) / release))
    return e


def section(start, end, ramp=0.6):
    """0..1 gain that is on between start and end, with smooth ramps."""
    g = np.clip((t - start) / ramp, 0, 1) * np.clip((end - t) / ramp, 0, 1)
    return g


mix = np.zeros(N)

# Pad: detuned saw-like triads, low-passed, swelling each bar.
pad = np.zeros(N)
nbars = int(np.ceil(DUR / BAR))
for b in range(nbars):
    ch = CHORDS[b % 4]
    e = env_window(b * BAR, (b + 1) * BAR + 0.15, attack=0.35, release=0.6)
    seg = np.zeros(N)
    for m in ch + [ch[0] + 12]:
        for det in (-0.12, 0.0, 0.12):
            f0 = hz(m) * 2 ** (det / 12)
            for h in range(1, 6):
                seg += np.sin(2 * np.pi * f0 * h * t) / h
    pad += seg * e
pad = lowpass(pad, 1800) * 0.020
mix += pad * (0.85 + 0.15 * section(30.8, 99))

# Bass: eighth-note pulse on the root from the title onward.
bass = np.zeros(N)
eighth = BEAT / 2
for i in range(int(DUR / eighth)):
    st = i * eighth
    if st < 3.8 or st > DUR - 1.5:
        continue
    root = ROOTS[int(st // BAR) % 4]
    e = env_window(st, st + eighth * 0.9, attack=0.005, release=0.12)
    f0 = hz(root)
    bass += (np.sin(2 * np.pi * f0 * t) + 0.35 * np.sin(2 * np.pi * 2 * f0 * t)) * e * (1.0 if i % 2 == 0 else 0.7)
mix += lowpass(bass, 700) * 0.16 * section(3.8, DUR - 0.8, ramp=1.2)

# Arpeggio pluck: 16th notes through the chord, from step 1.
arp = np.zeros(N)
six = BEAT / 4
pattern = [0, 1, 2, 3, 2, 1, 2, 3]
for i in range(int(DUR / six)):
    st = i * six
    if st < 7.4:
        continue
    ch = CHORDS[int(st // BAR) % 4]
    notes = ch + [ch[0] + 12]
    m = notes[pattern[i % 8]] + 12
    a = int(st * SR)
    L = min(N - a, int(0.35 * SR))
    if L <= 0:
        continue
    tt = np.arange(L) / SR
    f0 = hz(m)
    tone = (np.sin(2 * np.pi * f0 * tt) + 0.3 * np.sin(2 * np.pi * 2 * f0 * tt) + 0.12 * np.sin(2 * np.pi * 3 * f0 * tt))
    arp[a:a + L] += tone * np.exp(-tt * 14) * (1.0 if i % 4 == 0 else 0.65)
mix += lowpass(arp, 5000) * 0.045 * section(7.4, DUR - 0.5, ramp=1.0)


def add_hit(buf, st, sig):
    a = int(st * SR)
    L = min(N - a, len(sig))
    if L > 0:
        buf[a:a + L] += sig[:L]


# Drums: soft four-on-the-floor kick, clap on 2 and 4, off-beat hats.
drums = np.zeros(N)
kt = np.arange(int(0.35 * SR)) / SR
kick = np.sin(2 * np.pi * (48 * kt + 90 * (1 - np.exp(-kt * 30)) / 30)) * np.exp(-kt * 9)
ct = np.arange(int(0.18 * SR)) / SR
clap = lowpass(np.concatenate([rng.standard_normal(len(ct)), np.zeros(N - len(ct))]), 3500)[:len(ct)] * np.exp(-ct * 28)
ht = np.arange(int(0.05 * SR)) / SR
noise = rng.standard_normal(len(ht))
hat = (noise - lowpass(np.concatenate([noise, np.zeros(N - len(ht))]), 6000)[:len(ht)]) * np.exp(-ht * 90)
for i in range(int(DUR / BEAT)):
    st = i * BEAT
    if 7.4 <= st < 35.2:
        add_hit(drums, st, kick * 0.55)
        if st >= 11.6 and i % 2 == 1:
            add_hit(drums, st, clap * 0.22)
        add_hit(drums, st + BEAT / 2, hat * 0.10)
        if st >= 17.0:
            add_hit(drums, st + BEAT / 4, hat * 0.045)
            add_hit(drums, st + 3 * BEAT / 4, hat * 0.045)
mix += drums * section(7.4, 35.2, ramp=0.3)

# Soft impact on the strike-through and a riser into the title.
it = np.arange(int(1.2 * SR)) / SR
boom = np.sin(2 * np.pi * (55 * it)) * np.exp(-it * 3.5) * 0.25
add_hit(mix, 2.0, boom)
rt = np.arange(int(1.4 * SR)) / SR
rnoise = rng.standard_normal(len(rt))
riser = lowpass(np.concatenate([rnoise, np.zeros(N - len(rt))]), 2500)[:len(rt)] * (rt / rt[-1]) ** 2 * 0.06
add_hit(mix, 2.45, riser)
add_hit(mix, 29.6, riser * 0.8)

# Master: gentle saturation, fades, normalise to -1 dBFS.
mix = np.tanh(mix * 1.6) / 1.6
fade_in = np.clip(t / 0.6, 0, 1)
fade_out = np.clip((DUR - t) / 2.5, 0, 1)
mix *= fade_in * fade_out
mix /= np.max(np.abs(mix)) + 1e-9
mix *= 10 ** (-1 / 20)

stereo = np.stack([mix, mix], axis=1)
# a touch of width: delay the right channel by 8 ms on the arp and pad portion
d = int(0.008 * SR)
stereo[d:, 1] = 0.85 * stereo[d:, 1] + 0.15 * mix[:-d]
pcm = (np.clip(stereo, -1, 1) * 32767).astype(np.int16)
with wave.open(sys.argv[1], "wb") as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes(pcm.tobytes())
print("wrote", sys.argv[1], f"{DUR:.1f}s")
