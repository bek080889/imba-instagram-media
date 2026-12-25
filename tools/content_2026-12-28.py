"""Content module for posts 2026-12-28 .. 2027-01-01. Render with tools/render_themed.py.
Colors below use the source palette (#141210 ink, #7a2e2a accent, #857c72 mute, #d6cdbf rule,
#ebe4d8 card, #3d3833 body text); render_themed.py swaps them for the chosen theme."""

CSS = r"""/* themes.py supplies all styles */"""

def slide(i, n, section, inner):
    return inner

def items(rows):
    return ''.join(f'<div class="item"><div class="n">{n}</div><div><div class="t">{t}</div><div class="d">{d}</div></div></div>' for n, t, d in rows)

# ---------- visuals ----------
def swatch_row(label, cols, note):
    s = ''.join(f'<div style="flex:1;background:{c}"></div>' for c in cols)
    return f"""<div><div class="cap" style="margin-bottom:10px">{label}</div>
<div class="frame" style="height:120px;display:flex;border-radius:14px">{s}</div><div class="small" style="margin-top:8px">{note}</div></div>"""

def skin_compare(bad_label, bad, good_label, good):
    return f"""<div style="display:grid;gap:28px">{swatch_row(bad_label, bad, '')}{swatch_row(good_label, good, '')}</div>"""

def funnel():
    rows = [("Raw footage", 100, "Every card, every camera"), ("Selects", 46, "What could be in the film"),
            ("Rough cut", 22, "The story, in order"), ("Final film", 10, "Only what earns its place")]
    r = ''.join(f"""<div style="display:grid;grid-template-columns:230px 1fr;align-items:center;gap:24px;margin-bottom:22px">
<div><div style="font-size:30px;font-weight:600;color:#141210">{t}</div><div class="small" style="font-size:22px">{d}</div></div>
<div style="height:54px;width:{w}%;background:{'#7a2e2a' if i==3 else '#141210'};opacity:{1 if i==3 else .18+.18*i};border-radius:6px"></div></div>"""
                for i, (t, w, d) in enumerate(rows))
    return f'<div>{r}</div>'

def compare_table(rows):
    head = """<div style="display:grid;grid-template-columns:1.1fr 1fr 1fr;gap:0;padding:0 0 14px 0">
<div></div><div class="cap" style="color:#7a2e2a">In-house editor</div><div class="cap" style="color:#7a2e2a">Outsourced team</div></div>"""
    body = ''.join(f"""<div style="display:grid;grid-template-columns:1.1fr 1fr 1fr;gap:18px;padding:20px 0;border-top:1px solid #d6cdbf;align-items:baseline">
<div style="font-size:28px;font-weight:600;color:#141210">{a}</div><div style="font-size:25px;color:#3d3833;line-height:1.35">{b}</div><div style="font-size:25px;color:#3d3833;line-height:1.35">{c}</div></div>"""
                   for a, b, c in rows)
    return f'<div class="frame" style="background:var(--card)"><div style="padding:30px 32px">{head}{body}</div></div>'

def tension_curve():
    return """<svg viewBox="0 0 928 330" width="928" height="330">
<line x1="0" y1="280" x2="928" y2="280" stroke="#d6cdbf" stroke-width="2"/>
<path d="M0,250 C120,246 200,230 300,205 C420,175 520,140 640,112 C680,104 700,100 712,98 L716,250 C760,150 800,70 928,40" fill="none" stroke="#7a2e2a" stroke-width="5" stroke-linejoin="round"/>
<circle cx="712" cy="98" r="9" fill="#7a2e2a"/>
<g font-family="DejaVu Sans Mono" font-size="17" fill="#857c72">
<text x="0" y="314">THE WALK</text><text x="300" y="314">UNDER THE CHUPPAH</text><text x="660" y="314">THE GLASS</text><text x="928" y="314" text-anchor="end">RELEASE</text></g>
<text x="712" y="72" font-family="DejaVu Sans Mono" font-size="17" fill="#7a2e2a" text-anchor="middle">HOLD</text>
</svg>"""

def jcut():
    return """<div class="frame" style="background:var(--card)"><div style="padding:30px 32px">
<div class="cap" style="margin-bottom:14px">J-cut · the voice arrives before the picture</div>
<div style="display:flex;gap:6px;height:56px;margin-bottom:8px">
 <div style="flex:5;background:#141210;opacity:.25;border-radius:5px"></div><div style="flex:5;background:#7a2e2a;border-radius:5px"></div></div>
<div class="cap" style="margin-bottom:18px">V1 · dancing &nbsp;&nbsp;→&nbsp;&nbsp; V1 · the speech</div>
<div style="display:flex;gap:6px;height:44px">
 <div style="flex:3;background:#141210;opacity:.25;border-radius:5px"></div><div style="flex:7;background:#7a2e2a;opacity:.6;border-radius:5px"></div></div>
<div class="cap" style="margin-top:10px">A1 · the toast starts here ↑</div></div></div>"""


def beat_vs_emotion():
    beats = ''.join(f'<span style="position:absolute;left:{x}%;top:0;width:3px;height:100%;background:#141210;opacity:.28"></span>' for x in range(4, 100, 8))
    cuts = ''.join(f'<span style="position:absolute;left:{x}%;top:0;width:5px;height:100%;background:#7a2e2a;border-radius:2px"></span>' for x in (4, 22, 31, 55, 61, 84))
    return f"""<div class="frame" style="background:var(--card)"><div style="padding:30px 32px">
<div class="cap" style="margin-bottom:10px">Music beats</div><div style="position:relative;height:46px">{beats}</div>
<div class="cap" style="margin:22px 0 10px">Where we actually cut</div><div style="position:relative;height:46px">{cuts}</div>
<div class="small" style="margin-top:16px;font-size:22px">Some cuts land on the beat. Others wait for a look to finish.</div></div></div>"""

def two_paths():
    card = lambda t, d: f"""<div class="frame" style="background:var(--card)"><div style="padding:30px 30px"><div style="font-size:38px;font-weight:600;color:#141210">{t}</div><div class="small" style="margin-top:10px;font-size:24px">{d}</div></div></div>"""
    return f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:20px">{card("In-house", "An editor on your team")}{card("Outsourced", "An editing partner on call")}</div>'

def shot_lengths(label, widths, note):
    b = ''.join(f'<div style="flex:{w};background:#7a2e2a;opacity:{.35 + .1*(i%3)};border-radius:4px"></div>' for i, w in enumerate(widths))
    return f"""<div><div class="cap" style="margin-bottom:10px">{label}</div><div style="display:flex;gap:6px;height:58px">{b}</div><div class="small" style="margin-top:8px;font-size:22px">{note}</div></div>"""

def audio_layers():
    rows = [("Room · singing & blessings", 100, 1), ("Room · the quiet between", 70, .7), ("Music", 22, .35)]
    r = ''.join(f"""<div style="margin-bottom:20px"><div class="cap" style="margin-bottom:8px">{t}</div>
<div style="height:40px;width:{w}%;background:#7a2e2a;opacity:{o};border-radius:5px"></div></div>""" for t, w, o in rows)
    return f'<div style="width:100%;text-align:left"><div class="frame" style="background:var(--card)"><div style="padding:30px 32px">{r}<div class="small" style="font-size:22px">Under the Chuppah, the room leads and the music waits.</div></div></div></div>'

def transcript():
    lines = [("[thank-yous to the families]", False), ("[the story about the road trip]", False), ("[a joke about the open bar]", False),
             ("→ the one sentence that's only about them", True), ("[raise your glasses]", False)]
    r = ''.join(f'<div style="padding:14px 0;border-top:1px solid #d6cdbf;font-size:{28 if h else 24}px;color:{"#7a2e2a" if h else "#857c72"};font-weight:{600 if h else 400}">{t}</div>' for t, h in lines)
    return f'<div class="frame" style="background:var(--card)"><div style="padding:24px 32px"><div class="cap" style="margin-bottom:6px">Toast · 10 min</div>{r}</div></div>'

def reaction_cut():
    return """<div class="frame" style="background:var(--card)"><div style="padding:30px 32px">
<div style="display:flex;gap:6px;height:56px"><div style="flex:6;background:#141210;opacity:.25;border-radius:5px"></div><div style="flex:4;background:#7a2e2a;border-radius:5px"></div></div>
<div style="display:flex;justify-content:space-between;margin-top:10px" class="cap"><span>The line</span><span style="color:#7a2e2a">The couple reacts</span></div>
<div style="height:30px;background:#141210;opacity:.18;border-radius:5px;margin-top:20px"></div>
<div class="cap" style="margin-top:10px">Speech audio keeps running under the reaction</div></div></div>"""

# ---------- posts ----------
def post_a():
    S = "Color"; N = 6
    s = [
      slide(1, N, S, f"""<div class="kick">Color · 3 mistakes</div>
<h1 style="font-size:124px;margin-top:36px">3 color mistakes<br>that quietly<br><em>ruin skin.</em></h1>
<div style="margin-top:auto">{skin_compare('Pushed too far', ['#e59a6a','#c96f45','#8f3f22','#3a1d12'], 'Natural', ['#e3bfa6','#c4987c','#7c5a46','#2f241e'])}</div>"""),
      slide(2, N, S, f"""<div class="kick">Mistake 01</div>
<h2 style="margin-top:34px">Warming up<br>the <em>whole</em> frame.</h2>
<div class="rule"></div>
<p>A warm grade feels romantic — until the skin turns orange with it.</p>
<p style="margin-top:26px">Warm the room. Protect the faces. A quick secondary on skin keeps them where they belong.</p>
<div style="margin-top:auto">{skin_compare('Whole frame warmed', ['#e9a46c','#cf7a45','#93502a'], 'Room warmed, skin protected', ['#e1bc9f','#c69a7b','#8a5a3a'])}</div>"""),
      slide(3, N, S, f"""<div class="kick">Mistake 02</div>
<h2 style="margin-top:34px">Contrast and<br>saturation <em>first.</em></h2>
<div class="rule"></div>
<p>More contrast and more saturation look punchy on a wide shot. On a close-up, cheeks and ears go red and shadows on the face go muddy.</p>
<p style="margin-top:26px">Add it — then check the faces before you move on.</p>
<div style="margin-top:auto">{skin_compare('Close-up · contrast pushed', ['#e0957a','#c4604a','#7d3324','#241310'], 'Close-up · faces checked', ['#e1bba2','#c59779','#7d5944','#2c221c'])}</div>"""),
      slide(4, N, S, f"""<div class="kick">Mistake 03</div>
<h2 style="margin-top:34px">Matching cameras<br>by the <em>background.</em></h2>
<div class="rule"></div>
<p>Two cameras can share the same wall and still give the bride two different faces.</p>
<p style="margin-top:26px">Match the skin first. The room usually follows.</p>
<div style="margin-top:auto">{skin_compare('A cam vs B cam · matched by the wall', ['#d9b49a','#c9a389','#b1795e','#a0806c'], 'A cam vs B cam · matched by the faces', ['#d8b59b','#d6b39a','#b98f74','#b78d72'])}</div>"""),
      slide(5, N, S, f"""<div class="kick">Before you export</div>
<h2 style="margin-top:34px">A 60-second<br>skin check.</h2>
<div style="margin-top:auto">{items([
 ('i.', 'Scope the faces', 'Skin should sit near the skin tone line on the vectorscope.'),
 ('ii.', 'Check the whites', 'The dress and shirts should read white, not blue or yellow.'),
 ('iii.', 'Side by side', 'One close-up from each camera, next to each other.'),
 ('iv.', 'Watch it on a phone', 'That’s where most couples will see it first.')])}</div>"""),
      slide(6, N, S, f"""<div class="kick">The takeaway</div>
<h1 style="font-size:116px;margin-top:60px">If the skin<br>looks right,<br><em>the grade<br>usually is.</em></h1>
<div class="rule" style="margin-top:56px"></div>
<p>Need natural, consistent color across your wedding films? Send us a DM.</p>
<div style="margin-top:auto"><span class="cta">DM @imba_studio</span></div>"""),
    ]
    cap = """3 color mistakes that quietly ruin skin tones.

1. Warming the whole frame. The room gets romantic, the skin gets orange.
2. Pushing contrast and saturation first. Close-ups turn red and muddy.
3. Matching cameras by the background instead of the faces.

Warm the room, protect the skin, match faces first — and always check a close-up on a phone before you export.

Save this for your next grade.

#colorgrading #weddingvideography #weddingfilmmaker #weddingeditor #videoediting"""
    alts = ["3 color mistakes that quietly ruin skin tones. Overpushed vs natural skin swatches.",
            "Mistake 1: warming up the whole frame. Warm the room, protect the faces.",
            "Mistake 2: contrast and saturation first. Check the faces before moving on.",
            "Mistake 3: matching cameras by the background. Match the skin first.",
            "A 60-second skin check: scope the faces, check the whites, side by side, watch on a phone.",
            "If the skin looks right, the grade usually is. DM @imba_studio."]
    return "3 color mistakes that ruin skin tones", s, cap, alts

def post_b():
    S = "Process"; N = 6
    s = [
      slide(1, N, S, f"""<div class="kick">Behind the edit</div>
<h1 style="font-size:118px;margin-top:36px">“So you just put<br>the clips together,<br><em>right?”</em></h1>
<p style="margin-top:44px">Here's what actually happens between the timeline and the final film.</p>
<div style="margin-top:auto" class="small">Swipe through the process →</div>"""),
      slide(2, N, S, f"""<div class="kick">01 · Selects</div>
<h2 style="margin-top:34px">Hours become<br><em>minutes.</em></h2>
<p style="margin-top:30px">The first pass isn't cutting. It's choosing — every reaction, line and moment that could belong in the film.</p>
<div style="margin-top:auto">{funnel()}</div>"""),
      slide(3, N, S, f"""<div class="kick">02 · Story</div>
<h2 style="margin-top:34px">Find the opening.<br>Find the <em>ending.</em></h2>
<div class="rule"></div>
<p>Then everything in between has a job. The order of moments decides how the film feels — not just the moments themselves.</p>
<div style="margin-top:auto">{items([
 ('→', 'The opening', 'A line, a sound or a look that pulls you in.'),
 ('→', 'The build', 'Atmosphere, couple, ceremony, family.'),
 ('→', 'The ending', 'One moment that stays after the film ends.')])}</div>"""),
      slide(4, N, S, f"""<div class="kick">03 · Rhythm</div>
<h2 style="margin-top:34px">Cut on emotion,<br><em>not just the beat.</em></h2>
<div class="rule"></div>
<p>The music sets the pace, but the people set the cuts. A look gets to finish. A laugh gets to land.</p>
<p style="margin-top:26px">And the audio matters as much as the picture: vows, room sound, the singing.</p>
<div style="margin-top:auto">{beat_vs_emotion()}</div>"""),
      slide(5, N, S, f"""<div class="kick">04 · Polish</div>
<h2 style="margin-top:34px">The part nobody<br>notices — <em>when it's right.</em></h2>
<div style="margin-top:auto">{items([
 ('i.', 'Color', 'Natural skin, matched cameras, one consistent look.'),
 ('ii.', 'Audio', 'Clean speech, balanced music, no sudden jumps.'),
 ('iii.', 'Details', 'Titles only if you want them, clean exports, final checks.')])}</div>"""),
      slide(6, N, S, f"""<div class="kick">05 · Delivery</div>
<h1 style="font-size:112px;margin-top:60px">First version.<br>Your notes.<br><em>Final film.</em></h1>
<div class="rule" style="margin-top:56px"></div>
<p>That's the whole job — and the whole point of having an editing partner.</p>
<div style="margin-top:auto"><span class="pill">You shoot. We edit.</span></div>"""),
    ]
    cap = """"So you just put the clips together, right?"

Not quite. Selects first: hours of footage become minutes worth keeping. Then the story: the opening, the ending, and why each moment sits where it does. Then rhythm: cutting on emotion, not just the beat. Then polish: color, audio, details.

First version, your notes, final film.

#videoediting #weddingeditor #premierepro #weddingfilmmaker #weddingvideography"""
    alts = ["“So you just put the clips together, right?” What happens between the timeline and the final film.",
            "Step 1, selects: hours become minutes. Funnel from raw footage to selects, rough cut and final film.",
            "Step 2, story: find the opening, find the ending, give everything in between a job.",
            "Step 3, rhythm: cut on emotion, not just the beat.",
            "Step 4, polish: color, audio and details.",
            "Step 5, delivery: first version, your notes, final film. You shoot. We edit."]
    return "Timeline to final: what an editor actually does", s, cap, alts

def post_c():
    S = "Studio business"; N = 6
    s = [
      slide(1, N, S, f"""<div class="kick">For studio owners</div>
<h1 style="font-size:120px;margin-top:36px">Hire an editor —<br>or <em>outsource<br>the edit?</em></h1>
<p style="margin-top:44px">Both can work. It depends on how your studio actually runs.</p>
<div style="margin-top:auto">{two_paths()}</div>"""),
      slide(2, N, S, f"""<div class="kick">Side by side</div>
<h2 style="margin-top:30px;font-size:80px">How they compare.</h2>
<div style="margin-top:auto">{compare_table([
 ('Cost', 'Fixed salary, every month', 'Paid per project'),
 ('Workload', 'Needs a steady flow of work', 'Flexes with your season'),
 ('Control', 'In the room with you', 'Through notes and references'),
 ('Growing', 'Hire and train again', 'Add capacity when you need it'),
 ('Your time', 'You manage a person', 'You manage a partner')])}</div>"""),
      slide(3, N, S, f"""<div class="kick">In-house makes sense when</div>
<h2 style="margin-top:34px">Your work is<br>steady <em>all year.</em></h2>
<div style="margin-top:auto">{items([
 ('i.', 'Consistent volume', 'Enough projects to keep someone busy every month.'),
 ('ii.', 'One fixed house style', 'And the time to train someone into it.'),
 ('iii.', 'You want them close', 'Same room, same hours, quick questions.')])}</div>"""),
      slide(4, N, S, f"""<div class="kick">Outsourcing makes sense when</div>
<h2 style="margin-top:34px">Your season<br>comes in <em>waves.</em></h2>
<div style="margin-top:auto">{items([
 ('i.', 'Peaks and quiet months', 'You need help in June, not in February.'),
 ('ii.', 'A growing backlog', 'Couples are waiting and you’re still shooting.'),
 ('iii.', 'You’d rather shoot', 'And spend your time with clients, not timelines.')])}</div>"""),
      slide(5, N, S, f"""<div class="kick">What many studios do</div>
<h1 style="font-size:116px;margin-top:60px">Keep the edit<br>you love.<br><em>Hand off the rest.</em></h1>
<div class="rule" style="margin-top:56px"></div>
<p>Full films, multicam, color, Bar &amp; Bat Mitzvah edits — pick the part that slows you down the most.</p>"""),
      slide(6, N, S, f"""<div class="kick">If that's you</div>
<h1 style="font-size:116px;margin-top:60px">Looking for<br>a reliable<br><em>editing partner?</em></h1>
<div class="rule" style="margin-top:56px"></div>
<p>Tell us about your studio and your next project.</p>
<div style="margin-top:auto"><span class="cta">DM @imba_studio</span></div>"""),
    ]
    cap = """Hire an editor or outsource the edit?

Both can work. In-house makes sense when your work is steady all year and you want someone in the room. Outsourcing makes sense when your season comes in waves, the backlog is growing, and you'd rather spend your time shooting and with clients.

Many studios do both: keep the edit they love and hand off the rest.

Looking for a reliable editing partner? DM us.

#weddingvideography #weddingfilmmaker #weddingeditor #videoediting #weddingvideo"""
    alts = ["Hire an editor or outsource the edit? Both can work.",
            "Comparison table of an in-house editor vs an outsourced team: cost, workload, control, growing, your time.",
            "In-house makes sense when your work is steady all year.",
            "Outsourcing makes sense when your season comes in waves.",
            "Keep the edit you love, hand off the rest.",
            "Looking for a reliable editing partner? DM @imba_studio."]
    return "In-house editor vs outsourcing", s, cap, alts

def post_d():
    S = "Jewish weddings"; N = 6
    s = [
      slide(1, N, S, f"""<div class="kick">The Chuppah sequence</div>
<h1 style="font-size:112px;margin-top:40px">The quietest<br>part of the day.</h1>
<h1 style="font-size:112px;margin-top:10px"><em>That's why it<br>hits so hard.</em></h1>
<div style="margin-top:auto" class="small">How we build tension in the edit →</div>"""),
      slide(2, N, S, f"""<div class="kick">01 · Start before it starts</div>
<h2 style="margin-top:34px">Let the walk<br><em>breathe.</em></h2>
<div class="rule"></div>
<p>The walk to the Chuppah is where the tension begins: the melody, the parents beside them, the faces of the people waiting.</p>
<p style="margin-top:26px">Rushing it is the fastest way to lose it.</p>
<div style="margin-top:auto;display:grid;gap:30px;width:100%;text-align:left">{shot_lengths('Rushed', [1,1,1,1,1,1,1,1,1,1], 'Ten quick shots. No time to feel anything.')}{shot_lengths('Breathing', [4,2,3,1], 'Fewer shots, held longer.')}</div>"""),
      slide(3, N, S, f"""<div class="kick">02 · Keep the room</div>
<h2 style="margin-top:34px">Not every second<br>needs <em>music.</em></h2>
<div class="rule"></div>
<p>The singing, the blessings, the quiet between them — real sound from the room often carries more than any track we could add.</p>
<div style="margin-top:auto;width:100%">{audio_layers()}</div>"""),
      slide(4, N, S, f"""<div class="kick">03 · Hold the faces</div>
<h2 style="margin-top:34px">Cut to people,<br><em>not the canopy.</em></h2>
<div style="margin-top:auto">{items([
 ('i.', 'The Chosson, waiting', 'The seconds before the Kallah arrives.'),
 ('ii.', 'The parents', 'Standing close, often more emotional than anyone.'),
 ('iii.', 'The guests', 'One or two reactions — not a montage.')])}</div>"""),
      slide(5, N, S, f"""<div class="kick">04 · The release</div>
<h2 style="margin-top:34px">Hold. Then<br><em>let it go.</em></h2>
<p style="margin-top:24px">The breath before the glass, then the room erupting. That contrast is the payoff of everything before it.</p>
<div style="margin-top:auto">{tension_curve()}</div>"""),
      slide(6, N, S, f"""<div class="kick">The takeaway</div>
<h1 style="font-size:112px;margin-top:56px">Tension is built<br>with <em>patience,<br>not speed.</em></h1>
<div class="rule" style="margin-top:50px"></div>
<p>Customs differ from family to family — when we're not sure what matters, we ask.</p>
<div style="margin-top:auto"><span class="cta">DM @imba_studio</span></div>"""),
    ]
    cap = """The Chuppah is the quietest part of the day. That's why it hits so hard in the film.

We let the walk breathe. We keep the room — the singing, the blessings, the quiet in between — instead of covering everything with music. We cut to faces, not the canopy. And we hold the breath before the glass, so the release lands.

Customs differ from family to family, so when we're not sure, we ask.

#weddingfilm #weddingfilmmaker #weddingvideography #weddingeditor #videoediting"""
    alts = ["The Chuppah sequence: the quietest part of the day, and why it hits so hard.",
            "Start before it starts: let the walk to the Chuppah breathe.",
            "Keep the room: not every second needs music.",
            "Hold the faces: the Chosson waiting, the parents, a few guest reactions.",
            "The release: tension curve from the walk to the glass breaking and the room erupting.",
            "Tension is built with patience, not speed. Customs differ, so we ask."]
    return "The Chuppah sequence: building tension", s, cap, alts

def post_e():
    S = "Audio & story"; N = 6
    s = [
      slide(1, N, S, f"""<div class="kick">Speeches</div>
<h1 style="font-size:128px;margin-top:36px">A 10-minute<br>toast.<br><em>40 seconds</em><br>in the film.</h1>
<div style="margin-top:auto" class="small">So what stays? →</div>"""),
      slide(2, N, S, f"""<div class="kick">01 · Listen first</div>
<h2 style="margin-top:34px">Find the line<br>only <em>they</em> could say.</h2>
<div class="rule"></div>
<p>Not the thank-yous, not the jokes about the open bar. The one sentence that's about this couple and nobody else.</p>
<p style="margin-top:26px">Often it's in the last minute, right before the glasses go up.</p>
<div style="margin-top:auto">{transcript()}</div>"""),
      slide(3, N, S, f"""<div class="kick">02 · The reaction</div>
<h2 style="margin-top:34px">Let the laugh<br><em>land.</em></h2>
<div class="rule"></div>
<p>A great line with no reaction is half a moment. Cut to the couple's faces and give the laugh — or the tears — room to finish.</p>
<div style="margin-top:auto">{reaction_cut()}</div>"""),
      slide(4, N, S, f"""<div class="kick">03 · Invisible cuts</div>
<h2 style="margin-top:34px">Cut on a breath,<br><em>not mid-word.</em></h2>
<p style="margin-top:24px">And let the voice arrive before the picture, so the edit feels like one thought.</p>
<div style="margin-top:auto">{jcut()}</div>"""),
      slide(5, N, S, f"""<div class="kick">04 · Clean audio</div>
<h2 style="margin-top:34px">If they can't<br>hear it, <em>it's gone.</em></h2>
<div style="margin-top:auto">{items([
 ('i.', 'Room noise', 'Reduce it without making the voice sound underwater.'),
 ('ii.', 'Mic bumps and pops', 'Small fixes, big difference.'),
 ('iii.', 'Under the music', 'The line stays clear even when the track comes in.')])}</div>"""),
      slide(6, N, S, f"""<div class="kick">The takeaway</div>
<h1 style="font-size:116px;margin-top:60px">Don't summarize<br>the speech.<br><em>Find the moment.</em></h1>
<div class="rule" style="margin-top:56px"></div>
<p>Need help with your highlights? Send us a DM.</p>
<div style="margin-top:auto"><span class="cta">DM @imba_studio</span></div>"""),
    ]
    cap = """A 10-minute toast. 40 seconds in the film. What stays?

We listen for the one line only that person could say about this couple. We cut to the reaction and let the laugh land. We cut on a breath and let the voice arrive before the picture. And we clean the audio so the line stays clear, even under the music.

Don't summarize the speech. Find the moment.

#weddingfilm #weddinghighlight #weddingeditor #videoediting #weddingfilmmaker"""
    alts = ["A 10-minute toast, 40 seconds in the film. What stays?",
            "Listen first: find the line only they could say.",
            "The reaction: let the laugh land on the couple's faces.",
            "Invisible cuts: cut on a breath; J-cut diagram where the speech audio starts before the picture.",
            "Clean audio: room noise, mic bumps, keep the line clear under the music.",
            "Don't summarize the speech. Find the moment. DM @imba_studio."]
    return "Speeches: turning a 10-minute toast into 40 seconds", s, cap, alts

POSTS = {"a": post_a, "b": post_b, "c": post_c, "d": post_d, "e": post_e}

if __name__ == "__main__":
    pass
