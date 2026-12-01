"""Finale variant of the series end card: the last chalk line «تابعنا للحلقة الجاية» is replaced by «تابعنا… والجاي أحلى!»
(clean board patch from frame 0, then the new line is chalk-written at the same moment the original line was)."""
import sys, os, shutil
KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, KIT + '/tools')
from gen_scene import HEAD
hf = sys.argv[1] if len(sys.argv) > 1 else 'endcard12'  # output folder; put media/endcard.mp4 + media/patch.png in it first
body = '''      <video id="ec" class="full" src="media/endcard.mp4" muted playsinline data-start="0" data-duration="2.5" data-track-index="0"></video>
      <img id="patch" src="media/patch.png" alt="" style="position:absolute; left:300px; top:1330px; width:480px; height:95px;" data-start="0" data-duration="2.5" data-track-index="1" />
      <span id="cta" class="ch" style="top:1342px; font-size:50px;" data-start="0" data-duration="2.5" data-track-index="2">تابعنا… والجاي أحلى!</span>
'''
js = ['      tl.fromTo("#cta", { clipPath: "inset(0 0 0 100%)" }, { clipPath: "inset(0 0 0 0%)", duration: 0.7, ease: "power1.inOut" }, 1.6);']
html = HEAD.format(title='صالون أبو نومة - بطاقة الختام', dur=2.5, extra_css='') + body + '''
    </div>
    <script>
      window.__timelines = window.__timelines || {};
      const tl = gsap.timeline({ paused: true });
''' + '\n'.join(js) + '''
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
'''
os.makedirs(hf + '/fonts', exist_ok=True)
for f in os.listdir(KIT + '/assets/fonts'):
    shutil.copy(KIT + '/assets/fonts/' + f, hf + '/fonts/' + f)
open(hf + '/index.html', 'w', encoding='utf-8').write(html)
print('ok', hf)
