"""Editorial Light carousel builder for IMBA Studio (posts 02-05)."""
import os, sys

CSS = r"""
:root{--bg:#f3eee6;--ink:#141210;--mute:#857c72;--rule:#d6cdbf;--ox:#7a2e2a;--card:#ebe4d8}
*{box-sizing:border-box;margin:0;padding:0}
body{background:#999;font-family:'Inter',sans-serif;color:var(--ink)}
.slide{width:1080px;height:1350px;background:var(--bg);position:relative;overflow:hidden;margin:20px}
.paper{position:absolute;inset:0;opacity:.35;pointer-events:none;
 background-image:radial-gradient(rgba(0,0,0,.06) 1px,transparent 1px);background-size:4px 4px}
.top,.bot{position:absolute;left:88px;right:88px;display:flex;justify-content:space-between;align-items:center;
 font-size:21px;letter-spacing:.2em;text-transform:uppercase;color:var(--mute)}
.top{top:60px;padding-bottom:22px;border-bottom:1.5px solid var(--ink)}
.bot{bottom:58px;padding-top:22px;border-top:1px solid var(--rule)}
.brand{color:var(--ink);font-weight:600;letter-spacing:.32em}
.num{font-family:'DejaVu Sans Mono';letter-spacing:.08em}
.body{position:absolute;left:88px;right:88px;top:170px;bottom:150px;display:flex;flex-direction:column}
.kick{font-size:23px;letter-spacing:.24em;text-transform:uppercase;color:var(--ox);font-weight:600}
.serif{font-family:'Cardo',serif;font-weight:400}
h1{font-family:'Cardo',serif;font-weight:400;letter-spacing:-.025em;line-height:.98}
h2{font-family:'Cardo',serif;font-weight:400;letter-spacing:-.02em;line-height:1.02;font-size:96px}
em{font-style:italic;color:var(--ox)}
p{font-size:33px;line-height:1.45;color:#3d3833;font-weight:400}
.small{font-size:26px;color:var(--mute);line-height:1.45}
.rule{height:1.5px;background:var(--ink);margin:36px 0}
.cols{display:grid;grid-template-columns:1fr 1fr;gap:40px}
.item{display:grid;grid-template-columns:96px 1fr;padding:30px 0;border-top:1px solid var(--rule);align-items:baseline}
.item:last-child{border-bottom:1px solid var(--rule)}
.item .n{font-family:'Cardo';font-style:italic;font-size:52px;color:var(--ox)}
.item .t{font-size:42px;font-weight:500;letter-spacing:-.01em}
.item .d{font-size:27px;color:var(--mute);margin-top:8px;line-height:1.4}
.cap{font-family:'DejaVu Sans Mono';font-size:17px;letter-spacing:.06em;color:var(--mute);text-transform:uppercase}
.frame{border-radius:4px;overflow:hidden;position:relative}
.pill{display:inline-block;border:1.5px solid var(--ink);border-radius:999px;padding:14px 30px;font-size:28px;font-weight:500}
.cta{display:inline-block;background:var(--ink);color:var(--bg);border-radius:999px;padding:22px 42px;font-size:30px;font-weight:600}
.big-n{font-family:'Cardo';font-style:italic;color:var(--ox)}
"""

def page(slides):
    return f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{''.join(slides)}</body></html>"

def slide(i, n, section, inner):
    return f"""<section class="slide" id="s{i}"><div class="paper"></div>
<div class="top"><span class="brand">IMBA STUDIO</span><span>{section}</span></div>
<div class="body">{inner}</div>
<div class="bot"><span class="num">{i:02d} / {n:02d}</span><span>{'Swipe →' if i==1 else 'Notes on post-production'}</span></div></section>"""

# ---------- visuals ----------
def split_frame(h=470):
    return f"""<div class="frame" style="height:{h}px;display:grid;grid-template-columns:1fr 1fr">
 <div style="background:linear-gradient(160deg,#8f8c86 0%,#76736e 55%,#62605c 100%);position:relative">
  <div style="position:absolute;left:34%;top:30%;width:150px;height:190px;border-radius:50%;background:radial-gradient(circle at 45% 40%,#aaa49b,#8f8a82)"></div>
  <span class="cap" style="position:absolute;left:22px;top:20px;color:#e9e6e0">Log · as shot</span></div>
 <div style="background:linear-gradient(160deg,#3a2a20 0%,#20160f 60%,#0f0b08 100%);position:relative">
  <div style="position:absolute;left:34%;top:30%;width:150px;height:190px;border-radius:50%;background:radial-gradient(circle at 45% 40%,#e7b896,#b67c5b)"></div>
  <div style="position:absolute;inset:0;background:radial-gradient(70% 60% at 70% 20%,rgba(255,196,140,.25),transparent)"></div>
  <span class="cap" style="position:absolute;left:22px;top:20px;color:#f3e2c8">Graded</span></div>
</div>"""

def vectorscope():
    import math
    ticks = ''.join(
        f'<line x1="{250+math.cos(math.radians(a))*200:.1f}" y1="{250-math.sin(math.radians(a))*200:.1f}" x2="{250+math.cos(math.radians(a))*215:.1f}" y2="{250-math.sin(math.radians(a))*215:.1f}" stroke="#857c72" stroke-width="2"/>'
        for a in range(0, 360, 15))
    # skin tone line ~123 deg (upper-left), drawn from center
    a = math.radians(123)
    sx, sy = 250 + math.cos(a)*215, 250 - math.sin(a)*215
    dots = ''.join(
        f'<circle cx="{250+math.cos(a+d)*r:.1f}" cy="{250-math.sin(a+d)*r:.1f}" r="3" fill="#7a2e2a" opacity=".55"/>'
        for d, r in [(-.05,60),(.03,75),(0,90),(-.02,105),(.04,118),(-.03,130),(.01,82),(.02,98),(-.04,112),(0,70),(.05,124),(-.01,140),(.02,66),(-.03,94),(.0,150)])
    return f"""<svg viewBox="0 0 500 500" width="460" height="460">
<circle cx="250" cy="250" r="215" fill="#ebe4d8" stroke="#141210" stroke-width="2"/>
<circle cx="250" cy="250" r="140" fill="none" stroke="#d6cdbf" stroke-width="1.5"/>
<circle cx="250" cy="250" r="70" fill="none" stroke="#d6cdbf" stroke-width="1.5"/>
<line x1="35" y1="250" x2="465" y2="250" stroke="#d6cdbf" stroke-width="1.5"/>
<line x1="250" y1="35" x2="250" y2="465" stroke="#d6cdbf" stroke-width="1.5"/>
{ticks}
<line x1="250" y1="250" x2="{sx:.1f}" y2="{sy:.1f}" stroke="#7a2e2a" stroke-width="3" stroke-dasharray="10 7"/>
{dots}
<text x="250" y="492" font-family="DejaVu Sans Mono" font-size="18" fill="#7a2e2a" text-anchor="middle">- - SKIN TONE LINE</text>
</svg>"""

def ab_cams():
    def sw(label, cols, note):
        s = ''.join(f'<div style="flex:1;background:{c}"></div>' for c in cols)
        return f"""<div><div class="cap" style="margin-bottom:12px">{label}</div>
<div class="frame" style="height:150px;display:flex">{s}</div><div class="small" style="margin-top:10px">{note}</div></div>"""
    return f"""<div style="display:grid;gap:34px">
{sw('A cam · as shot', ['#d8b49a','#b98d72','#5c4a3e','#2b241f'], 'Warmer, a little magenta.')}
{sw('B cam · as shot', ['#c9b8a3','#a5937e','#4f4a44','#24221f'], 'Cooler, flatter, greener.')}
{sw('A + B · matched', ['#d5b39b','#b48a70','#574739','#27201b'], 'One film, not two cameras.')}
</div>"""

def ten_sec_timeline():
    segs = [("0–2s", "A voice or a sound", 2, "#141210"), ("2–6s", "One real moment, close", 4, "#7a2e2a"), ("6–10s", "Music lifts. Now we're in.", 4, "#857c72")]
    bars = ''.join(f'<div style="flex:{w};background:{c};height:64px;border-radius:3px"></div>' for _,_,w,c in segs)
    labels = ''.join(f'<div style="flex:{w};padding-right:16px"><div class="cap" style="color:var(--ox)">{t}</div><div style="font-size:30px;margin-top:10px;line-height:1.25;font-weight:500">{d}</div></div>' for t,d,w,_ in segs)
    ruler = ''.join(f'<span>00:00:{s:02d}</span>' for s in (0, 2, 4, 6, 8, 10))
    return f"""<div><div class="cap" style="display:flex;justify-content:space-between;margin-bottom:12px">{ruler}</div>
<div style="display:flex;gap:6px">{bars}</div>
<div style="display:flex;gap:6px;margin-top:26px">{labels}</div></div>"""

def bins_panel():
    rows = [("01_PREP", 42), ("02_BADEKEN", 18), ("03_CHUPPAH", 36), ("04_PORTRAITS", 27), ("05_RECEPTION", 54),
            ("06_DANCING", 88), ("07_SPEECHES", 21), ("AUDIO", 14), ("MUSIC", 6)]
    r = ''.join(f"""<div style="display:flex;align-items:center;gap:18px;padding:13px 22px;border-top:1px solid #2c2925">
<span style="width:26px;height:20px;background:#c9a85a;border-radius:3px;display:inline-block;opacity:.85"></span>
<span style="flex:1;font-family:'DejaVu Sans Mono';font-size:23px;color:#e9e4da">{n}</span>
<span style="font-family:'DejaVu Sans Mono';font-size:19px;color:#8c857a">{c} items</span></div>""" for n, c in rows)
    return f"""<div class="frame" style="background:#1d1b19;border:1px solid #141210">
<div style="display:flex;justify-content:space-between;padding:16px 22px;background:#262421;font-family:'DejaVu Sans Mono';font-size:19px;color:#b9b2a6">
<span>Project: Wedding_2026 ▾</span><span>Bins</span></div>{r}</div>"""

def structure_grid(items):
    cells = ''.join(f"""<div style="border-top:1.5px solid var(--ink);padding-top:18px">
<div class="big-n" style="font-size:56px;line-height:1">{n}</div>
<div style="font-size:36px;font-weight:500;margin-top:10px">{t}</div>
<div class="small" style="margin-top:6px;font-size:24px">{d}</div></div>""" for n, t, d in items)
    return f'<div style="display:grid;grid-template-columns:1fr 1fr;column-gap:56px;row-gap:46px">{cells}</div>'

def items(rows):
    return ''.join(f'<div class="item"><div class="n">{n}</div><div><div class="t">{t}</div><div class="d">{d}</div></div></div>' for n, t, d in rows)


def same_frames():
    f = lambda t: f"""<div class="frame" style="flex:1;height:210px;background:linear-gradient(180deg,#9fb3c2 0%,#c9d3d6 45%,#6f7d5c 46%,#4d5a3e 100%);position:relative">
<div style="position:absolute;left:0;right:0;top:0;height:16%;background:#141210"></div><div style="position:absolute;left:0;right:0;bottom:0;height:16%;background:#141210"></div>
<span class="cap" style="position:absolute;left:14px;bottom:42px;color:#f3eee6">{t}</span></div>"""
    return f'<div style="display:flex;gap:14px">{f("Film A")}{f("Film B")}{f("Film C")}</div><div class="small" style="margin-top:14px">Three different weddings. Same first frame.</div>'

def energy_curve():
    return """<svg viewBox="0 0 904 300" width="904" height="300">
<line x1="0" y1="260" x2="904" y2="260" stroke="#141210" stroke-width="1.5"/>
<path d="M0,240 C180,238 260,230 360,205 C470,175 540,120 640,80 C740,42 820,30 904,24" fill="none" stroke="#7a2e2a" stroke-width="5"/>
<g fill="#857c72">""" + ''.join(f'<rect x="{x}" y="270" width="{w}" height="14"/>' for x, w in
     [(0,120),(130,110),(250,90),(350,70),(430,52),(490,40),(538,30),(576,24),(608,20),(636,16),(660,14),(682,12),(702,10),(720,10),(738,8),(754,8),(770,8),(786,6),(800,6),(814,6),(828,6),(842,6),(856,6),(870,6),(884,6)]) + """</g>
<text x="0" y="214" font-family="DejaVu Sans Mono" font-size="18" fill="#857c72">SLOW, EMOTIONAL OPEN</text>
<text x="904" y="64" font-family="DejaVu Sans Mono" font-size="18" fill="#7a2e2a" text-anchor="end">FULL ENERGY</text>
</svg><div class="small" style="margin-top:6px">Bar Mitzvah highlight: shots get shorter as the music builds.</div>"""

def checklist():
    rows = [("CAM A · cards 1–3", "✓"), ("CAM B · cards 1–2", "✓"), ("Drone", "✓"), ("Audio recorders", "✓")]
    r = "".join(f'<div style="display:flex;justify-content:space-between;padding:18px 26px;border-top:1px solid var(--rule);font-size:28px"><span>{a}</span><span style="color:var(--ox);font-weight:600">{b}</span></div>' for a, b in rows)
    return f'<div class="frame" style="background:var(--card)"><div class="cap" style="padding:16px 26px">Ingest checklist</div>{r}</div>'

# ---------- posts ----------
def post02():
    S = "Color"; N = 6
    s = [
      slide(1, N, S, f"""<div class="kick">No. 02 · Color</div>
<h1 style="font-size:122px;margin-top:34px">Nobody notices<br>good color.</h1>
<h1 style="font-size:122px;margin-top:6px"><em>Everyone notices<br>bad skin.</em></h1>
<div style="margin-top:auto">{split_frame(380)}</div>"""),
      slide(2, N, S, f"""<div class="kick">Start here</div>
<h2 style="margin-top:34px">Log footage is<br><em>supposed</em> to look flat.</h2>
<div class="rule"></div>
<p>Grey, washed out, lifeless — that's on purpose. It keeps detail in the bright dress and the dark suit.</p>
<p style="margin-top:28px">The grade is where it starts to look like the day actually felt.</p>
<div style="margin-top:auto">{split_frame(300)}</div>"""),
      slide(3, N, S, f"""<div class="kick">What we check first</div>
<h2 style="margin-top:34px">Faces, before<br>anything else.</h2>
<div style="display:flex;align-items:center;gap:44px;margin-top:auto;margin-bottom:auto">
 <div style="flex:none">{vectorscope()}</div>
 <p style="font-size:31px">On the vectorscope, skin should sit close to the skin tone line.<br><br><span style="color:var(--ox)">Not orange. Not red. Not grey.</span></p>
</div>"""),
      slide(4, N, S, f"""<div class="kick">Keep it natural</div>
<h2 style="margin-top:34px">Three things that<br>give a bad grade away.</h2>
<div style="margin-top:auto">{items([
 ('i.', 'Skin tones', 'Orange tans and red cheeks pull people out of the moment.'),
 ('ii.', 'The white dress', 'It should read white — not blue, not yellow.'),
 ('iii.', 'Mixed light', 'Warm venue light and cool window light, balanced shot to shot.')])}</div>"""),
      slide(5, N, S, f"""<div class="kick">Multicam</div>
<h2 style="margin-top:34px">Two cameras.<br><em>One look.</em></h2>
<div style="margin-top:auto">{ab_cams()}</div>"""),
      slide(6, N, S, f"""<div class="kick">The rule we edit by</div>
<h1 style="font-size:112px;margin-top:60px">Color should<br>support the story —<br><em>not distract from it.</em></h1>
<div class="rule" style="margin-top:70px"></div>
<p>Need consistent, natural color across your wedding films?</p>
<div style="margin-top:auto"><span class="cta">DM @imba_studio</span></div>"""),
    ]
    cap = """Nobody notices good color. Everyone notices bad skin.

Log footage is meant to look flat. The grade is where it starts to feel like the real day — but only if faces stay natural. No orange tans, no red cheeks, no blue wedding dress.

And when there are two or three cameras, they need to look like one film.

Save this for your next grade.

#weddingvideography #colorgrading #weddingfilmmaker #weddingeditor #videoediting"""
    alts = ["Nobody notices good color. Everyone notices bad skin. Log vs graded frame.",
            "Log footage is supposed to look flat; the grade brings back how the day felt.",
            "Vectorscope with skin tone line: faces should sit close to it, not orange, red or grey.",
            "Three things that give a bad grade away: skin tones, the white dress, mixed light.",
            "Multicam color matching: A cam and B cam matched into one look.",
            "Color should support the story, not distract from it. DM @imba_studio."]
    return "Raw vs graded — why natural skin tones matter", s, cap, alts

def post03():
    S = "Highlights"; N = 6
    s = [
      slide(1, N, S, f"""<div class="kick">No. 03 · Highlights</div>
<h1 style="font-size:132px;margin-top:40px">Your highlight<br>has <em>10 seconds</em></h1>
<h1 style="font-size:132px;margin-top:6px">to earn the<br>next three minutes.</h1>
<div style="margin-top:auto" class="small">How we think about the opening of a wedding highlight →</div>"""),
      slide(2, N, S, f"""<div class="kick">The usual opening</div>
<h2 style="margin-top:34px">Drone shot.<br>Slow motion.<br>Logo.</h2>
<div class="rule"></div>
<p>Beautiful — and the same as every other film in the feed.</p>
<p style="margin-top:28px">The couple has seen the venue. What they haven't seen yet is how the day <em>felt.</em></p>
<div style="margin-top:auto">{same_frames()}</div>"""),
      slide(3, N, S, f"""<div class="kick">What we open with instead</div>
<h2 style="margin-top:34px">Start with<br>something real.</h2>
<div style="margin-top:auto">{items([
 ('i.', 'A voice', 'A line from the vows, a laugh, a father’s first words.'),
 ('ii.', 'A real moment', 'A reaction close-up the couple didn’t see happen.'),
 ('iii.', 'A question', 'Something that makes you want to see what comes next.')])}</div>"""),
      slide(4, N, S, f"""<div class="kick">One structure we often use</div>
<h2 style="margin-top:34px">The first ten<br>seconds, <em>mapped.</em></h2>
<div style="margin-top:auto;margin-bottom:40px">{ten_sec_timeline()}</div>
<p class="small">Not a formula. Every wedding has its own rhythm — this is just where we start.</p>"""),
      slide(5, N, S, f"""<div class="kick">A small change</div>
<h1 style="font-size:150px;margin-top:60px">Save the<br>drone for<br><em>later.</em></h1>
<div class="rule" style="margin-top:60px"></div>
<p>Wide shots set the scene. They work best once the viewer already cares about the people in it.</p>"""),
      slide(6, N, S, f"""<div class="kick">Takeaway</div>
<h1 style="font-size:150px;margin-top:60px">Hook first.<br><em>Atmosphere<br>second.</em></h1>
<div class="rule" style="margin-top:60px"></div>
<p>Save this for your next highlight edit.</p>
<div style="margin-top:auto"><span class="pill">@imba_studio · Wedding post-production</span></div>"""),
    ]
    cap = """Your highlight has 10 seconds to earn the next three minutes.

Drone, slow motion, logo — it looks good, but so does every other film in the feed. We'd rather open with something real: a line from the vows, a laugh, a reaction the couple never saw.

Hook first. Atmosphere second.

How do you usually open your highlights?

#weddingfilm #weddingfilmmaker #weddingvideography #weddingeditor #videoediting"""
    alts = ["Your highlight has 10 seconds to earn the next three minutes.",
            "The usual opening: drone shot, slow motion, logo.",
            "What to open with instead: a voice, a real moment, a question.",
            "The first ten seconds mapped: a voice, one real moment, then the music lifts.",
            "Save the drone for later.",
            "Takeaway: hook first, atmosphere second."]
    return "Why your highlight's first 10 seconds matter", s, cap, alts

def post04():
    S = "Storytelling"; N = 5
    s = [
      slide(1, N, S, f"""<div class="kick">No. 04 · Storytelling</div>
<h1 style="font-size:124px;margin-top:40px">A highlight isn't<br>the best clips<br>in a row.</h1>
<h1 style="font-size:150px;margin-top:20px"><em>It's a story.</em></h1>
<div style="margin-top:auto" class="small">How we build a wedding highlight, step by step →</div>"""),
      slide(2, N, S, f"""<div class="kick">The structure · part one</div>
<h2 style="margin-top:34px;font-size:84px">Setting the scene.</h2>
<div style="margin-top:auto">{structure_grid([
 ('01', 'Hook', 'A strong first moment.'), ('02', 'Atmosphere', 'Where are we? How does it feel?'),
 ('03', 'The couple', 'Who this film is about.'), ('04', 'Details', 'Small things that make it theirs.'),
 ('05', 'Ceremony', 'The heart of the day.'), ('', '', '')])}</div>"""),
      slide(3, N, S, f"""<div class="kick">The structure · part two</div>
<h2 style="margin-top:34px;font-size:84px">Then, the feeling.</h2>
<div style="margin-top:auto">{structure_grid([
 ('06', 'Family', 'Parents, grandparents, the people who made the day.'), ('07', 'Emotion', 'Reactions, tears, the quiet moments.'),
 ('08', 'Celebration', 'The room lets go.'), ('09', 'Dancing', 'Energy builds with the music.'),
 ('10', 'Strong ending', 'One last moment that stays.'), ('', '', '')])}</div>"""),
      slide(4, N, S, f"""<div class="kick">But</div>
<h2 style="margin-top:34px">No two weddings<br>should look <em>identical.</em></h2>
<div class="rule"></div>
<p>The structure is a starting point. The footage decides the rest.</p>
<p style="margin-top:28px">A Bar Mitzvah highlight might open slow and emotional, then build faster and faster into the dancing. A quiet wedding might stay quiet.</p>
<div style="margin-top:auto">{energy_curve()}</div>"""),
      slide(5, N, S, f"""<div class="kick">The job of the editor</div>
<h1 style="font-size:118px;margin-top:60px">Your footage already<br>has the story.</h1>
<h1 style="font-size:118px;margin-top:10px"><em>We find it.</em></h1>
<div class="rule" style="margin-top:60px"></div>
<p>Need help with your wedding highlights? Send us a DM.</p>
<div style="margin-top:auto"><span class="cta">DM @imba_studio</span></div>"""),
    ]
    cap = """A highlight isn't the best clips in a row. It's a story.

This is the structure we usually start from: hook, atmosphere, the couple, details, ceremony, family, emotion, celebration, dancing, and a strong ending.

But it's only a starting point. Every wedding has its own rhythm, and the footage decides the rest.

Need help with your highlights? DM us.

#weddinghighlight #weddingfilm #weddingfilmmaker #weddingvideography #weddingeditor"""
    alts = ["A highlight isn't the best clips in a row. It's a story.",
            "Highlight structure part one: hook, atmosphere, the couple, details, ceremony.",
            "Highlight structure part two: family, emotion, celebration, dancing, strong ending.",
            "No two weddings should look identical; the footage decides the rest.",
            "Your footage already has the story. We find it. DM @imba_studio."]
    return "How a highlight is built", s, cap, alts

def post05():
    S = "Behind the edit"; N = 6
    s = [
      slide(1, N, S, f"""<div class="kick">No. 05 · Behind the edit</div>
<h1 style="font-size:132px;margin-top:40px">8 hours of footage.<br><em>Several cameras.</em></h1>
<h1 style="font-size:116px;margin-top:24px">Where do you<br>even start?</h1>
<div style="margin-top:auto" class="small">What happens before the first cut →</div>"""),
      slide(2, N, S, f"""<div class="kick">Step one</div>
<h2 style="margin-top:34px">Download.<br>Check <em>everything.</em></h2>
<div class="rule"></div>
<p>Every card, every camera, every audio recorder. Before any editing, we make sure nothing is missing or corrupted.</p>
<p style="margin-top:28px">A missing file found on day one is a small problem. Found on day five, it's a big one.</p>
<div style="margin-top:auto">{checklist()}</div>"""),
      slide(3, N, S, f"""<div class="kick">Step two</div>
<h2 style="margin-top:34px;font-size:84px">Organize by moment,<br>not by camera.</h2>
<div style="margin-top:auto">{bins_panel()}</div>"""),
      slide(4, N, S, f"""<div class="kick">Step three</div>
<h2 style="margin-top:34px">Sync cameras<br>and audio.</h2>
<div class="rule"></div>
<p>Multicam sequences for the ceremony, speeches and dancing — so we can cut between angles on the right moment, not hunt for it.</p>
<div style="margin-top:auto" class="frame">
 <div style="display:grid;gap:8px">
  <div style="display:flex;gap:6px;height:46px"><div style="flex:5;background:#141210;border-radius:3px"></div><div style="flex:2;background:#141210;opacity:.5;border-radius:3px"></div></div>
  <div style="display:flex;gap:6px;height:46px"><div style="flex:1;background:transparent"></div><div style="flex:6;background:#7a2e2a;border-radius:3px"></div></div>
  <div style="display:flex;gap:6px;height:30px"><div style="flex:7;background:#857c72;border-radius:3px;opacity:.7"></div></div>
 </div>
 <div class="cap" style="margin-top:14px">CAM A · CAM B · AUDIO — synced</div>
</div>"""),
      slide(5, N, S, f"""<div class="kick">Step four</div>
<h2 style="margin-top:34px">Mark the moments<br><em>worth keeping.</em></h2>
<div style="margin-top:auto">{items([
 ('●', 'Reactions', 'The father’s face during the Chuppah. The grandmother’s smile.'),
 ('●', 'Lines', 'Vows, toasts, a sentence that could open the film.'),
 ('●', 'Energy peaks', 'The moments the dance floor really lifts.')])}</div>"""),
      slide(6, N, S, f"""<div class="kick">Only then</div>
<h1 style="font-size:140px;margin-top:60px">…does the<br><em>edit begin.</em></h1>
<div class="rule" style="margin-top:60px"></div>
<p>Good organization is invisible in the final film. But you can feel it.</p>
<div style="margin-top:auto"><span class="pill">You shoot. We edit.</span></div>"""),
    ]
    cap = """8 hours of footage. Several cameras. Where do you even start?

Before the first cut, we download and check every file, organize everything by moment (not by camera), sync cameras and audio, and mark the reactions, lines and energy peaks worth keeping.

Only then does the edit begin. Good organization is invisible in the final film — but you can feel it.

#videoediting #premierepro #weddingeditor #weddingfilmmaker #weddingvideography"""
    alts = ["8 hours of footage, several cameras. Where do you even start?",
            "Step one: download and check every file.",
            "Step two: organize by moment, not by camera. Premiere bins by wedding moment.",
            "Step three: sync cameras and audio into multicam sequences.",
            "Step four: mark reactions, lines and energy peaks.",
            "Only then does the edit begin."]
    return "How we organize 8 hours of footage", s, cap, alts

POSTS = {"02": post02, "03": post03, "04": post04, "05": post05}

if __name__ == "__main__":
    import json
    out = sys.argv[1]
    meta = {}
    for k, fn in POSTS.items():
        title, slides, cap, alts = fn()
        d = os.path.join(out, k); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "slides.html"), "w").write(page(slides))
        meta[k] = {"title": title, "n": len(slides), "caption": cap, "alts": alts}
    json.dump(meta, open(os.path.join(out, "meta.json"), "w"), indent=1)
    print({k: v["n"] for k, v in meta.items()})
