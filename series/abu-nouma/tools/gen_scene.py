"""Generate a HyperFrames composition where ALL Arabic text lives inside the scene (chalk / paint / ink)."""
import json


def quad_matrix(tl, tr, bl, W, H):
    a = ((tr[0] - tl[0]) / W, (tr[1] - tl[1]) / W)
    c = ((bl[0] - tl[0]) / H, (bl[1] - tl[1]) / H)
    return f"matrix({a[0]:.5f},{a[1]:.5f},{c[0]:.5f},{c[1]:.5f},{tl[0]:.2f},{tl[1]:.2f})"


HEAD = '''<!doctype html>
<html lang="ar" dir="rtl">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <title>{title}</title>
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
    <style>
      @font-face {{ font-family: "Lalezar"; src: url("fonts/Lalezar-400-arabic.woff2") format("woff2"); unicode-range: U+0600-06FF, U+FB50-FDFF, U+FE70-FEFC, U+200C-200F, U+2026; }}
      @font-face {{ font-family: "Lalezar"; src: url("fonts/Lalezar-400-latin.woff2") format("woff2"); unicode-range: U+0000-00FF; }}
      @font-face {{ font-family: "Ruq"; src: url("fonts/ArefRuqaa-700-arabic.woff2") format("woff2"); font-weight: 700; unicode-range: U+0600-06FF, U+FB50-FDFF, U+FE70-FEFC, U+200C-200F, U+2026; }}
      @font-face {{ font-family: "Ruq"; src: url("fonts/ArefRuqaa-700-latin.woff2") format("woff2"); font-weight: 700; unicode-range: U+0000-00FF; }}
      body {{ margin: 0; background: #000; }}
      #root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; }}
      .full {{ position: absolute; top: 0; left: 0; width: 1080px; height: 1920px; object-fit: cover; }}
      .wrap {{ position: absolute; inset: 0; overflow: hidden; }}
      .wrap > img, .fzi {{ position: absolute; top: 0; left: 0; width: 1080px; height: 1920px; display: block; }}
      .layer {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; transform-origin: 0 0; }}
      .quad {{ position: absolute; left: 0; top: 0; transform-origin: 0 0; }}
      .qline {{ position: absolute; left: 0; display: block; text-align: center; font-family: "Ruq", serif; font-weight: 700; color: rgba(246,246,240,0.9); filter: url(#chalk); line-height: 1.2; }}
      .paint {{ position: absolute; display: flex; flex-direction: column; align-items: center; justify-content: center; filter: url(#paint); }}
      .paint span {{ display: block; font-family: "Lalezar", sans-serif; line-height: 1.05; text-align: center; }}
      .ch {{ position: absolute; left: 150px; width: 780px; display: block; text-align: center; font-family: "Ruq", serif; font-weight: 700;
             color: rgba(246,246,240,0.9); filter: url(#chalk); line-height: 1.2; }}
      .y {{ color: rgba(255,214,120,0.92) !important; }}
      .uline {{ position: absolute; display: block; height: 10px; border-radius: 6px; background: rgba(255,214,120,0.85); filter: url(#chalk); }}
{extra_css}
    </style>
  </head>
  <body>
    <svg width="0" height="0" style="position:absolute">
      <filter id="chalk" x="-5%" y="-10%" width="110%" height="120%">
        <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="3" result="n"/>
        <feDisplacementMap in="SourceGraphic" in2="n" scale="4" xChannelSelector="R" yChannelSelector="G" result="d"/>
        <feTurbulence type="fractalNoise" baseFrequency="1.6" numOctaves="1" seed="7" result="n2"/>
        <feColorMatrix in="n2" type="matrix" values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 -2.2 1.7" result="mask"/>
        <feComposite in="d" in2="mask" operator="in" result="t"/>
        <feGaussianBlur in="t" stdDeviation="0.5"/>
      </filter>
      <filter id="paint" x="-5%" y="-5%" width="110%" height="110%">
        <feTurbulence type="fractalNoise" baseFrequency="0.05 0.6" numOctaves="3" seed="11" result="g"/>
        <feColorMatrix in="g" type="matrix" values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 -1.6 1.45" result="m"/>
        <feComposite in="SourceGraphic" in2="m" operator="in" result="p"/>
        <feTurbulence type="fractalNoise" baseFrequency="0.7" numOctaves="1" seed="5" result="n"/>
        <feDisplacementMap in="p" in2="n" scale="3" xChannelSelector="R" yChannelSelector="G"/>
      </filter>
    </svg>
    <div id="root" data-composition-id="main" data-width="1080" data-height="1920" data-duration="{dur}">
'''


def quad_html(qid, quad, lines, W=260, H=540):
    """lines: list of dict(id,text,top,size,cls)"""
    m = quad_matrix(quad[0], quad[1], quad[3], W, H)
    inner = ''.join(f'<span id="{l["id"]}" class="qline {l.get("cls","")}" style="top:{l["top"]}px; width:{W}px; font-size:{l["size"]}px;">{l["text"]}</span>' for l in lines)
    return f'<div id="{qid}" class="quad" style="width:{W}px; height:{H}px; transform:{m};">{inner}</div>'


def sign_html(sid, box, color='#2a1203', l1='صالون', l2='أبو نومة', s1=60, s2=54):
    x0, y0, x1, y1 = box
    return (f'<div id="{sid}" class="paint" style="left:{x0}px; top:{y0}px; width:{x1-x0}px; height:{y1-y0}px;">'
            f'<span style="font-size:{s1}px; color:{color};">{l1}</span><span style="font-size:{s2}px; color:{color};">{l2}</span></div>')


def track_js(target, tr, offset=0.0):
    """tr: list of (t,a,b,tx,ty) -> gsap keyframes on a .layer with origin 0 0"""
    import math
    js = []
    for i, (t, a, b, tx, ty) in enumerate(tr):
        s = math.hypot(a, b); rot = math.degrees(math.atan2(b, a))
        if i == 0:
            js.append(f'      tl.set("{target}", {{ x: {tx}, y: {ty}, scale: {s:.5f}, rotation: {rot:.4f} }}, {round(t+offset,2)});')
        else:
            js.append(f'      tl.to("{target}", {{ x: {tx}, y: {ty}, scale: {s:.5f}, rotation: {rot:.4f}, duration: 0.1, ease: "none" }}, {round(t+offset-0.1,2)});')
    return '\n'.join(js) + '\n'


def final_transform(tr):
    import math
    t, a, b, tx, ty = tr[-1]
    s = math.hypot(a, b); rot = math.degrees(math.atan2(b, a))
    return f"translate({tx}px,{ty}px) rotate({rot:.4f}deg) scale({s:.5f})"
