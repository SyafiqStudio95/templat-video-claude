#!/usr/bin/env python3
"""Hasilkan bunyi kesan asli (tiada sampel luar): python3 toolkit/buat_sfx.py
Puncak bunyi: whoosh 0.13 s, impact-bass-1 0.04 s, pop 0.10 s (nilai `lead` dalam edit.json)."""
import os, subprocess
import numpy as np
SR = 48000; D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "aset", "sfx"); os.makedirs(D, exist_ok=True)
R = np.random.default_rng(7)
def t(d): return np.arange(int(SR * d)) / SR
def env(x, peak, up, down): return np.where(x < peak, np.exp(-((x - peak) / up) ** 2), np.exp(-(x - peak) / down))
def band(n, lo, hi):
    f = np.fft.rfftfreq(n, 1 / SR); s = np.fft.rfft(R.standard_normal(n))
    return np.fft.irfft(s * np.exp(-((np.log2(np.maximum(f, 1)) - np.log2((lo * hi) ** .5)) / np.log2(hi / lo)) ** 2), n)
def save(name, x, peak):
    n = int(.02 * SR); x[-n:] *= np.linspace(1, 0, n); x[:48] *= np.linspace(0, 1, 48)
    x = (x / np.abs(x).max() * peak * 32767).astype("<i2").tobytes()
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", str(SR), "-ac", "1", "-i", "-", "-b:a", "128k",
                    os.path.join(D, name + ".mp3")], input=x, check=True)
x = t(.57); w = band(len(x), 300, 1200) + 0; h = band(len(x), 1800, 7000); m = np.clip(x / .3, 0, 1)
save("whoosh", (w / w.std() * m + h / h.std() * (1 - m)) * env(x, .13, .06, .11), .85)
x = t(2.1); ph = 2 * np.pi * np.cumsum(42 + 90 * np.exp(-x / .05)) / SR
save("impact-bass-1", np.sin(ph) * env(x, .04, .02, .42) + .25 * band(len(x), 80, 900) / .1 * env(x, .03, .01, .04) * .1, .95)
x = t(.72); ph = 2 * np.pi * np.cumsum(420 + 520 * np.clip((x - .08) / .06, 0, 1)) / SR
save("pop", np.sin(ph) * env(x, .10, .012, .035), .8)
x = t(1.8); y = np.zeros_like(x)
for i, f in enumerate([1568, 2093, 2637, 3136, 4186]):
    s = np.maximum(x - .09 * i, 0); y += np.where(x >= .09 * i, np.sin(2 * np.pi * f * s) * np.exp(-s / .28) * (1 - np.exp(-s / .004)), 0) / (1 + .3 * i)
save("sparkle", y, .6)
print("siap:", D)
