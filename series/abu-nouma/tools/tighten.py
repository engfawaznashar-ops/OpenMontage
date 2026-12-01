"""Shorten long pauses inside a VO line: every low-energy run longer than `keep` s is cut down to `keep` s
(the middle is removed, 10 ms fades on both sides). usage: tighten.py in.wav out.wav keep [idx:keep ...]"""
import sys, wave, numpy as np
src, dst, keep = sys.argv[1], sys.argv[2], float(sys.argv[3])
per = {int(a.split(':')[0]): float(a.split(':')[1]) for a in sys.argv[4:]}
w = wave.open(src); sr = w.getframerate(); x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32)
hop = int(sr * 0.02)
db = np.array([20 * np.log10(np.sqrt(np.mean((x[k:k + hop] / 32768) ** 2)) + 1e-9) for k in range(0, len(x) - hop, hop)])
low = db < db.max() - 28; runs = []; s = None
for k, l in enumerate(low):
    if l and s is None: s = k
    if not l and s is not None:
        if k - s >= 6: runs.append((s * hop, k * hop))
        s = None
out = []; pos = 0; f = int(sr * 0.01)
for i, (a, b) in enumerate(runs):
    kp = int(sr * per.get(i, keep))
    if b - a <= kp: continue
    h = kp // 2
    seg = x[pos:a + h].copy(); seg[-f:] *= np.linspace(1, 0, f); out.append(seg)
    pos = b - (kp - h)
    nxt = x[pos:pos + f].copy()
    x[pos:pos + f] = nxt * np.linspace(0, 1, f)
out.append(x[pos:])
y = np.concatenate(out).astype(np.int16)
o = wave.open(dst, 'wb'); o.setnchannels(1); o.setsampwidth(2); o.setframerate(sr); o.writeframes(y.tobytes()); o.close()
print(dst, round(len(x) / sr, 2), '->', round(len(y) / sr, 2), 'runs', [(round(a / sr, 2), round(b / sr, 2)) for a, b in runs])
