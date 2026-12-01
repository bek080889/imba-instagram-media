"""IMBA Studio carousel style library.

10 visually distinct themes that all share the same semantic slide markup, so any post
content can be rendered in any theme. Every theme carries the IMBA logo (brand/logo_*.svg)
and the brand blue #0C8ED8 somewhere. Gradients/blur/glass are deliberately SUBTLE.

Usage from Python:
    from themes import THEMES, render_html
    html = render_html(theme_name, section_label, [inner_html_slide1, inner_html_slide2, ...])

Semantic classes available inside a slide's inner HTML:
  .kick (small label) · h1 / h2 (headlines, <em> for the accent word) · p · .small · .rule
  .panel (card/list container) · .item > .n / .t / .d (numbered list rows inside .panel)
  .cap (mono caption) · .frame (media box) · .pill · .cta (CTA button) · .big-n
Layout: inner HTML is placed in a flex column (.body); use style="margin-top:auto" to push
blocks to the bottom.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
BRAND = os.path.join(HERE, '..', 'brand')
LOGO = {
    'white': open(os.path.join(BRAND, 'logo_white.svg')).read(),
    'dark': open(os.path.join(BRAND, 'logo_dark.svg')).read(),
}

BASE = r"""
*{box-sizing:border-box;margin:0;padding:0}
body{background:#777;font-family:'Inter',sans-serif}
.slide{width:1080px;height:1350px;position:relative;overflow:hidden;margin:20px;isolation:isolate;background:var(--bg);color:var(--ink)}
.decor{position:absolute;inset:0;z-index:0;pointer-events:none}
.top,.bot{position:absolute;left:76px;right:76px;display:flex;justify-content:space-between;align-items:center;
 font-size:20px;letter-spacing:.22em;text-transform:uppercase;color:var(--mute);z-index:3}
.top{top:54px}.bot{bottom:54px}
.logo svg{height:72px;width:auto;display:block}
.sec{color:var(--mute)}
.num{font-family:'DejaVu Sans Mono';letter-spacing:.08em}
.body{position:absolute;left:76px;right:76px;top:188px;bottom:140px;display:flex;flex-direction:column;z-index:2}
.kick{font-size:22px;letter-spacing:.24em;text-transform:uppercase;color:var(--accent);font-weight:600}
h1,h2{color:var(--ink)}
h2{font-size:90px;line-height:1.02}
em{color:var(--accent)}
p{font-size:32px;line-height:1.45;color:var(--ptext)}
.small{font-size:25px;color:var(--mute);line-height:1.45}
.rule{height:1px;background:var(--rule);margin:36px 0}
.item{display:grid;grid-template-columns:96px 1fr;padding:28px 30px;align-items:baseline;border-top:1px solid var(--rule)}
.panel .item:first-child{border-top:none}
.item .n{font-size:48px;color:var(--accent)}
.item .t{font-size:40px;font-weight:500;letter-spacing:-.01em;color:var(--ink)}
.item .d{font-size:26px;color:var(--mute);margin-top:8px;line-height:1.4}
.cap{font-family:'DejaVu Sans Mono';font-size:17px;letter-spacing:.06em;color:var(--mute);text-transform:uppercase}
.frame{position:relative;overflow:hidden}
.pill{display:inline-block;border:1px solid var(--rule);border-radius:999px;padding:16px 32px;font-size:27px;font-weight:500;color:var(--ink)}
.cta{display:inline-block;border-radius:999px;padding:22px 44px;font-size:30px;font-weight:600;background:var(--ctabg);color:var(--ctafg)}
.big-n{color:var(--accent)}
"""

def orb(color, w, h, x, y, o, blur=130):
    return f'<div style="position:absolute;border-radius:50%;background:{color};width:{w}px;height:{h}px;left:{x}px;top:{y}px;opacity:{o};filter:blur({blur}px)"></div>'

GRAIN = '<div style="position:absolute;inset:0;opacity:.10;background-image:radial-gradient(rgba(255,255,255,.6) 1px,transparent 1px);background-size:3px 3px"></div>'
GRAIN_DARK = '<div style="position:absolute;inset:0;opacity:.25;background-image:radial-gradient(rgba(0,0,0,.07) 1px,transparent 1px);background-size:4px 4px"></div>'

# ---------------------------------------------------------------------------
# Each theme: vars (CSS custom props), css (extra rules), logo variant, decor(i) -> html,
# pal (hex used by shared SVG/inline visuals: ink, accent, mute, rule, card, ptext)
# ---------------------------------------------------------------------------
THEMES = {}

def theme(name, **kw):
    THEMES[name] = kw

# 1 — Midnight Glass: deep navy, very soft blue orbs, frosted glass cards
theme('midnight_glass', label='Midnight Glass', logo='white',
  vars=dict(bg='#070a0f', ink='#eef2f6', accent='#5aa9d8', mute='#7f8fa0', rule='rgba(255,255,255,.12)', ptext='#bfc9d3', ctabg='#0C8ED8', ctafg='#fff'),
  css="""h1,h2{font-family:'Inter Display';font-weight:600;letter-spacing:-.04em;line-height:.97}
em{font-family:'Cardo';font-style:italic;font-weight:400;letter-spacing:-.01em;color:#8cc3e4}
.panel,.frame.glass{background:linear-gradient(150deg,rgba(255,255,255,.07),rgba(255,255,255,.02));border:1px solid rgba(255,255,255,.12);border-radius:26px;backdrop-filter:blur(24px);box-shadow:inset 0 1px 0 rgba(255,255,255,.10)}
.item .n{font-family:'Cardo';font-style:italic}
.sec{padding:11px 20px;border:1px solid rgba(255,255,255,.14);border-radius:999px;background:rgba(255,255,255,.04)}""",
  decor=lambda i: orb('#0C8ED8', 640, 620, [-220, 600, -160, 520][i % 4], [-200, -160, 820, 900][i % 4], .20) +
                  orb('#2b3a7a', 560, 560, [620, -200, 640, -180][i % 4], [880, 820, -120, -60][i % 4], .22) + GRAIN,
  pal=dict(ink='#eef2f6', accent='#5aa9d8', mute='#7f8fa0', rule='#243140', card='#0d141d', ptext='#bfc9d3'))

# 2 — Frost Light: pale grey-blue, pastel mesh, white frosted cards, dark logo
theme('frost_light', label='Frost Light', logo='dark',
  vars=dict(bg='#eef1f4', ink='#0f1720', accent='#0C8ED8', mute='#6b7785', rule='rgba(15,23,32,.12)', ptext='#3b4652', ctabg='#0f1720', ctafg='#fff'),
  css="""h1,h2{font-family:'Inter Display';font-weight:600;letter-spacing:-.045em;line-height:.97}
em{font-style:normal;color:#0C8ED8}
.panel,.frame.glass{background:rgba(255,255,255,.55);border:1px solid rgba(255,255,255,.9);border-radius:28px;backdrop-filter:blur(22px);box-shadow:0 20px 50px rgba(15,23,32,.08)}
.item .n{font-family:'DejaVu Sans Mono';font-size:28px}
.kick{color:#0f1720}.kick:before{content:'● ';color:#0C8ED8}""",
  decor=lambda i: orb('#bfdcf0', 700, 600, [-200, 560, 500, -150][i % 4], [-150, -100, 850, 800][i % 4], .8, 110) +
                  orb('#d9d3ec', 600, 560, [600, -160, -200, 560][i % 4], [800, 760, -120, -140][i % 4], .7, 110),
  pal=dict(ink='#0f1720', accent='#0C8ED8', mute='#6b7785', rule='#d4dbe2', card='#ffffff', ptext='#3b4652'))

# 3 — Editorial Cream: magazine serif, cream paper, oxblood + small brand-blue rule
theme('editorial_cream', label='Editorial Cream', logo='dark',
  vars=dict(bg='#f3eee6', ink='#141210', accent='#7a2e2a', mute='#857c72', rule='#d6cdbf', ptext='#3d3833', ctabg='#141210', ctafg='#f3eee6'),
  css="""h1,h2{font-family:'Cardo',serif;font-weight:400;letter-spacing:-.025em;line-height:1.0}
em{font-style:italic}
.top{padding-bottom:20px;border-bottom:1.5px solid #141210}.bot{padding-top:20px;border-top:1px solid #d6cdbf}
.top:after{content:'';position:absolute;left:0;bottom:-1.5px;width:90px;height:3px;background:#0C8ED8}
.panel .item{padding-left:0;padding-right:0}.panel{border-top:1px solid #d6cdbf;border-bottom:1px solid #d6cdbf}
.item .n{font-family:'Cardo';font-style:italic}
.frame.glass{background:#ebe4d8}""",
  decor=lambda i: GRAIN_DARK,
  pal=dict(ink='#141210', accent='#7a2e2a', mute='#857c72', rule='#d6cdbf', card='#ebe4d8', ptext='#3d3833'))

# 4 — Cinema Amber: near-black, muted amber, viewfinder corners, timecode feel
theme('cinema_amber', label='Cinema Amber', logo='white',
  vars=dict(bg='#0d0c0b', ink='#efe8dc', accent='#d19a4c', mute='#8d857a', rule='#2a2724', ptext='#cfc7ba', ctabg='#efe8dc', ctafg='#0d0c0b'),
  css="""h1,h2{font-family:'Inter Display';font-weight:600;letter-spacing:-.035em;line-height:.97}
em{font-family:'Cardo';font-style:italic;font-weight:400}
.panel .item{padding-left:0;padding-right:0}.panel{border-top:1px solid #2a2724;border-bottom:1px solid #2a2724}
.item .n{font-family:'Cardo';font-style:italic}
.frame.glass{background:#171513;border:1px solid #2a2724;border-radius:6px}
.sec:before{content:'● ';color:#d19a4c}""",
  decor=lambda i: ''.join(f'<div style="position:absolute;{p};width:40px;height:40px;border-color:#efe8dc;opacity:.45;{b}"></div>' for p, b in [
      ('top:130px;left:40px', 'border-top:2px solid;border-left:2px solid'), ('top:130px;right:40px', 'border-top:2px solid;border-right:2px solid'),
      ('bottom:120px;left:40px', 'border-bottom:2px solid;border-left:2px solid'), ('bottom:120px;right:40px', 'border-bottom:2px solid;border-right:2px solid')]) +
      orb('#d19a4c', 520, 420, 700, 1000, .07, 140) + GRAIN,
  pal=dict(ink='#efe8dc', accent='#d19a4c', mute='#8d857a', rule='#2a2724', card='#171513', ptext='#cfc7ba'))

# 5 — Deep Brand Blue: muted blue field (not neon), white type, bold Montserrat
theme('deep_blue', label='Deep Brand Blue', logo='white',
  vars=dict(bg='#0b3550', ink='#ffffff', accent='#a9d6f0', mute='#8fb3c9', rule='rgba(255,255,255,.18)', ptext='#d6e6f0', ctabg='#ffffff', ctafg='#0b3550'),
  css="""h1,h2{font-family:'Montserrat';font-weight:800;letter-spacing:-.035em;line-height:1.0;zoom:.86}
em{font-style:normal;color:#a9d6f0}
.panel,.frame.glass{background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.16);border-radius:20px;backdrop-filter:blur(16px)}
.item .n{font-family:'Montserrat';font-weight:800;font-size:40px}
.kick{color:#a9d6f0}""",
  decor=lambda i: '<div style="position:absolute;inset:0;background:linear-gradient(160deg,#0e4566 0%,#0b3550 45%,#082638 100%)"></div>' +
                  orb('#0C8ED8', 600, 600, [560, -200, 600, -180][i % 4], [-220, 900, 860, -200][i % 4], .25, 140) + GRAIN,
  pal=dict(ink='#ffffff', accent='#a9d6f0', mute='#8fb3c9', rule='#2c5875', card='#0e4060', ptext='#d6e6f0'))

# 6 — Film Noir: pure black, film-strip perforations, condensed Anton caps
theme('film_noir', label='Film Noir', logo='white',
  vars=dict(bg='#050505', ink='#f1ede6', accent='#7fb8da', mute='#86817a', rule='#262626', ptext='#cbc6be', ctabg='#f1ede6', ctafg='#050505'),
  css="""h1,h2{font-family:'Anton';font-weight:400;text-transform:uppercase;letter-spacing:.005em;line-height:1.02}
em{font-family:'Anton';font-style:normal;color:#7fb8da}
.body{left:110px;right:110px}.top,.bot{left:110px;right:110px}
.panel .item{padding-left:0;padding-right:0}.panel{border-top:1px solid #262626;border-bottom:1px solid #262626}
.item .n{font-family:'Anton';font-size:44px}
.frame.glass{background:#111;border:1px solid #262626}""",
  decor=lambda i: ''.join(
      f'<div style="position:absolute;{side}:0;top:0;bottom:0;width:58px;background:#111;display:flex;flex-direction:column;justify-content:space-around;align-items:center">'
      + ''.join('<span style="width:24px;height:34px;border-radius:5px;background:#050505;display:block"></span>' for _ in range(16)) + '</div>'
      for side in ('left', 'right')) + GRAIN,
  pal=dict(ink='#f1ede6', accent='#7fb8da', mute='#86817a', rule='#262626', card='#111111', ptext='#cbc6be'))

# 7 — Blueprint: slate with editing-grid lines, mono labels, dashed panels
theme('blueprint', label='Blueprint Grid', logo='white',
  vars=dict(bg='#0e141b', ink='#e7eef5', accent='#63bfe0', mute='#7d8b99', rule='rgba(99,191,224,.22)', ptext='#b9c6d2', ctabg='#63bfe0', ctafg='#0e141b'),
  css="""h1,h2{font-family:'DM Sans';font-weight:700;letter-spacing:-.035em;line-height:1.0}
em{font-style:normal;color:#63bfe0}
.kick{font-family:'DejaVu Sans Mono';font-weight:400;letter-spacing:.12em}.kick:before{content:'[ ';}.kick:after{content:' ]'}
.panel,.frame.glass{border:1.5px dashed rgba(99,191,224,.45);border-radius:10px;background:rgba(14,20,27,.7)}
.item .n{font-family:'DejaVu Sans Mono';font-size:30px}""",
  decor=lambda i: '<div style="position:absolute;inset:0;background-image:linear-gradient(rgba(99,191,224,.07) 1px,transparent 1px),linear-gradient(90deg,rgba(99,191,224,.07) 1px,transparent 1px);background-size:54px 54px"></div>'
                  + orb('#0C8ED8', 500, 500, 640, -160, .12, 140),
  pal=dict(ink='#e7eef5', accent='#63bfe0', mute='#7d8b99', rule='#22313f', card='#121b24', ptext='#b9c6d2'))

# 8 — Warm Sand: beige, terracotta accent, Lora serif, CENTERED layout
theme('warm_sand', label='Warm Sand', logo='dark',
  vars=dict(bg='#e8dfd3', ink='#2a211b', accent='#a65a3c', mute='#8a7b6d', rule='rgba(42,33,27,.15)', ptext='#4a3f36', ctabg='#2a211b', ctafg='#e8dfd3'),
  css="""h1,h2{font-family:'Lora';font-weight:500;letter-spacing:-.03em;line-height:1.02}
em{font-style:italic}
.body{text-align:center;align-items:center}.body>*{max-width:100%}
.panel,.frame.glass{background:rgba(255,255,255,.35);border:1px solid rgba(255,255,255,.6);border-radius:30px;backdrop-filter:blur(18px);text-align:left}
.item .n{font-family:'Lora';font-style:italic}""",
  decor=lambda i: orb('#d9a88c', 640, 560, [600, -220, 560, -200][i % 4], [-180, 880, 900, -160][i % 4], .35, 140) + GRAIN_DARK,
  pal=dict(ink='#2a211b', accent='#a65a3c', mute='#8a7b6d', rule='#cdbfae', card='#f1e9df', ptext='#4a3f36'))

# 9 — Mono Minimal: white, black, giant outlined slide number, blue underline accent
theme('mono_minimal', label='Mono Minimal', logo='dark',
  vars=dict(bg='#f8f8f7', ink='#0b0b0b', accent='#0C8ED8', mute='#7a7a7a', rule='#e2e2e0', ptext='#333333', ctabg='#0b0b0b', ctafg='#ffffff'),
  css="""h1,h2{font-family:'Inter Display';font-weight:700;letter-spacing:-.05em;line-height:.95}
em{font-style:normal;color:#0b0b0b;background:linear-gradient(transparent 82%,rgba(12,142,216,.55) 82%)}
.kick{color:#0b0b0b}
.panel .item{padding-left:0;padding-right:0}.panel{border-top:2px solid #0b0b0b}
.item .n{font-family:'Inter Display';font-weight:700;font-size:40px;color:#0C8ED8}
.frame.glass{background:#efefed}""",
  decor=lambda i: f'<div style="position:absolute;right:-30px;bottom:60px;font-family:Inter Display;font-weight:800;font-size:520px;line-height:1;color:transparent;-webkit-text-stroke:2px #e6e6e3;letter-spacing:-.06em">{i+1:02d}</div>',
  pal=dict(ink='#0b0b0b', accent='#0C8ED8', mute='#7a7a7a', rule='#e2e2e0', card='#efefed', ptext='#333333'))

# 10 — Dusk: muted plum-to-navy, lavender accent, Poppins, soft glass
theme('dusk', label='Dusk', logo='white',
  vars=dict(bg='#141220', ink='#f1eef6', accent='#b9a3d9', mute='#8c87a0', rule='rgba(255,255,255,.12)', ptext='#cdc8da', ctabg='#f1eef6', ctafg='#141220'),
  css="""h1,h2{font-family:'Poppins';font-weight:500;letter-spacing:-.04em;line-height:1.02;zoom:.9}
em{font-style:normal;color:#b9a3d9}
.panel,.frame.glass{background:rgba(255,255,255,.05);border:1px solid rgba(255,255,255,.10);border-radius:24px;backdrop-filter:blur(20px)}
.item .n{font-family:'Poppins';font-size:36px}""",
  decor=lambda i: '<div style="position:absolute;inset:0;background:linear-gradient(170deg,#1b1628 0%,#141220 50%,#0c1220 100%)"></div>'
                  + orb('#6a4f8f', 600, 600, [-200, 600, 560, -180][i % 4], [-200, 900, -180, 880][i % 4], .22, 140)
                  + orb('#0C8ED8', 420, 420, [640, -120, -140, 640][i % 4], [940, -100, 900, -80][i % 4], .12, 140) + GRAIN,
  pal=dict(ink='#f1eef6', accent='#b9a3d9', mute='#8c87a0', rule='#2a2638', card='#1b1828', ptext='#cdc8da'))


def css_for(name):
    t = THEMES[name]
    v = ';'.join(f'--{k}:{val}' for k, val in t['vars'].items())
    return BASE + f':root{{{v}}}\n' + t['css']


def slide_html(name, i, n, section, inner):
    t = THEMES[name]
    return f"""<section class="slide" id="s{i}"><div class="decor">{t['decor'](i - 1)}</div>
<div class="top"><span class="logo">{LOGO[t['logo']]}</span><span class="sec">{section}</span></div>
<div class="body">{inner}</div>
<div class="bot"><span class="num">{i:02d} / {n:02d}</span><span>{'Swipe →' if i == 1 else 'imba studio · post-production'}</span></div></section>"""


def render_html(name, section, inners):
    n = len(inners)
    slides = ''.join(slide_html(name, i + 1, n, section, inner) for i, inner in enumerate(inners))
    return f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{css_for(name)}</style></head><body>{slides}</body></html>"
