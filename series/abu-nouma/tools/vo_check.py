"""Transcribe the final mix and check every VO line is intelligible: per-line word recall against the script
(numbers/hamza/ta-marbuta normalised). usage: vo_check.py mix.wav spec.json lines.json"""
import sys, json, re
sys.path.insert(0, r"C:\Users\Fawaz\OpenMontage")
from lib.whisper_accel import WhisperModel
mix, spec, lines = sys.argv[1], json.load(open(sys.argv[2], encoding='utf-8')), json.load(open(sys.argv[3], encoding='utf-8'))
def norm(s):
    s = re.sub(r'[\u064B-\u0652\u0640]', '', s)
    s = re.sub('[إأآا]', 'ا', s).replace('ة', 'ه').replace('ى', 'ي').replace('ؤ', 'و').replace('ئ', 'ي')
    return [re.sub('[هاي]$', '', w) or w for w in re.findall(r'[ء-ي0-9]+', s)]
m = WhisperModel("large-v3", device="auto", compute_type="int8")
segs, _ = m.transcribe(mix, language="ar", word_timestamps=True, vad_filter=False)
words = [(w.start, w.end, w.word) for s in segs for w in (s.words or [])]
ok = True
for (f, t0), text in zip(spec['vo'], lines):
    import wave
    w = wave.open(spec['dir'] + '/' + f if spec['dir'] != '.' else f); dur = w.getnframes() / w.getframerate()
    heard = ' '.join(x[2] for x in words if t0 + 0.1 <= x[1] <= t0 + dur + 0.4)
    ref, hyp = norm(text), norm(heard)
    hit = sum(1 for r in ref if any(r == h or (len(r) > 3 and (r in h or h in r)) for h in hyp))
    rec = hit / max(1, len(ref))
    ok &= rec >= 0.8
    print(f"{f} @{t0:5.2f}  recall {rec:.0%}  heard: {heard.strip()}")
print('VO CHECK', 'PASS' if ok else 'FAIL')
