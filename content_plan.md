# IMBA Studio Instagram — content plan

## Weekly rhythm (5 posts, published 19:30 Asia/Tashkent = 9:30 AM US Eastern)
- Mon: Educational carousel (saves, expertise)
- Tue: Raw→Final / color / process carousel
- Wed: Industry / studio-owner problem carousel
- Thu: Portfolio / craft carousel (no client footage unless provided & approved)
- Fri: Behind the scenes OR soft offer (direct offer max 1-2 per month)

## Brand (applies to EVERY post)
- Logo: brand/logo_white.svg on dark backgrounds, brand/logo_dark.svg on light. Top-left on every slide (~72px tall). Never redraw, recolor (except dark/white) or distort it.
- Brand blue #0C8ED8 appears somewhere in every post (accent, rule, highlight or orb).
- Effects (gradients, blurred orbs, glass cards) must stay SUBTLE and muted — the owner rejected bright/neon gradients. Low opacity (≈.1–.25 on dark, pastel on light), never saturated rainbow.

## Style library — tools/themes.py (10 themes)
midnight_glass · frost_light · editorial_cream · cinema_amber · deep_blue · film_noir · blueprint · warm_sand · mono_minimal · dusk
- EVERY POST gets a different theme from the previous post (never the same theme twice in a row, and never the same theme twice in one week). Rotate through the whole library; prefer the themes used least recently (see log.md).
- Match theme to topic when it helps (e.g. color topics → frost_light/editorial_cream, process/BTS → blueprint/cinema_amber, bold statements → film_noir/deep_blue/mono_minimal, emotional/storytelling → warm_sand/dusk/editorial_cream).
- Also vary layout inside the theme: cover headline sizes, list vs grid vs single statement, visual blocks.
- Render: write post content as a Python module like tools/content_week1.py (POSTS dict of functions returning (title, [slide(i,N,section,inner_html)...], caption, alts)), then
  python3 tools/render_themed.py <content_module.py> <post_key> <theme> <out_dir>  → prints slide count
  python3 tools/render.py <out_dir>/slides.html <out_dir> <count>
  Or call themes.render_html(theme, section, [inner_html,...]) directly.

## Topic plan (take topics in order; skip any already in log.md)
- Week 1: "You shoot. We edit." intro · Raw vs graded — why natural skin tones matter · Why your highlight's first 10 seconds matter · How a highlight is built (craft) · How we organize 8 hours of footage (BTS)
- Week 2: 5 moments we never cut from a Jewish wedding · How to make a Bar Mitzvah highlight more dynamic · Wedding season backlog: 4 signs you need help · Teaser vs highlight vs full film · Editor POV: you just got 8 hours of footage
- Week 3: 3 color mistakes that ruin skin tones · Timeline to final: what an editor actually does · In-house editor vs outsourcing · The Chuppah sequence: building tension · Speeches: turning a 10-minute toast into 40 seconds
- Week 4: 3 shots every filmmaker should capture for the editor · Music sync: cutting on emotion, not just the beat · "Your footage. Our edit." white-label partnership · Bat Mitzvah: slow open to full energy · Direct offer: send us your next project
- After that: new topics, same pillar balance (40% portfolio/craft, 20% educational, 15% BTS, 15% business, 10% offer).
