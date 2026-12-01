"""Render the post content defined in a content module (e.g. build_style02_editorial_light.py,
which defines POSTS = {"02": post02, ...}) in any theme from themes.py.

python3 tools/render_themed.py <content_module.py> <post_key> <theme_name> <out_dir>
Writes <out_dir>/slides.html and prints the slide count; then render with tools/render.py.
"""
import os, re, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from themes import THEMES, render_html

SRC_PALETTE = {'ink': '#141210', 'accent': '#7a2e2a', 'mute': '#857c72', 'rule': '#d6cdbf', 'card': '#ebe4d8', 'ptext': '#3d3833'}


def load_posts(src_path, theme):
    src = open(src_path).read()
    s = src.index('CSS = r"""'); e = src.index('"""', s + 10) + 3
    body = src[:s] + 'CSS = ""' + src[e:]
    pal = THEMES[theme]['pal']
    for k, old in SRC_PALETTE.items():
        body = body.replace(old, pal[k])
    # semantic containers
    body = re.sub(r"(def items\(rows\):\n    return )(.*?for n, t, d in rows\))", r"\1'<div class=\"panel\">' + \2 + '</div>'", body, flags=re.S)
    body = body.replace('<div class="frame" style="background:var(--card)">', '<div class="frame glass">')
    body = body.replace(f'border-top:1.5px solid {pal["ink"]};padding-top:18px', 'padding:24px 26px" class="panel')
    body = body.replace('<div style="display:grid;grid-template-columns:1fr 1fr;column-gap:56px;row-gap:46px">',
                        '<div style="display:grid;grid-template-columns:1fr 1fr;gap:20px">')
    body = body.replace('if __name__ == "__main__":', 'if False:')
    ns = {}
    exec(compile(body, src_path, 'exec'), ns)
    captured = {}

    def fake_slide(i, n, section, inner):
        captured.setdefault('section', section)
        return inner
    ns['slide'] = fake_slide
    return ns, captured


def build(src_path, key, theme):
    ns, cap = load_posts(src_path, theme)
    title, inners, caption, alts = ns['POSTS'][key]()
    # hide empty structure-grid cells
    inners = [x.replace('<div style="padding:24px 26px" class="panel">\n<div class="big-n" style="font-size:56px;line-height:1"></div>',
                        '<div style="visibility:hidden">\n<div></div>') for x in inners]
    return render_html(theme, cap['section'], inners), dict(title=title, n=len(inners), caption=caption, alts=alts, theme=theme)


if __name__ == '__main__':
    src, key, theme, out = sys.argv[1:5]
    os.makedirs(out, exist_ok=True)
    html, meta = build(src, key, theme)
    open(os.path.join(out, 'slides.html'), 'w').write(html)
    json.dump(meta, open(os.path.join(out, 'meta.json'), 'w'), indent=1)
    print(meta['n'])
