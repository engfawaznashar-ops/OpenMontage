#!/usr/bin/env python3
"""Abu Nouma "hype" post mix (ذيب-style): continuous 143 BPM western-trap bed, ducked under VO,
whooshes on cuts, impacts on reveals, scratch + riser before the freeze, all on the FINAL timeline
(cover 0.6s + episode + 2.5s end card).

usage: hype_mix.py spec.json out.wav [--stem vo|music|fx]
spec = {
  "dir": "<audio dir>", "total": 47.7,
  "vo": [["v1_t.wav", 0.85], ...],                      # file, start (s, final timeline)
  "music": {"file": "theme_b.mp3", "vol": 0.25,
            "parts": [[src_in, src_out, dst_start, fade_in, fade_out], ...]},
  "fx": [["file", start, "filter-chain"], ...]
}
"""
import json, subprocess, sys

spec = json.load(open(sys.argv[1]))
out = sys.argv[2]
stem = sys.argv[sys.argv.index('--stem') + 1] if '--stem' in sys.argv else None
D = spec['dir']; TOT = spec['total']
ins, fc = [], []
n = 0

def inp(f):
    global n
    ins.extend(['-i', f if f.startswith('/') else f'{D}/{f}'])
    n += 1
    return n - 1

vo_l = []
for i, (f, t) in enumerate(spec['vo']):
    k = inp(f); ms = int(round(t * 1000))
    fc.append(f'[{k}]adelay={ms}|{ms}[a{i}]'); vo_l.append(f'[a{i}]')
fc.append(f'{"".join(vo_l)}amix=inputs={len(vo_l)}:normalize=0:duration=longest,apad,atrim=0:{TOT},asplit=2[vo][key]')

M = spec['music']; m_l = []
for i, (a, b, d, fi, fo) in enumerate(M['parts']):
    k = inp(M['file']); ms = int(round(d * 1000)); dur = b - a
    ch = f'[{k}]atrim={a}:{b},asetpts=PTS-STARTPTS'
    if fi: ch += f',afade=t=in:d={fi}'
    if fo: ch += f',afade=t=out:st={dur - fo:.3f}:d={fo}'
    ch += f',volume={M["vol"]},adelay={ms}|{ms}[m{i}]'
    fc.append(ch); m_l.append(f'[m{i}]')
fc.append(f'{"".join(m_l)}amix=inputs={len(m_l)}:normalize=0:duration=longest,apad,atrim=0:{TOT}[mus]')
fc.append(f'[mus][key]sidechaincompress=threshold={M.get("thr", 0.025)}:ratio={M.get("ratio", 5)}:attack=15:release=350[musd]')

f_l = []
for i, (f, t, chain) in enumerate(spec['fx']):
    k = inp(f); ms = int(round(t * 1000))
    fc.append(f'[{k}]{chain + "," if chain else ""}adelay={ms}|{ms}[f{i}]'); f_l.append(f'[f{i}]')
fc.append(f'{"".join(f_l)}amix=inputs={len(f_l)}:normalize=0:duration=longest,apad,atrim=0:{TOT}[fx]')

if stem == 'vo':
    fc.append('[musd]anullsink;[fx]anullsink;[vo]anull[m]')
elif stem == 'music':
    fc.append('[vo]anullsink;[fx]anullsink;[musd]anull[m]')
elif stem == 'fx':
    fc.append('[vo]anullsink;[musd]anullsink;[fx]anull[m]')
else:
    fc.append(f'[vo][musd][fx]amix=inputs=3:normalize=0:duration=longest,atrim=0:{TOT}[m]')
cmd = ['ffmpeg', '-v', 'error', '-y'] + ins + ['-filter_complex', ';'.join(fc), '-map', '[m]', '-ar', '48000', '-ac', '2', out]
subprocess.run(cmd, check=True)
print('wrote', out)
