import json, sys, os, shutil
sys.path.insert(0, os.path.dirname(__file__))
from gen_scene import HEAD, quad_html, sign_html, track_js, final_transform

S = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.dirname(S)
O = os.environ.get('ABU_PROJECTS', os.path.join(os.path.dirname(os.path.dirname(KIT)), 'projects'))
CB = os.path.join(KIT, 'assets', 'chalkboard.jpg')
FONTS = os.path.join(KIT, 'assets', 'fonts')
SIGN_BOX = (735, 268, 1058, 405)
SIGN_COLOR = '#2a1203'


def write_line(js, sel, t, d):
    js.append(f'      tl.fromTo("{sel}", {{ clipPath: "inset(0 0 0 100%)" }}, {{ clipPath: "inset(0 0 0 0%)", duration: {d}, ease: "power1.inOut" }}, {t});')


def chalk_closeup(cid, start, dur, lesson, teaser, wipe_t, underline=None):
    """lesson/teaser: list of (id,text,top,size,cls,t,d)"""
    h = [f'      <div id="{cid}" class="wrap clip" data-start="{start}" data-duration="{dur}" data-track-index="1"><img src="media/chalkboard.jpg" alt="" />']
    js = []
    for (i, txt, top, size, cls, t, d) in lesson + teaser:
        h.append(f'        <span id="{i}" class="ch {cls}" style="top:{top}px; font-size:{size}px;">{txt}</span>')
        write_line(js, '#' + i, t, d)
    if underline:
        uid, left, top, w, t = underline
        h.append(f'        <span id="{uid}" class="uline" style="left:{left}px; top:{top}px; width:{w}px;"></span>')
        js.append(f'      tl.fromTo("#{uid}", {{ clipPath: "inset(0 0 0 100%)" }}, {{ clipPath: "inset(0 0 0 0%)", duration: 0.4, ease: "power1.out" }}, {t});')
    h.append('      </div>')
    ids = [f'"#{x[0]}"' for x in lesson] + ([f'"#{underline[0]}"'] if underline else [])
    js.append(f'      tl.to([{",".join(ids)}], {{ opacity: 0, filter: "blur(6px)", duration: 0.45, ease: "power1.in" }}, {wipe_t});')
    js.append(f'      tl.fromTo("#{cid} > img", {{ scale: 1 }}, {{ scale: 1.03, duration: {dur}, ease: "none" }}, {start});')
    return '\n'.join(h), js


def finish(hfdir, title, dur, body, js, extra_css=''):
    html = HEAD.format(title=title, dur=dur, extra_css=extra_css) + body + '''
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
    os.makedirs(hfdir + '/fonts', exist_ok=True)
    for f in os.listdir(FONTS):
        shutil.copy(FONTS + '/' + f, hfdir + '/fonts/' + f)
    shutil.copy(CB, hfdir + '/media/chalkboard.jpg')
    open(hfdir + '/index.html', 'w').write(html)


def ep1():
    src = O + '/bartender-out-cold/hyperframes_vo'
    hf = O + '/bartender-out-cold/hf_v2'
    os.makedirs(hf + '/media', exist_ok=True)
    for f in ['base_ep1.mp4', 'freeze.png', 'mix_vo.wav']:
        shutil.copy(src + '/media/' + f, hf + '/media/' + f)
    tr = json.load(open(S + '/tr_e1.json'))
    quad = [(69, 1246), (323, 1211), (423, 1677), (169, 1785)]
    qlines = [dict(id='q1', text='البارمن نايم…', top=95, size=50),
              dict(id='q2', text='الخدمة', top=195, size=50),
              dict(id='q3', text='بتتأخر شوي!', top=275, size=50, cls='y')]
    qlines_f = [dict(l, id=l['id'] + 'f') for l in qlines]
    body = f'''      <video id="base" class="full" src="media/base_ep1.mp4" muted playsinline data-start="0" data-duration="27.87" data-track-index="0"></video>
      <audio id="mix" src="media/mix_vo.wav" data-start="0" data-duration="43.5" data-track-index="40" data-volume="1"></audio>
      <div id="L1" class="layer clip" data-start="0" data-duration="27.87" data-track-index="2">
        {sign_html('sg1', SIGN_BOX)}
        {quad_html('cq1', quad, qlines)}
      </div>
      <div id="fzw" class="wrap clip" data-start="27.85" data-duration="2.2" data-track-index="1">
        <div id="fz" style="position:absolute; inset:0;">
          <img class="fzi" src="media/freeze.png" alt="" />
          <div class="layer" style="transform:{final_transform(tr)};">
            {sign_html('sg1f', SIGN_BOX)}
            {quad_html('cq1f', quad, qlines_f)}
          </div>
        </div>
      </div>
'''
    js = [track_js('#L1', tr).replace('tl.set("#L1", {', 'tl.set("#L1", { transformOrigin: "0 0",', 1)]
    js.append('      tl.fromTo("#fz", { scale: 1, transformOrigin: "40% 26%" }, { scale: 1.28, duration: 0.3, ease: "power4.out" }, 28.15);')
    js.append('      tl.to("#fz", { scale: 1.36, duration: 1.8, ease: "none" }, 28.45);')
    lesson = [('l0', 'يا تاجر…', 400, 84, '', 30.2, 0.6), ('l1', 'الزبون ما ينتظر…', 540, 104, '', 31.0, 0.9),
              ('l2', 'والفرصة ما تنتظر أحد', 690, 108, 'y', 32.65, 1.1),
              ('l3', 'اللي ينام عن شغله…', 950, 96, '', 35.15, 0.9), ('l4', 'يصحى على محل فاضي', 1090, 104, 'y', 36.45, 1.0)]
    teaser = [('t1', 'الحلقة الجاية…', 560, 96, '', 39.36, 0.8), ('t2', 'أبو نومة', 760, 120, '', 40.7, 0.6),
              ('t3', 'يبيع بالدين!', 920, 136, 'y', 41.5, 0.8)]
    h, j = chalk_closeup('cb2', 30.0, 13.5, lesson, teaser, 38.3, underline=('u1', 240, 870, 600, 34.4))
    body += h + '\n'
    js += j
    finish(hf, 'صالون أبو نومة - الحلقة 1', 43.5, body, js)
    print('ep1 ok', hf)


def static_media(srcdir, hf, files):
    os.makedirs(hf + '/media', exist_ok=True)
    for f in files:
        shutil.copy(srcdir + '/media/' + f, hf + '/media/' + f)


def ep2():
    src = O + '/abu-nouma-ep2/hf'
    hf = O + '/abu-nouma-ep2/hf_v2'
    static_media(src, hf, ['base.mp4', 'freeze.png', 'mix.wav'])
    qa = [(18, 1308), (292, 1266), (423, 1762), (108, 1892)]
    qb = [(69, 1254), (331, 1211), (431, 1677), (172, 1800)]
    la = [dict(id='a0', text='عليهم دين:', top=70, size=54),
          dict(id='a1', text='أبو منديل', top=190, size=48), dict(id='a2', text='الشايب', top=270, size=48),
          dict(id='a3', text='أبو لحية', top=350, size=48), dict(id='a4', text='والباقي…', top=430, size=48, cls='y')]
    lb = [dict(id='b0', text='آخر الشهر…', top=80, size=54),
          dict(id='b1', text='الصندوق:', top=220, size=54), dict(id='b2', text='صفر!', top=300, size=92, cls='y')]
    lbf = [dict(l, id=l['id'] + 'f') for l in lb]
    body = f'''      <video id="base" class="full" src="media/base.mp4" muted playsinline data-start="0" data-duration="31.67" data-track-index="0"></video>
      <audio id="mix" src="media/mix.wav" data-start="0" data-duration="48.5" data-track-index="40" data-volume="1"></audio>
      <div id="nodebt" class="paint clip" data-start="5.85" data-duration="9.8" data-track-index="3" style="left:400px; top:318px; width:460px; height:200px; transform: rotate(-3deg);">
        <span id="nd" style="font-size:100px; color:#b3170f;">ممنوع الدين</span>
      </div>
      <div id="LA" class="layer clip" data-start="0" data-duration="15.67" data-track-index="2">{quad_html('cqa', qa, la, W=275, H=590)}</div>
      <div id="LB" class="layer clip" data-start="15.67" data-duration="16" data-track-index="2">
        {sign_html('sgb', SIGN_BOX)}
        {quad_html('cqb', qb, lb, W=265, H=560)}
      </div>
      <div id="fzw" class="wrap clip" data-start="31.65" data-duration="2.0" data-track-index="1">
        <div id="fz" style="position:absolute; inset:0;">
          <img class="fzi" src="media/freeze.png" alt="" />
          <div class="layer">{sign_html('sgbf', SIGN_BOX)}{quad_html('cqbf', qb, lbf, W=265, H=560)}</div>
        </div>
      </div>
'''
    js = []
    write_line(js, '#nd', 5.87, 0.5)
    for i, t in zip(['a1', 'a2', 'a3', 'a4'], [10.9, 12.28, 13.38, 14.36]):
        write_line(js, '#' + i, t, 0.6)
    write_line(js, '#b0', 16.4, 0.9); write_line(js, '#b1', 20.6, 0.6); write_line(js, '#b2', 21.1, 0.4)
    js.append('      tl.fromTo("#fz", { scale: 1, transformOrigin: "30% 35%" }, { scale: 1.22, duration: 0.3, ease: "power4.out" }, 31.7);')
    js.append('      tl.to("#fz", { scale: 1.3, duration: 1.6, ease: "none" }, 32.0);')
    lesson = [('l0', 'يا تاجر…', 400, 84, '', 33.8, 0.6), ('l1', 'البيع بالدين مو بيع…', 540, 100, '', 34.64, 1.0),
              ('l2', 'هو سلفة بدون ضمان', 690, 108, 'y', 36.4, 1.0),
              ('l3', 'الربح اللي على الورق', 950, 92, '', 38.18, 1.0), ('l4', 'ما يدفع الفواتير…', 1080, 92, '', 39.84, 0.8),
              ('l5', 'السيولة هي اللي تدفع', 1240, 104, 'y', 41.12, 1.0)]
    teaser = [('t1', 'الحلقة الجاية…', 560, 96, '', 43.88, 0.8), ('t2', 'أبو نومة يدخل', 760, 116, '', 45.2, 0.7),
              ('t3', 'حرب أسعار!', 920, 140, 'y', 46.0, 0.8)]
    h, j = chalk_closeup('cb2', 33.6, 14.9, lesson, teaser, 42.9, underline=('u1', 240, 870, 600, 37.5))
    body += h + '\n'; js += j
    finish(hf, 'صالون أبو نومة - الحلقة 2', 48.5, body, js)
    print('ep2 ok', hf)


def ep3():
    src = O + '/abu-nouma-ep3/hf'
    hf = O + '/abu-nouma-ep3/hf_v2'
    static_media(src, hf, ['base.mp4', 'freeze.png', 'mix.wav'])
    q = [(69, 1246), (323, 1205), (408, 1669), (169, 1785)]
    lq = [dict(id='c0', text='عرض اليوم:', top=100, size=54), dict(id='c1', text='كاس بقرش!', top=200, size=62, cls='y')]
    lqf = [dict(l, id=l['id'] + 'f') for l in lq]
    L = dict(left=225, top=470, w=240, h=215); R = dict(left=645, top=485, w=250, h=200)
    boards = [('bl1', L, '10', 0.0, 6.88), ('bl2', L, '7', 6.88, 9.56), ('bl3', L, '3', 9.56, 11.56),
              ('br1', R, '10', 0.0, 3.91), ('br2', R, '8', 3.91, 8.38), ('br3', R, '5', 8.38, 12.3)]
    bh = ''; js = []
    for i, (bid, p, v, s, e) in enumerate(boards):
        bh += (f'      <div id="{bid}" class="paint clip" data-start="{s}" data-duration="{round(e-s,2)}" data-track-index="{12+i}" '
               f'style="left:{p["left"]}px; top:{p["top"]}px; width:{p["w"]}px; height:{p["h"]}px;">'
               f'<span style="font-size:150px; color:#2a1203;">{v}</span><span style="font-family:Ruq,serif; font-weight:700; font-size:40px; color:#2a1203;">قروش</span></div>\n')
        if s > 0:
            js.append(f'      tl.fromTo("#{bid}", {{ clipPath: "inset(0 0 0 100%)" }}, {{ clipPath: "inset(0 0 0 0%)", duration: 0.3, ease: "power1.out" }}, {s});')
    bh += ('      <div id="loss" class="paint clip" data-start="11.56" data-duration="0.74" data-track-index="20" style="left:228px; top:500px; width:235px; height:170px; transform: rotate(-4deg);">'
           '<span id="lossT" style="font-size:72px; color:#b3170f;">خسارة!</span></div>\n')
    js.append('      tl.fromTo("#lossT", { clipPath: "inset(0 0 0 100%)" }, { clipPath: "inset(0 0 0 0%)", duration: 0.25, ease: "power1.out" }, 11.56);')
    body = f'''      <video id="base" class="full" src="media/base.mp4" muted playsinline data-start="0" data-duration="28.33" data-track-index="0"></video>
      <audio id="mix" src="media/mix.wav" data-start="0" data-duration="45" data-track-index="40" data-volume="1"></audio>
{bh}      <div id="LB" class="layer clip" data-start="12.3" data-duration="8" data-track-index="2">
        {sign_html('sgb', SIGN_BOX)}
        {quad_html('cqb', q, lq, W=258, H=548)}
      </div>
      <div id="fzw" class="wrap clip" data-start="28.3" data-duration="2.0" data-track-index="1">
        <div id="fz" style="position:absolute; inset:0;">
          <img class="fzi" src="media/freeze.png" alt="" />
          <div class="layer">{sign_html('sgbf', SIGN_BOX)}{quad_html('cqbf', q, lqf, W=258, H=548)}</div>
        </div>
      </div>
'''
    js.append('      tl.fromTo("#fz", { scale: 1, transformOrigin: "40% 45%" }, { scale: 1.22, duration: 0.3, ease: "power4.out" }, 28.3);')
    js.append('      tl.to("#fz", { scale: 1.3, duration: 1.6, ease: "none" }, 28.6);')
    lesson = [('l0', 'يا تاجر…', 400, 84, '', 30.4, 0.6), ('l1', 'اللي ينافس بالرخص…', 540, 100, '', 31.14, 1.0),
              ('l2', 'يخسر أول', 680, 116, 'y', 32.84, 0.7),
              ('l3', 'نافس بالقيمة…', 930, 100, '', 34.19, 0.8), ('l4', 'مو بالسعر', 1060, 116, 'y', 35.5, 0.7),
              ('l5', 'الزحمة بدون ربح…', 1250, 92, '', 36.82, 0.9), ('l6', 'تعب ببلاش', 1370, 104, 'y', 38.1, 0.7)]
    teaser = [('t1', 'الحلقة الجاية…', 560, 96, '', 40.36, 0.8), ('t2', 'أبو نومة يشتري', 760, 112, '', 41.7, 0.7),
              ('t3', '٥٠٠ برميل!', 920, 140, 'y', 42.5, 0.8)]
    h, j = chalk_closeup('cb2', 30.2, 14.8, lesson, teaser, 39.4, underline=('u1', 240, 860, 600, 33.6))
    body += h + '\n'; js += j
    finish(hf, 'صالون أبو نومة - الحلقة 3', 45, body, js)
    print('ep3 ok', hf)


def ep5():
    hf = O + '/abu-nouma-ep5/hf'
    SK = (762, 178, 1072, 322); SL = (735, 262, 1045, 398)
    qL = [(75, 1280), (317, 1222), (417, 1655), (185, 1785)]
    qM = [(60, 1285), (295, 1240), (400, 1660), (182, 1785)]
    def board(sfx, extra=False):
        L = [dict(id='q0'+sfx, text='القسط:', top=18, size=50), dict(id='q1'+sfx, text='100 قرش', top=82, size=58),
             dict(id='q1b'+sfx, text='بالشهر', top=155, size=40), dict(id='q2'+sfx, text='دخل الكرسي:', top=222, size=42),
             dict(id='q3'+sfx, text='صفر', top=272, size=84, cls='y')]
        if extra:
            L.append(dict(id='q4'+sfx, text='متأخر ثلاث شهور!', top=380, size=36, cls='r'))
        return L
    # paper ink (contract) mapped onto the paper parallelogram
    pm = 'matrix(0.99286,-0.09643,0.62609,0.78261,130,1022)'
    paper = (f'<div id="ppr" class="quad clip" data-start="10.15" data-duration="3.05" data-track-index="6" style="width:280px; height:115px; transform:{pm};">'
             '<span class="ink" style="top:12px; font-size:26px;">عقد دَين</span>'
             '<span class="ink" style="top:52px; font-size:42px;">أبو نومة</span></div>')
    body = f'''      <video id="base" class="full" src="media/base.mp4" muted playsinline data-start="0" data-duration="18.77" data-track-index="0"></video>
      <video id="vm" class="full" src="media/M.mp4" muted playsinline data-start="26.27" data-duration="6.2" data-track-index="0"></video>
      <audio id="mix" src="media/mix.wav" data-start="0" data-duration="51.8" data-track-index="40" data-volume="1"></audio>
      <div id="sg1" class="layer clip" data-start="0" data-duration="5.2" data-track-index="2">{sign_html('sga', SL)}</div>
      <div id="sg2" class="layer clip" data-start="5.2" data-duration="8.0" data-track-index="2">{sign_html('sgk', SK)}</div>
      <div id="sg3" class="layer clip" data-start="13.2" data-duration="5.57" data-track-index="2">{sign_html('sgc', SL)}</div>
      <img id="patch" class="clip" src="media/paper_patch.png" alt="" data-start="10.15" data-duration="3.05" data-track-index="5" style="position:absolute; left:190px; top:1020px; width:270px; height:105px;" />
      {paper}
      <div id="fzLw" class="wrap clip" data-start="18.77" data-duration="7.5" data-track-index="1">
        <div id="fzL" style="position:absolute; inset:0;">
          <img class="fzi" src="media/freezeL.png" alt="" />
          <div class="layer">{sign_html('sgl', SL)}{quad_html('cqL', qL, board('L'), W=250, H=520)}</div>
        </div>
      </div>
      <div id="LM" class="layer clip" data-start="26.27" data-duration="6.2" data-track-index="2">
        {sign_html('sgm', SL)}
        {quad_html('cqM', qM, board('M', True), W=240, H=515)}
      </div>
      <div id="fzw" class="wrap clip" data-start="32.47" data-duration="1.8" data-track-index="1">
        <div id="fz" style="position:absolute; inset:0;">
          <img class="fzi" src="media/freezeM.png" alt="" />
          <div class="layer">{sign_html('sgmf', SL)}{quad_html('cqMf', qM, board('F', True), W=240, H=515)}
            <div class="paint" style="left:516px; top:770px; width:90px; height:80px; transform: rotate(-9deg);"><span id="hjz" style="font-size:44px; color:#a3140c;">حجز!</span></div>
          </div>
        </div>
      </div>
'''
    js = []
    js.append('      tl.fromTo("#patch", { opacity: 0 }, { opacity: 1, duration: 0.15, ease: "none" }, 10.15);')
    js.append('      tl.fromTo("#ppr", { opacity: 0 }, { opacity: 1, duration: 0.2, ease: "none" }, 10.15);')
    js.append('      tl.fromTo("#fzL", { scale: 1, transformOrigin: "23% 78%" }, { scale: 1.32, duration: 7.5, ease: "sine.inOut" }, 18.77);')
    for i, t, d in [('q0L', 20.37, 0.5), ('q1L', 21.61, 0.6), ('q1bL', 22.3, 0.5), ('q2L', 23.61, 0.7), ('q3L', 24.77, 0.4)]:
        write_line(js, '#' + i, t, d)
    write_line(js, '#q4M', 26.7, 0.9)
    js.append('      tl.fromTo("#hjz", { scale: 1.8, opacity: 0 }, { scale: 1, opacity: 1, duration: 0.18, ease: "power3.in" }, 32.55);')
    js.append('      tl.fromTo("#fz", { scale: 1, transformOrigin: "52% 42%" }, { scale: 1.22, duration: 0.3, ease: "power4.out" }, 32.47);')
    js.append('      tl.to("#fz", { scale: 1.3, duration: 1.5, ease: "none" }, 32.77);')
    lesson = [('l0', 'يا تاجر…', 380, 84, '', 34.5, 0.6), ('l1', 'دَين يجيب لك دخل…', 510, 96, '', 35.38, 1.0),
              ('l2', 'هذا استثمار', 640, 112, 'y', 37.46, 0.7),
              ('l3', 'ودَين للرفاهية…', 840, 96, '', 38.32, 1.0), ('l4', 'حِمل على ظهرك', 970, 108, 'y', 40.84, 0.9),
              ('l5', 'لا تتسلّف لشي…', 1170, 92, '', 42.3, 0.9), ('l6', 'ما يجيب فلوس!', 1295, 104, 'y', 43.8, 0.8)]
    teaser = [('t1', 'الحلقة الجاية…', 560, 96, '', 46.46, 0.8), ('t2', 'أبو نومة يسوي عرض', 760, 100, '', 47.9, 0.9),
              ('t3', 'الثانية ببلاش!', 920, 132, 'y', 49.66, 0.8)]
    h, j = chalk_closeup('cb2', 34.27, 17.53, lesson, teaser, 45.4, underline=('u1', 300, 785, 480, 38.2))
    body += h + '\n'; js += j
    css = ('      .ink { position: absolute; left: 0; width: 280px; display: block; text-align: center; font-family: "Ruq", serif; font-weight: 700; color: rgba(38,18,6,0.86); line-height: 1.1; filter: blur(0.35px); }\n'
           '      .r { color: rgba(255,118,96,0.97) !important; }')
    finish(hf, 'صالون أبو نومة - الحلقة 5', 51.8, body, js, extra_css=css)
    print('ep5 ok', hf)



def endcard():
    import json as _j
    P = _j.load(open(S + '/si/paths.json'))
    import subprocess
    lp = subprocess.run(['node', '-e', "process.stdout.write(require('" + S + "/si/node_modules/simple-icons').siLinkedin.path)"], capture_output=True, text=True).stdout
    P['siLinkedin'] = lp
    hf = O + '/abu-nouma-endcard/hf'
    os.makedirs(hf + '/media', exist_ok=True)
    def icon(k):
        return f'<svg viewBox="0 0 24 24" width="70" height="70"><path d="{P[k]}" fill="rgba(246,246,240,0.92)"/></svg>'
    cells = [('siX', '@fawaz_nashar', 'latin'), ('siTiktok', '@fawaz.nashar', 'latin'),
             ('siYoutube', 'فواز نشار', ''), ('siLinkedin', 'فواز نشار', '')]
    grid = ''
    for i, (k, h, c) in enumerate(cells):
        r, col = divmod(i, 2)
        left = 150 + (1 - col) * 400 if True else 0
        grid += (f'<div id="ic{i}" class="cell" style="left:150px; top:{925 + i*100}px;">'
                 f'{icon(k)}<span class="hd {c}">{h}</span></div>')
    css = ('      .cell { position: absolute; width: 780px; height: 86px; display: flex; flex-direction: row; direction: ltr; align-items: center; justify-content: center; gap: 22px; filter: url(#chalk); }\n'
           '      .hd { font-family: "Ruq", serif; font-weight: 700; font-size: 44px; color: rgba(246,246,240,0.9); white-space: nowrap; }\n'
           '      .hd.latin { font-size: 40px; }\n'
           '      #ecbg { transform: scale(1.03); transform-origin: 50% 50%; }')
    body = f'''      <div id="ec" class="wrap clip" data-start="0" data-duration="2.5" data-track-index="1"><img id="ecbg" src="media/chalkboard.jpg" alt="" />
        <span id="e0" class="ch" style="top:520px; font-size:78px;">إعداد</span>
        <span id="e1" class="ch y" style="top:630px; font-size:132px;">م. فواز نشار</span>
        {grid}
        <span id="e2" class="ch" style="top:1335px; font-size:66px;">تابعنا للحلقة الجاية</span>
      </div>
      <audio id="mix" src="media/ec.wav" data-start="0" data-duration="2.5" data-track-index="40" data-volume="1"></audio>
'''
    js = []
    write_line(js, '#e0', 0.08, 0.3)
    write_line(js, '#e1', 0.35, 0.55)
    for i in range(4):
        js.append(f'      tl.fromTo("#ic{i}", {{ opacity: 0, y: 10 }}, {{ opacity: 1, y: 0, duration: 0.25, ease: "power2.out" }}, {round(1.0 + i*0.12, 2)});')
    write_line(js, '#e2', 1.6, 0.45)
    finish(hf, 'صالون أبو نومة - إعداد', 2.5, body, js, extra_css=css)
    print('endcard ok', hf)


def ep6():
    hf = O + '/abu-nouma-ep6/hf'
    SB = (735, 268, 1045, 405)
    qN = [(78, 1300), (318, 1245), (425, 1690), (180, 1800)]
    qO = [(75, 1295), (318, 1240), (412, 1680), (178, 1792)]
    qP = [(80, 1275), (318, 1220), (425, 1690), (185, 1790)]
    def offer(sfx):
        return [dict(id='q0'+sfx, text='عرض اليوم:', top=30, size=46), dict(id='q1'+sfx, text='اشرب وحدة…', top=105, size=44),
                dict(id='q2'+sfx, text='والثانية', top=185, size=70, cls='y'), dict(id='q3'+sfx, text='ببلاش!', top=275, size=84, cls='y')]
    def math(sfx):
        return [dict(id='p0'+sfx, text='انباع:', top=20, size=44), dict(id='p1'+sfx, text='100 كاس', top=80, size=56),
                dict(id='p2'+sfx, text='طلع:', top=165, size=44), dict(id='p3'+sfx, text='200 كاس!', top=225, size=58, cls='r'),
                dict(id='p4'+sfx, text='الربح:', top=315, size=44), dict(id='p5'+sfx, text='بالسالب', top=370, size=64, cls='y')]
    open_lines = [('o0', 'عرض اليوم:', 520, 96, '', 0.7, 0.7), ('o1', 'اشرب وحدة…', 680, 112, '', 2.6, 0.9),
                  ('o2', 'والثانية', 860, 150, 'y', 4.25, 0.8), ('o3', 'ببلاش!', 1050, 180, 'y', 5.25, 0.6)]
    oh = '      <div id="cbo" class="wrap clip" data-start="0" data-duration="6.3" data-track-index="1"><img src="media/chalkboard.jpg" alt="" />\n'
    js = []
    for (i, txt, top, size, cls, t, d) in open_lines:
        oh += f'        <span id="{i}" class="ch {cls}" style="top:{top}px; font-size:{size}px;">{txt}</span>\n'
        write_line(js, '#' + i, t, d)
    oh += '      </div>\n'
    js.append('      tl.fromTo("#cbo > img", { scale: 1 }, { scale: 1.05, duration: 6.3, ease: "none" }, 0);')
    body = oh + f'''      <video id="base" class="full" src="media/base.mp4" muted playsinline data-start="6.3" data-duration="24" data-track-index="0"></video>
      <audio id="mix" src="media/mix.wav" data-start="0" data-duration="49.4" data-track-index="40" data-volume="1"></audio>
      <img id="bpatch" class="clip" src="media/board_patch.png" alt="" data-start="6.3" data-duration="8" data-track-index="5" style="position:absolute; left:40px; top:1220px; width:430px; height:620px;" />
      <div id="LN" class="layer clip" data-start="6.3" data-duration="8" data-track-index="2">{sign_html('sgn', SB)}{quad_html('cqN', qN, offer('N'), W=250, H=525)}</div>
      <div id="LO" class="layer clip" data-start="14.3" data-duration="8" data-track-index="2">{sign_html('sgo', SB)}{quad_html('cqO', qO, offer('O'), W=245, H=520)}</div>
      <div id="LP" class="layer clip" data-start="22.3" data-duration="8" data-track-index="2">{sign_html('sgp', SB)}{quad_html('cqP', qP, math('P'), W=245, H=525)}</div>
      <div id="fzw" class="wrap clip" data-start="30.3" data-duration="1.8" data-track-index="1">
        <div id="fz" style="position:absolute; inset:0;">
          <img class="fzi" src="media/freezeP.png" alt="" />
          <div class="layer">{sign_html('sgf', SB)}{quad_html('cqF', qP, math('F'), W=245, H=525)}</div>
        </div>
      </div>
'''
    for i, t, d in [('p0P', 25.3, 0.4), ('p1P', 26.2, 0.6), ('p2P', 27.2, 0.4), ('p3P', 28.0, 0.6), ('p4P', 28.5, 0.4), ('p5P', 29.6, 0.5)]:
        write_line(js, '#' + i, t, d)
    js.append('      tl.fromTo("#fz", { scale: 1, transformOrigin: "30% 62%" }, { scale: 1.2, duration: 0.3, ease: "power4.out" }, 30.3);')
    js.append('      tl.to("#fz", { scale: 1.28, duration: 1.5, ease: "none" }, 30.6);')
    lesson = [('l0', 'يا تاجر…', 360, 84, '', 32.3, 0.6), ('l1', 'العرض الصح يجيب', 490, 96, '', 33.16, 1.0),
              ('l2', 'زبون جديد…', 610, 108, 'y', 34.84, 0.7), ('l3', 'أو يكبّر السلة', 740, 100, 'y', 36.2, 0.8),
              ('l4', 'والعرض اللي ما تحسبه…', 930, 88, '', 37.68, 1.1), ('l5', 'يحسبك!', 1050, 140, 'y', 40.1, 0.5),
              ('l6', 'احسب هامشك قبل ما تعلن', 1250, 78, '', 40.86, 1.2)]
    teaser = [('t1', 'الحلقة الجاية…', 560, 96, '', 44.76, 0.8), ('t2', 'أبو نومة يوظّف', 760, 112, '', 46.18, 0.8),
              ('t3', 'ولد أخوه!', 920, 150, 'y', 47.94, 0.6)]
    h, j = chalk_closeup('cb2', 32.1, 17.3, lesson, teaser, 43.7, underline=('u1', 330, 1215, 420, 40.6))
    body += h + '\n'; js += j
    css = '      .r { color: rgba(255,118,96,0.97) !important; }'
    finish(hf, 'صالون أبو نومة - الحلقة 6', 49.4, body, js, extra_css=css)
    print('ep6 ok', hf)


def ep7():
    hf = O + '/abu-nouma-ep7/hf'
    SB = (725, 265, 1040, 400)
    qQ = [(75, 1270), (332, 1212), (425, 1680), (172, 1778)]
    qR = [(75, 1345), (330, 1300), (430, 1680), (178, 1785)]
    qS = [(78, 1265), (335, 1210), (432, 1680), (176, 1780)]
    def hire(sfx, exp=True):
        L = [dict(id='h0'+sfx, text='الموظف الجديد:', top=40, size=40), dict(id='h1'+sfx, text='ولد أخوي!', top=110, size=66, cls='y')]
        if exp:
            L.append(dict(id='h2'+sfx, text='خبرته: النوم', top=215, size=42, cls='r'))
        return L
    def math(sfx):
        return [dict(id='s0'+sfx, text='الموظفين:', top=20, size=46), dict(id='s1'+sfx, text='2', top=80, size=84),
                dict(id='s2'+sfx, text='الصاحين:', top=200, size=46), dict(id='s3'+sfx, text='ولا واحد!', top=265, size=66, cls='r'),
                dict(id='s4'+sfx, text='الصندوق: فاضي', top=380, size=40, cls='y')]
    open_lines = [('o0', 'مطلوب موظف!', 620, 140, 'y', 1.1, 0.8), ('o1', 'يعرف يصب ويحسب', 820, 96, '', 2.9, 1.0)]
    oh = '      <div id="cbo" class="wrap clip" data-start="0" data-duration="4.8" data-track-index="1"><img src="media/chalkboard.jpg" alt="" />\n'
    js = []
    for (i, txt, top, size, cls, t, d) in open_lines:
        oh += f'        <span id="{i}" class="ch {cls}" style="top:{top}px; font-size:{size}px;">{txt}</span>\n'
        write_line(js, '#' + i, t, d)
    oh += '      </div>\n'
    js.append('      tl.fromTo("#cbo > img", { scale: 1 }, { scale: 1.04, duration: 4.8, ease: "none" }, 0);')
    body = oh + f"""      <video id="base" class="full" src="media/base.mp4" muted playsinline data-start="4.8" data-duration="24" data-track-index="0"></video>
      <audio id="mix" src="media/mix.wav" data-start="0" data-duration="48.2" data-track-index="40" data-volume="1"></audio>
      <div id="LQ" class="layer clip" data-start="4.8" data-duration="8" data-track-index="2">{sign_html('sgq', SB)}{quad_html('cqQ', qQ, hire('Q'), W=260, H=520)}</div>
      <div id="LR" class="layer clip" data-start="12.8" data-duration="8" data-track-index="2">{sign_html('sgr', SB)}{quad_html('cqR', qR, hire('R'), W=258, H=455)}</div>
      <div id="LS" class="layer clip" data-start="20.8" data-duration="8" data-track-index="2">{sign_html('sgs', SB)}{quad_html('cqS', qS, math('S'), W=260, H=520)}</div>
      <div id="fzw" class="wrap clip" data-start="28.8" data-duration="1.8" data-track-index="1">
        <div id="fz" style="position:absolute; inset:0;">
          <img class="fzi" src="media/freezeS.png" alt="" />
          <div class="layer">{sign_html('sgf', SB)}{quad_html('cqF', qS, math('F'), W=260, H=520)}</div>
        </div>
      </div>
"""
    write_line(js, '#h2Q', 12.1, 0.6)
    for i, t, d in [('s0S', 23.1, 0.5), ('s1S', 24.68, 0.3), ('s2S', 25.66, 0.5), ('s3S', 26.86, 0.7), ('s4S', 27.9, 0.7)]:
        write_line(js, '#' + i, t, d)
    js.append('      tl.fromTo("#fz", { scale: 1, transformOrigin: "45% 45%" }, { scale: 1.2, duration: 0.3, ease: "power4.out" }, 28.8);')
    js.append('      tl.to("#fz", { scale: 1.28, duration: 1.5, ease: "none" }, 29.1);')
    lesson = [('l0', 'يا تاجر…', 380, 84, '', 30.8, 0.6), ('l1', 'الوظيفة مو مجاملة', 520, 100, '', 31.64, 1.0),
              ('l2', 'وظّف الكفاءة…', 690, 116, 'y', 33.46, 0.8), ('l3', 'مو القرابة!', 830, 116, 'y', 35.5, 0.7),
              ('l4', 'درّب… وحط نظام', 1060, 96, '', 36.56, 1.0), ('l5', 'يمشي حتى لو أنت نايم', 1190, 88, '', 38.12, 1.1)]
    teaser = [('t1', 'الحلقة الجاية…', 520, 96, '', 41.48, 0.8), ('t2', 'أبو نومة يحسب', 700, 108, '', 43.1, 0.7),
              ('t3', 'الدخل ربح…', 850, 116, 'y', 44.42, 0.6), ('t4', 'ويحتفل وهو خسران!', 1010, 96, '', 45.34, 1.0)]
    h, j = chalk_closeup('cb2', 30.6, 17.6, lesson, teaser, 40.4, underline=('u1', 330, 990, 420, 36.3))
    body += h + '\n'; js += j
    css = '      .r { color: rgba(255,118,96,0.97) !important; }'
    finish(hf, 'صالون أبو نومة - الحلقة 7', 48.2, body, js, extra_css=css)
    print('ep7 ok', hf)


def ep8():
    hf = O + '/abu-nouma-ep8/hf'
    ST = (730, 178, 1050, 330); SU = (720, 285, 1050, 405); SV = (725, 268, 1045, 400)
    qT = [(25, 1328), (300, 1262), (418, 1625), (140, 1880)]
    qU = [(75, 1280), (318, 1228), (425, 1610), (185, 1815)]
    qV = [(78, 1270), (325, 1215), (432, 1652), (180, 1790)]
    def take(sfx):
        return [dict(id='g0'+sfx, text='الغلّة:', top=40, size=50), dict(id='g1'+sfx, text='1000 قرش!', top=115, size=62),
                dict(id='g2'+sfx, text='يعني ربح!!', top=230, size=64, cls='y')]
    def math(sfx):
        return [dict(id='m0'+sfx, text='الدخل: 1000', top=30, size=46), dict(id='m1'+sfx, text='المصاريف: 1200', top=120, size=40),
                dict(id='m2'+sfx, text='الربح؟', top=230, size=50), dict(id='m3'+sfx, text='خسران 200!', top=300, size=62, cls='r')]
    js = []
    body = f"""      <video id="base" class="full" src="media/base.mp4" muted playsinline data-start="0" data-duration="24" data-track-index="0"></video>
      <audio id="mix" src="media/mix.wav" data-start="0" data-duration="45.5" data-track-index="40" data-volume="1"></audio>
      <div id="LT" class="layer clip" data-start="0" data-duration="8" data-track-index="2">{sign_html('sgt', ST, s1=56, s2=50)}{quad_html('cqT', qT, take('T'), W=280, H=570)}</div>
      <div id="LU" class="layer clip" data-start="8" data-duration="8" data-track-index="2">{sign_html('sgu', SU, s1=52, s2=46)}{quad_html('cqU', qU, take('U'), W=258, H=545)}</div>
      <div id="LV" class="layer clip" data-start="16" data-duration="8" data-track-index="2">{sign_html('sgv', SV)}{quad_html('cqV', qV, math('V'), W=262, H=545)}</div>
      <div id="fzw" class="wrap clip" data-start="24" data-duration="2.8" data-track-index="1">
        <div id="fz" style="position:absolute; inset:0;">
          <img class="fzi" src="media/freezeV.png" alt="" />
          <div class="layer">{sign_html('sgf', SV)}{quad_html('cqF', qV, math('F'), W=262, H=545)}</div>
        </div>
      </div>
"""
    for i, t, d in [('g0T', 1.1, 0.5), ('g1T', 1.78, 0.6), ('g2T', 3.8, 0.7), ('m0V', 20.36, 0.8), ('m1V', 21.52, 1.0),
                    ('m2F', 24.5, 0.4), ('m3F', 25.46, 0.6)]:
        write_line(js, '#' + i, t, d)
    js.append('      tl.set(["#m2V", "#m3V"], { opacity: 0 }, 16);')
    js.append('      tl.fromTo("#fz", { scale: 1, transformOrigin: "22% 74%" }, { scale: 1.3, duration: 2.8, ease: "power2.out" }, 24);')
    lesson = [('l0', 'يا تاجر…', 360, 84, '', 27.0, 0.6), ('l1', 'الدخل مو ربح!', 490, 124, 'y', 27.84, 0.8),
              ('l2', 'الربح: اللي يبقى', 660, 100, '', 29.54, 0.9), ('l3', 'بعد كل المصاريف', 790, 100, '', 31.56, 0.9),
              ('l4', 'اكتب كل قرش يدخل…', 990, 88, '', 33.26, 1.0), ('l5', 'وكل قرش يطلع', 1110, 92, '', 35.56, 0.9),
              ('l6', 'اللي ما يحسب… ما يربح!', 1290, 90, 'y', 37.02, 1.2)]
    teaser = [('t1', 'الحلقة الجاية…', 560, 96, '', 40.46, 0.8), ('t2', 'أبو نومة يخبّي فلوسه', 740, 96, '', 41.78, 1.0),
              ('t3', 'تحت المخدة!', 900, 140, 'y', 43.84, 0.6)]
    h, j = chalk_closeup('cb2', 26.8, 18.7, lesson, teaser, 39.4, underline=('u1', 300, 1410, 480, 38.4))
    body += h + '\n'; js += j
    css = '      .r { color: rgba(255,118,96,0.97) !important; }'
    finish(hf, 'صالون أبو نومة - الحلقة 8', 45.5, body, js, extra_css=css)
    print('ep8 ok', hf)


def ep9():
    hf = O + '/abu-nouma-ep9/hf'
    SB = (725, 268, 1045, 400)
    qW = [(75, 1290), (305, 1232), (415, 1652), (180, 1782)]
    qX = [(95, 1300), (308, 1248), (420, 1615), (180, 1790)]
    qY = [(80, 1272), (322, 1215), (432, 1650), (178, 1785)]
    wl = [dict(id='w0', text='الخزنة:', top=60, size=54), dict(id='w1', text='المخدة!', top=150, size=76, cls='y')]
    xl = [dict(id='x0', text='بعد 10 سنين…', top=90, size=44)]
    def math(sfx):
        return [dict(id='y0'+sfx, text='زمان:', top=15, size=40), dict(id='y1'+sfx, text='البرميل 100', top=65, size=50),
                dict(id='y2'+sfx, text='اليوم:', top=150, size=40), dict(id='y3'+sfx, text='البرميل 200!', top=200, size=50, cls='r'),
                dict(id='y4'+sfx, text='فلوسك:', top=290, size=40), dict(id='y5'+sfx, text='نص برميل!', top=340, size=64, cls='y')]
    js = []
    body = f"""      <video id="base" class="full" src="media/base.mp4" muted playsinline data-start="0" data-duration="24" data-track-index="0"></video>
      <audio id="mix" src="media/mix.wav" data-start="0" data-duration="44.8" data-track-index="40" data-volume="1"></audio>
      <div id="LW" class="layer clip" data-start="0" data-duration="8" data-track-index="2">{sign_html('sgw', SB)}{quad_html('cqW', qW, wl, W=240, H=525)}</div>
      <div id="LX" class="layer clip" data-start="8" data-duration="8" data-track-index="2">{sign_html('sgx', SB, color='#3a2412')}{quad_html('cqX', qX, xl, W=250, H=520)}</div>
      <div id="LY" class="layer clip" data-start="16" data-duration="8" data-track-index="2">{sign_html('sgy', SB)}{quad_html('cqY', qY, math('Y'), W=250, H=525)}</div>
      <div id="fzw" class="wrap clip" data-start="24" data-duration="2.2" data-track-index="1">
        <div id="fz" style="position:absolute; inset:0;">
          <img class="fzi" src="media/freezeY.png" alt="" />
          <div class="layer">{sign_html('sgf', SB)}{quad_html('cqF', qY, math('F'), W=250, H=525)}</div>
        </div>
      </div>
"""
    for i, t, d in [('w0', 3.9, 0.5), ('w1', 4.88, 0.6), ('x0', 8.3, 0.9), ('y0Y', 18.0, 0.4), ('y1Y', 18.98, 0.6),
                    ('y2Y', 20.26, 0.4), ('y3Y', 21.5, 0.6), ('y4Y', 23.34, 0.4), ('y5F', 24.82, 0.6)]:
        write_line(js, '#' + i, t, d)
    js.append('      tl.set("#y5Y", { opacity: 0 }, 16);')
    js.append('      tl.fromTo("#fz", { scale: 1, transformOrigin: "24% 72%" }, { scale: 1.3, duration: 2.2, ease: "power2.out" }, 24);')
    lesson = [('l0', 'يا تاجر…', 360, 84, '', 26.4, 0.6), ('l1', 'الفلوس النايمة… تذوب!', 490, 100, 'y', 27.22, 1.0),
              ('l2', 'الأسعار تزيد كل سنة', 680, 96, '', 29.02, 1.0), ('l3', 'واللي تخبّيه اليوم…', 840, 92, '', 31.34, 0.9),
              ('l4', 'يشتري أقل بكرة', 960, 100, '', 32.54, 0.8), ('l5', 'شغّل فلوسك…', 1150, 110, 'y', 34.08, 0.7),
              ('l6', 'في شي يزيد قيمته', 1280, 100, 'y', 35.6, 1.0)]
    teaser = [('t1', 'الحلقة الجاية…', 560, 96, '', 38.98, 0.8), ('t2', 'أبو نومة يرفع سعر', 740, 104, '', 40.94, 0.9),
              ('t3', 'الموية عشر أضعاف!', 900, 116, 'y', 42.3, 0.9)]
    h, j = chalk_closeup('cb2', 26.2, 18.6, lesson, teaser, 37.9, underline=('u1', 250, 615, 580, 28.4))
    body += h + '\n'; js += j
    css = '      .r { color: rgba(255,118,96,0.97) !important; }'
    finish(hf, 'صالون أبو نومة - الحلقة 9', 44.8, body, js, extra_css=css)
    print('ep9 ok', hf)


def ep10():
    hf = O + '/abu-nouma-ep10/hf'
    SB = (725, 262, 1048, 402)
    SR = (876, 574, 1048, 652)
    q = [(80, 1283), (322, 1230), (414, 1655), (182, 1784)]
    def price(sfx):
        return [dict(id='a0'+sfx, text='الموية:', top=70, size=56), dict(id='a1'+sfx, text='10 قروش!', top=165, size=66, cls='r')]
    def math(sfx):
        return [dict(id='m0'+sfx, text='الموية:', top=20, size=46), dict(id='m1'+sfx, text='صارت بقرش', top=85, size=48),
                dict(id='m2'+sfx, text='الزباين؟', top=180, size=46), dict(id='m3'+sfx, text='صفر!', top=245, size=84, cls='r'),
                dict(id='m4'+sfx, text='راحوا لسريع!', top=380, size=44, cls='y')]
    js = []
    body = f"""      <video id="base" class="full" src="media/base.mp4" muted playsinline data-start="0" data-duration="24" data-track-index="0"></video>
      <audio id="mix" src="media/mix.wav" data-start="0" data-duration="44.6" data-track-index="40" data-volume="1"></audio>
      <div id="LA" class="layer clip" data-start="0" data-duration="10" data-track-index="2">{sign_html('sga', SB)}{quad_html('cqA', q, price('A'), W=250, H=525)}</div>
      <div id="LB" class="layer clip" data-start="10" data-duration="7" data-track-index="2">{sign_html('sgb', SB, color='#33200f')}{quad_html('cqB', q, price('B'), W=250, H=525)}</div>
      <div id="LC" class="layer clip" data-start="17" data-duration="7" data-track-index="2">{sign_html('sgc', SB)}{sign_html('sgr', SR, color='#3a1d08', l1='سريع', l2='', s1=64, s2=1)}{quad_html('cqC', q, math('C'), W=250, H=525)}</div>
      <div id="fzw" class="wrap clip" data-start="24" data-duration="2.0" data-track-index="1">
        <div id="fz" style="position:absolute; inset:0;">
          <img class="fzi" src="media/freezeC.png" alt="" />
          <div class="layer">{sign_html('sgf', SB)}{sign_html('sgr2', SR, color='#3a1d08', l1='سريع', l2='', s1=64, s2=1)}{quad_html('cqF', q, math('F'), W=250, H=525)}</div>
        </div>
      </div>
"""
    for i, t, d in [('a0A', 7.15, 0.5), ('a1A', 8.42, 0.7), ('m0C', 19.2, 0.5), ('m1C', 19.9, 0.7), ('m2C', 21.1, 0.6),
                    ('m3C', 22.28, 0.5), ('m4F', 23.9, 1.0)]:
        write_line(js, '#' + i, t, d)
    js.append('      tl.set("#m4C", { opacity: 0 }, 17);')
    js.append('      tl.fromTo("#fz", { scale: 1, transformOrigin: "24% 72%" }, { scale: 1.3, duration: 2.0, ease: "power2.out" }, 24);')
    lesson = [('l0', 'يا تاجر…', 360, 84, '', 26.2, 0.6), ('l1', 'الطلب العالي فرصة…', 490, 100, 'y', 27.0, 1.3),
              ('l2', 'مو رخصة للاستغلال!', 640, 100, 'r', 28.95, 1.2), ('l3', 'الزبون يتذكّر', 840, 100, '', 30.62, 1.1),
              ('l4', 'مين وقف معه وقت الشدة', 970, 84, '', 32.08, 1.3), ('l5', 'سمعتك…', 1150, 110, 'y', 34.45, 0.6),
              ('l6', 'رأس مالك الحقيقي', 1280, 100, 'y', 35.8, 1.2)]
    teaser = [('t1', 'الحلقة الجاية…', 560, 96, '', 38.55, 0.8), ('t2', 'أبو نومة يصرف كل فلوسه', 740, 88, '', 39.95, 1.6),
              ('t3', 'على لوحة إعلان!', 900, 120, 'y', 42.28, 1.0)]
    h, j = chalk_closeup('cb2', 26.0, 18.6, lesson, teaser, 37.5, underline=('u1', 230, 765, 620, 30.3))
    body += h + '\n'; js += j
    css = '      .r { color: rgba(255,118,96,0.97) !important; }\n      #sgr, #sgr2 { opacity: 0.88; filter: blur(0.6px) !important; }'
    finish(hf, 'صالون أبو نومة - الحلقة 10', 44.6, body, js, extra_css=css)
    print('ep10 ok', hf)


def paint_quad(pid, quad, lines, W, H, color='#8a1c10'):
    """Painted lettering on a skewed panel (a billboard seen at an angle). quad = TL, TR, BL in frame px;
    lines = [(text, size_px), ...] stacked and centred inside a W x H box that the matrix maps onto the panel."""
    from gen_scene import quad_matrix
    m = quad_matrix(quad[0], quad[1], quad[2], W, H)
    spans = ''.join(f'<span style="font-size:{s}px; color:{color};">{t}</span>' for t, s in lines)
    return (f'<div id="{pid}" class="paint" style="left:0; top:0; width:{W}px; height:{H}px; '
            f'transform-origin:0 0; transform:{m};">{spans}</div>')


def ep11():
    """«اللوحة الكبيرة»: shots A/B/C are true-speed 8 s Kling clips (no retiming), freeze 24-26, chalk close-up 26-44.6.
    Board quads and billboard panels measured on the base frames (1080x1920)."""
    hf = O + '/abu-nouma-ep11/hf'
    SB = (728, 268, 1046, 398)
    qA = [(74, 1266), (318, 1223), (420, 1668), (178, 1781)]
    qC = json.loads(os.environ.get('EP11_QC', 'null')) or qA
    bbA = [(822, 555), (1036, 522), (822, 662)]
    bbB = [(836, 534), (1034, 511), (836, 601)]
    bbC = json.loads(os.environ.get('EP11_BBC', 'null')) or [(838, 550), (1030, 525), (840, 640)]
    BB = [('صالون أبو نومة', 22), ('أحسن خدمة', 46), ('في الغرب!', 42)]

    def bb(pid, quad):
        return paint_quad(pid, quad, BB, 220, 112)

    def ad(sfx):
        return [dict(id='a0' + sfx, text='الإعلان:', top=80, size=56), dict(id='a1' + sfx, text='كل الفلوس!', top=175, size=54, cls='r')]

    def math(sfx):
        return [dict(id='m0' + sfx, text='الإعلان جاب:', top=15, size=42), dict(id='m1' + sfx, text='50 زبون', top=78, size=54),
                dict(id='m2' + sfx, text='رجعوا؟', top=170, size=44), dict(id='m3' + sfx, text='ولا واحد!', top=235, size=58, cls='r'),
                dict(id='m4' + sfx, text='وكل واحد', top=350, size=42, cls='y'), dict(id='m5' + sfx, text='قال لعشرة!', top=410, size=50, cls='y')]
    js = []
    body = f"""      <video id="base" class="full" src="media/base.mp4" muted playsinline data-start="0" data-duration="24" data-track-index="0"></video>
      <audio id="mix" src="media/mix.wav" data-start="0" data-duration="44.6" data-track-index="40" data-volume="1"></audio>
      <div id="LA" class="layer clip" data-start="0" data-duration="8" data-track-index="2">{sign_html('sga', SB)}{bb('bba', bbA)}{quad_html('cqA', qA, ad('A'), W=250, H=525)}</div>
      <div id="LB" class="layer clip" data-start="8" data-duration="8" data-track-index="2">{sign_html('sgb', SB, color='#33200f')}{bb('bbb', bbB)}{quad_html('cqB', qA, ad('B'), W=250, H=525)}</div>
      <div id="LC" class="layer clip" data-start="16" data-duration="8" data-track-index="2">{sign_html('sgc', SB)}{bb('bbc', bbC)}{quad_html('cqC', qC, math('C'), W=250, H=525)}</div>
      <div id="fzw" class="wrap clip" data-start="24" data-duration="2.0" data-track-index="1">
        <div id="fz" style="position:absolute; inset:0;">
          <img class="fzi" src="media/freezeC.png" alt="" />
          <div class="layer">{sign_html('sgf', SB)}{bb('bbf', bbC)}{quad_html('cqF', qC, math('F'), W=250, H=525)}</div>
        </div>
      </div>
"""
    for i, t, d in [('a0A', 3.3, 0.5), ('a1A', 4.0, 0.8), ('m0C', 17.0, 0.7), ('m1C', 18.15, 0.6), ('m2C', 19.4, 0.5),
                    ('m3C', 20.4, 0.6), ('m4C', 21.45, 0.5), ('m5C', 22.5, 0.7)]:
        write_line(js, '#' + i, t, d)
    js.append('      tl.fromTo("#fz", { scale: 1, transformOrigin: "24% 72%" }, { scale: 1.3, duration: 2.0, ease: "power2.out" }, 24);')
    lesson = [('l0', 'يا تاجر…', 330, 84, '', 26.6, 0.6), ('l1', 'الإعلان يكبّر اللي عندك', 450, 76, '', 27.7, 1.5),
              ('l2', 'إن كان حلو…', 580, 84, '', 29.76, 0.8), ('l3', 'أو تعبان!', 690, 96, 'r', 30.88, 0.6),
              ('l4', 'التسويق ما يصلّح', 860, 92, '', 32.04, 1.0), ('l5', 'منتج سيئ', 980, 100, '', 33.2, 0.6),
              ('l6', 'سوّق…', 1150, 110, 'y', 34.38, 0.5), ('l7', 'بعد ما تصلّح!', 1280, 104, 'y', 35.16, 0.9)]
    teaser = [('t1', 'الحلقة الجاية…', 520, 96, '', 37.95, 0.9), ('t2', 'والأخيرة!', 680, 100, '', 39.1, 0.8),
              ('t3', 'أبو نومة…', 850, 110, '', 40.3, 0.7), ('t4', 'يصحى!', 1010, 150, 'y', 41.35, 0.6)]
    h, j = chalk_closeup('cb2', 26.0, 18.6, lesson, teaser, 37.3, underline=('u1', 290, 1108, 500, 33.9))
    body += h + '\n'; js += j
    css = '      .r { color: rgba(255,118,96,0.97) !important; }\n      #bba, #bbb, #bbc, #bbf { opacity: 0.92; filter: url(#paint) blur(0.4px) !important; }'
    finish(hf, 'صالون أبو نومة - الحلقة 11', 44.6, body, js, extra_css=css)
    print('ep11 ok', hf)


def ep12():
    """«أبو نومة يصحى» (finale): true-speed 8 s shots, freeze 24-26, chalk close-up with the last lesson, then a thank-you
    in place of the teaser. Shot C shows Sari's shop across the street; its sign is painted «سريع»."""
    hf = O + '/abu-nouma-ep12/hf'
    SB = (728, 268, 1046, 398)
    qA = [(76, 1272), (318, 1226), (428, 1656), (176, 1784)]
    qC = [(78, 1280), (322, 1224), (434, 1662), (166, 1795)]
    SR = [(862, 584), (1052, 573), (863, 630)]

    def sari(pid):
        return paint_quad(pid, SR, [('سريع', 40)], 190, 46, color='#3a1d08')

    def todo(sfx):
        return [dict(id='a0' + sfx, text='اليوم:', top=30, size=50), dict(id='a1' + sfx, text='صاحي!', top=100, size=70, cls='y'),
                dict(id='a2' + sfx, text='نظّف', top=230, size=50), dict(id='a3' + sfx, text='حسب', top=310, size=50),
                dict(id='a4' + sfx, text='لا دين!', top=390, size=54, cls='r')]

    def math(sfx):
        return [dict(id='m0' + sfx, text='الطابور:', top=20, size=46), dict(id='m1' + sfx, text='عند أبو نومة!', top=85, size=40),
                dict(id='m2' + sfx, text='وسريع؟', top=175, size=50), dict(id='m3' + sfx, text='يغار!', top=245, size=84, cls='r'),
                dict(id='m4' + sfx, text='الطابور رجع!', top=375, size=44, cls='y')]
    js = []
    body = f"""      <video id="base" class="full" src="media/base.mp4" muted playsinline data-start="0" data-duration="24" data-track-index="0"></video>
      <audio id="mix" src="media/mix.wav" data-start="0" data-duration="44.6" data-track-index="40" data-volume="1"></audio>
      <div id="LA" class="layer clip" data-start="0" data-duration="8" data-track-index="2">{sign_html('sga', SB)}{quad_html('cqA', qA, todo('A'), W=250, H=525)}</div>
      <div id="LB" class="layer clip" data-start="8" data-duration="8" data-track-index="2">{sign_html('sgb', SB, color='#33200f')}{quad_html('cqB', qA, todo('B'), W=250, H=525)}</div>
      <div id="LC" class="layer clip" data-start="16" data-duration="8" data-track-index="2">{sign_html('sgc', SB)}{sari('srC')}{quad_html('cqC', qC, math('C'), W=250, H=525)}</div>
      <div id="fzw" class="wrap clip" data-start="24" data-duration="2.0" data-track-index="1">
        <div id="fz" style="position:absolute; inset:0;">
          <img class="fzi" src="media/freezeC.png" alt="" />
          <div class="layer">{sign_html('sgf', SB)}{sari('srF')}{quad_html('cqF', qC, math('F'), W=250, H=525)}</div>
        </div>
      </div>
"""
    for i, t, d in [('a0A', 0.95, 0.5), ('a1A', 1.7, 0.6), ('a2A', 3.1, 0.5), ('a3A', 4.45, 0.5), ('a4A', 6.9, 0.6),
                    ('m0C', 17.5, 0.5), ('m1C', 18.5, 0.8), ('m2C', 19.75, 0.5), ('m3C', 22.1, 0.5), ('m4F', 24.15, 0.9)]:
        write_line(js, '#' + i, t, d)
    js.append('      tl.set("#m4C", { opacity: 0 }, 16);')
    js.append('      tl.fromTo("#fz", { scale: 1, transformOrigin: "24% 72%" }, { scale: 1.3, duration: 2.0, ease: "power2.out" }, 24);')
    lesson = [('l0', 'يا تاجر…', 360, 84, '', 26.65, 0.6), ('l1', 'الغلط مو عيب…', 500, 100, '', 27.8, 1.0),
              ('l2', 'العيب إنك تكمّل فيه!', 660, 86, 'r', 29.3, 1.5), ('l3', 'والصحوة تجي متأخرة…', 860, 88, '', 31.45, 1.3),
              ('l4', 'بس تجي!', 1010, 140, 'y', 33.25, 0.6)]
    thanks = [('t1', 'شكراً لمتابعتكم…', 480, 96, '', 35.95, 1.2), ('t2', 'صالون أبو نومة', 640, 110, 'y', 37.3, 0.9),
              ('t3', 'تابعونا…', 840, 100, '', 38.8, 0.6), ('t4', 'والجاي أحلى!', 990, 120, 'y', 39.8, 0.9)]
    h, j = chalk_closeup('cb2', 26.0, 18.6, lesson, thanks, 35.2, underline=('u1', 330, 1185, 420, 33.95))
    body += h + '\n'; js += j
    css = '      .r { color: rgba(255,118,96,0.97) !important; }\n      #srC, #srF { opacity: 0.9; filter: url(#paint) blur(0.5px) !important; }'
    finish(hf, 'صالون أبو نومة - الحلقة 12', 44.6, body, js, extra_css=css)
    print('ep12 ok', hf)


if __name__ == '__main__':
    for name in sys.argv[1:]:
        globals()[name]()
