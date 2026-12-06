"""Lit bed.wav (musique originale synthétisée), ajoute une « mer » originale (bruit filtré, vagues lentes) pendant « ותשמעו ים »
et coupe la musique pendant « בחדר שקט לגmri... כלום » (silence = la surprise sonore). Écrit bed2.wav."""
import wave, numpy as np
w = wave.open('bed.wav'); sr = w.getframerate(); ch = w.getnchannels(); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float).reshape(-1, ch) / 32768; w.close()
N = len(x); t = np.arange(N) / sr; T = lambda r: r / 1.38
rng = np.random.default_rng(7)
nz = rng.standard_normal(N); k = np.ones(40) / 40; nz = np.convolve(nz, k, 'same')  # bruit lissé = « souffle »
sea = nz * (0.5 + 0.5 * np.sin(2 * np.pi * 0.35 * t)) ** 1.5
a0, a1 = T(9.3), T(11.15)
env = np.clip((t - a0) / .5, 0, 1) * np.clip((a1 - t) / .6, 0, 1)
sea = sea * env * 0.9
# silence : musique à 0 de T(11.2) à T(14.1)
duck = np.ones(N)
s0, s1 = T(11.2), T(14.1)
duck = 1 - np.clip((t - s0) / .25, 0, 1) * np.clip((s1 - t) / .3, 0, 1)
y = x * duck[:, None] + sea[:, None]
y = y / max(1, np.abs(y).max() / 0.95)
o = wave.open('bed2.wav', 'wb'); o.setnchannels(ch); o.setsampwidth(2); o.setframerate(sr); o.writeframes((y * 32767).astype(np.int16).tobytes()); o.close(); print('bed2 ok')
