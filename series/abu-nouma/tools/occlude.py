"""Re-composite objects that pass in front of the chalkboard (falling glasses in shot B) over the chalk text.
Writes an RGBA PNG sequence of just those pixels for master range [t0, t1]; overlay it on the master at t0.
usage: occlude.py base.mp4 plate_t t0 t1 outdir  (quad from env QUAD as JSON TL,TR,BR,BL)"""
import sys, os, json, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFilter
base, plate_t, t0, t1, out = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), sys.argv[5]
quad = json.loads(os.environ['QUAD'])
W, H = 1080, 1920
os.makedirs(out, exist_ok=True)
def frames(ss, n):
    p = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(ss), '-i', base, '-frames:v', str(n), '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'],
                       capture_output=True, check=True).stdout
    return np.frombuffer(p, np.uint8).reshape(-1, H, W, 3)
plate = frames(plate_t, 1)[0].astype(np.int16)
m = Image.new('L', (W, H), 0); ImageDraw.Draw(m).polygon([tuple(p) for p in quad], fill=255)
qmask = np.array(m.filter(ImageFilter.MaxFilter(21))) > 0
n = int(round((t1 - t0) * 30))
fr = frames(t0, n)
for i, f in enumerate(fr):
    d = np.abs(f.astype(np.int16) - plate).max(axis=2)
    a = np.clip((d - 28) * 10, 0, 255).astype(np.uint8)
    a[~qmask] = 0
    am = Image.fromarray(a).filter(ImageFilter.MaxFilter(7)).filter(ImageFilter.GaussianBlur(2))
    rgba = np.dstack([f, np.array(am)])
    Image.fromarray(rgba, 'RGBA').save(f'{out}/o_{i:04d}.png')
print('wrote', len(fr), 'frames to', out)
