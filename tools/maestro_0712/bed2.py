"""Lit bed.wav (musique originale synthétisée) ; ajoute 2 sons originaux : un souffle de « pression » qui monte (« הלחץ משתנה מהר מדי »),
puis un « pop » doux quand le tube s'ouvre (« פותחים את הצינור »). Écrit bed2.wav."""
import wave, numpy as np
w = wave.open('bed.wav'); sr = w.getframerate(); ch = w.getnchannels(); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float).reshape(-1, ch) / 32768; w.close()
N = len(x); t = np.arange(N) / sr; T = lambda r: r / 1.55
rng = np.random.default_rng(11)
nz = np.convolve(rng.standard_normal(N), np.ones(30) / 30, 'same')
a0, a1 = T(9.4), T(13.1)
k = np.clip((t - a0) / (a1 - a0), 0, 1)
sw = nz * (k ** 2) * np.clip((a1 + .15 - t) / .15, 0, 1) * (t > a0) * 1.4  # souffle qui gonfle puis se coupe net
sw += .25 * np.sin(2 * np.pi * (300 + 700 * k) * t) * (k ** 2) * (t > a0) * (t < a1)  # tension qui monte
p0 = T(18.8); m = (t >= p0) & (t < p0 + .35); tp = (t - p0) * m
pop = np.sin(2 * np.pi * (520 - 700 * tp) * tp) * np.exp(-tp * 18) * m * .9  # « pop » original
y = x + (sw + pop)[:, None] * 0.55
y = y / max(1, np.abs(y).max() / 0.95)
o = wave.open('bed2.wav', 'wb'); o.setnchannels(ch); o.setsampwidth(2); o.setframerate(sr); o.writeframes((y * 32767).astype(np.int16).tobytes()); o.close(); print('bed2 ok')
