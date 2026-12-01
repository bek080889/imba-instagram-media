"""Glass style (style 05) for IMBA Studio: brand logo, gradient orbs, blur, glassmorphism.
Reuses the post content from build_style02_editorial_light.py and re-themes it."""
import os, re, sys, json

SRC = sys.argv[1]          # path to build_style02_editorial_light.py
OUT = sys.argv[2]          # output dir
LOGO = open(sys.argv[3]).read()   # white logo svg

src = open(SRC).read()

CSS = r"""
:root{--bg:#05080d;--ink:#f2f5f8;--mute:#8ea0b3;--rule:rgba(255,255,255,.14);--ox:#41b6ff;--card:rgba(255,255,255,.06);--blue:#0C8ED8}
*{box-sizing:border-box;margin:0;padding:0}
body{background:#222;font-family:'Inter',sans-serif;color:var(--ink)}
.slide{width:1080px;height:1350px;background:var(--bg);position:relative;overflow:hidden;margin:20px;isolation:isolate}
.orb{position:absolute;border-radius:50%;filter:blur(90px);z-index:-1}
.paper{position:absolute;inset:0;opacity:.18;pointer-events:none;z-index:0;
 background-image:radial-gradient(rgba(255,255,255,.35) 1px,transparent 1px);background-size:3px 3px;mix-blend-mode:overlay}
.top,.bot{position:absolute;left:72px;right:72px;display:flex;justify-content:space-between;align-items:center;
 font-size:20px;letter-spacing:.22em;text-transform:uppercase;color:var(--mute);z-index:2}
.top{top:52px}
.bot{bottom:52px}
.logo svg{height:74px;width:auto;display:block}
.chip{padding:12px 22px;border-radius:999px;background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.16);
 backdrop-filter:blur(18px);-webkit-backdrop-filter:blur(18px);color:#dce6f0}
.num{font-family:'DejaVu Sans Mono';letter-spacing:.08em}
.body{position:absolute;left:72px;right:72px;top:190px;bottom:140px;display:flex;flex-direction:column;z-index:1}
.kick{font-size:22px;letter-spacing:.24em;text-transform:uppercase;color:var(--ox);font-weight:600;display:flex;align-items:center;gap:14px}
.kick:before{content:'';width:34px;height:2px;background:linear-gradient(90deg,#0C8ED8,#8a7dff)}
h1{font-family:'Inter Display';font-weight:600;letter-spacing:-.04em;line-height:.96}
h2{font-family:'Inter Display';font-weight:600;letter-spacing:-.035em;line-height:1.0;font-size:88px}
em{font-family:'Cardo',serif;font-style:italic;font-weight:400;letter-spacing:-.01em;
 background:linear-gradient(100deg,#9fdcff 0%,#41b6ff 40%,#8a7dff 100%);-webkit-background-clip:text;background-clip:text;color:transparent;padding-right:.08em}
p{font-size:32px;line-height:1.45;color:#c5d0db;font-weight:400}
.small{font-size:25px;color:var(--mute);line-height:1.45}
.rule{height:1px;background:linear-gradient(90deg,rgba(255,255,255,.35),rgba(255,255,255,0));margin:36px 0}
.glass{background:linear-gradient(145deg,rgba(255,255,255,.10),rgba(255,255,255,.03));border:1px solid rgba(255,255,255,.16);
 border-radius:28px;backdrop-filter:blur(26px) saturate(140%);-webkit-backdrop-filter:blur(26px) saturate(140%);
 box-shadow:inset 0 1px 0 rgba(255,255,255,.18),0 30px 60px rgba(0,0,0,.35)}
.item{display:grid;grid-template-columns:96px 1fr;padding:28px 32px;align-items:baseline;border-top:1px solid rgba(255,255,255,.10)}
.item:first-child{border-top:none}
.item .n{font-family:'Cardo';font-style:italic;font-size:50px;color:var(--ox)}
.item .t{font-size:40px;font-weight:500;letter-spacing:-.01em}
.item .d{font-size:26px;color:var(--mute);margin-top:8px;line-height:1.4}
.cap{font-family:'DejaVu Sans Mono';font-size:17px;letter-spacing:.06em;color:var(--mute);text-transform:uppercase}
.frame{border-radius:22px;overflow:hidden;position:relative}
.pill{display:inline-block;border:1px solid rgba(255,255,255,.22);border-radius:999px;padding:16px 32px;font-size:27px;font-weight:500;
 background:rgba(255,255,255,.07);backdrop-filter:blur(18px)}
.cta{display:inline-block;background:linear-gradient(100deg,#0C8ED8,#6d6bff);color:#fff;border-radius:999px;padding:24px 46px;font-size:30px;font-weight:600;
 box-shadow:0 18px 40px rgba(12,142,216,.45),inset 0 1px 0 rgba(255,255,255,.35)}
.big-n{font-family:'Cardo';font-style:italic;color:var(--ox)}
"""

# orb layouts rotate per slide so backgrounds vary
ORBS = [
 [("#0C8ED8", 620, 700, -160, -120, .55), ("#5b3df5", 560, 520, 640, 900, .45)],
 [("#0C8ED8", 520, 520, 700, -80, .5), ("#1fd1c1", 420, 420, -120, 980, .28)],
 [("#5b3df5", 600, 600, -200, 760, .42), ("#0C8ED8", 520, 520, 720, 120, .5)],
 [("#0C8ED8", 760, 560, 160, -260, .45), ("#8a7dff", 420, 420, 760, 1000, .35)],
]

def new_slide(i, n, section, inner):
    orbs = ''.join(f'<div class="orb" style="background:{c};width:{w}px;height:{h}px;left:{x}px;top:{y}px;opacity:{o}"></div>'
                   for c, w, h, x, y, o in ORBS[(i - 1) % len(ORBS)])
    return f"""<section class="slide" id="s{i}">{orbs}<div class="paper"></div>
<div class="top"><span class="logo">{LOGO}</span><span class="chip">{section}</span></div>
<div class="body">{inner}</div>
<div class="bot"><span class="num">{i:02d} / {n:02d}</span><span>{'Swipe →' if i==1 else 'imba studio · post-production'}</span></div></section>"""

# --- re-theme the shared source ---
css_start = src.index('CSS = r"""'); css_end = src.index('"""', css_start + 10) + 3
body = src[:css_start] + 'CSS = ""' + src[css_end:]
HEX = {'#141210': '#eef3f8', '#7a2e2a': '#41b6ff', '#857c72': '#8ea0b3', '#d6cdbf': '#2b3a4a',
       '#ebe4d8': '#0e1722', '#3d3833': '#c5d0db'}
for a, b in HEX.items():
    body = body.replace(a, b)
# glass wrappers: item lists, checklist card, bins panel, structure cells
body = body.replace("return ''.join(f'<div class=\"item\">", "return '<div class=\"glass\">' + ''.join(f'<div class=\"item\">")
body = re.sub(r"(def items\(rows\):\n    return .*?for n, t, d in rows\))", r"\1 + '</div>'", body, flags=re.S)
body = body.replace('<div class="frame" style="background:var(--card)">', '<div class="frame glass">')
body = body.replace('border-top:1.5px solid var(--ink);padding-top:18px', 'padding:26px 28px" class="glass')
body = body.replace('<div style="display:grid;grid-template-columns:1fr 1fr;column-gap:56px;row-gap:46px">',
                    '<div style="display:grid;grid-template-columns:1fr 1fr;gap:22px">')
body = body.replace('if __name__ == "__main__":', 'if False:')
ns = {}
exec(compile(body, 'themed', 'exec'), ns)
ns['slide'] = new_slide
# fix empty structure-grid cells (rendered as empty glass boxes) -> hide
def page(slides):
    html = ''.join(slides).replace('<div style="padding:26px 28px" class="glass">\n<div class="big-n" style="font-size:56px;line-height:1"></div>', '<div style="visibility:hidden">\n<div></div>')
    return f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{html}</body></html>"

meta = {}
for k, fn in ns['POSTS'].items():
    title, slides, cap, alts = fn()
    d = os.path.join(OUT, k); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'slides.html'), 'w').write(page(slides))
    meta[k] = {'title': title, 'n': len(slides), 'caption': cap, 'alts': alts}
json.dump(meta, open(os.path.join(OUT, 'meta.json'), 'w'), indent=1)
print({k: v['n'] for k, v in meta.items()})
