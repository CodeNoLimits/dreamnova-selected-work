# génère portfolio/index.html (portfolio général) à partir de la page de Mike, sans la modifier
import re
src = open("index.html", encoding="utf-8").read()
s = src.replace('"assets/', '"../assets/')

def sub(old, new, count=1):
    global s
    assert old in s, old[:80]
    s = s.replace(old, new, count)

WA = "https://dreamnova.studio/en/offers/#contact"  # 08/12/2026 : plus de numéro personnel sur une page envoyée aux prospects ; le bouton mène au formulaire du site
sub("<title>Selected Work for Mike Nakh TV — DreamNova Studio</title>", "<title>Selected Work — DreamNova Studio</title>")
sub('content="Curated long-form edits, documentary features, and vertical cutdowns prepared for Mike Nakh TV (@mikenakhtv) by DreamNova Studio."',
    'content="Selected work by DreamNova Studio: long-form YouTube edits, a 60-minute documentary, a memorial film, vertical reels and live websites."')
s = re.sub(r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="Selected Work — DreamNova Studio">', s)
s = re.sub(r'<meta property="og:description" content="[^"]*">', '<meta property="og:description" content="Long-form edits, a 60-minute documentary, reels and live websites, playable on the page.">\n  <meta property="og:image" content="https://codenolimits.github.io/dreamnova-selected-work/assets/og_selected_work.jpg">\n  <meta property="og:image:width" content="1200">\n  <meta property="og:image:height" content="630">\n  <meta name="twitter:card" content="summary_large_image">', s)
s = re.sub(r'<meta property="og:url" content="[^"]*">', '<meta property="og:url" content="https://codenolimits.github.io/dreamnova-selected-work/portfolio/">', s)
sub('<span class="nav__badge">FOR @MIKENAKHTV</span>', '<span class="nav__badge">SELECTED WORK</span>')
sub('<a href="#process">72h Workflow</a>', '<a href="../luxury/" style="color:var(--gold-lt)">Luxury &amp; Horology ↗</a>\n      <a href="#sites">Websites</a>\n      <a href="#process">Workflow</a>')
sub('''<a class="btn btn--gold btn--sm" href="https://www.instagram.com/dreamnovastudiobyamoregroup/" target="_blank" rel="noopener">
      <span>Reply on IG</span>''', f'''<a class="btn btn--gold btn--sm" href="{WA}" target="_blank" rel="noopener">
      <span>Start a project</span>''')
sub('<span class="pulse"></span>Curated Video Portfolio · Prepared for Mike Nakh TV</p>', '<span class="pulse"></span>DreamNova Studio · English, French &amp; Hebrew</p>')
sub('<h1 class="hero__title">Selected work for <em>Mike Nakh TV.</em></h1>', '<h1 class="hero__title">Real clients. <em>Real work.</em></h1>')
s = re.sub(r'<p class="hero__sub">.*?</p>', '''<p class="hero__sub">
          Client work and our own studio builds, playable right here: <strong>long-form YouTube episodes</strong>, a <strong>60-minute documentary feature</strong>, a <strong>memorial film</strong>, <strong>vertical reels</strong> in three languages, and <strong>live websites &amp; AI agents</strong> you can open and test.
        </p>''', s, count=1, flags=re.S)
sub('''<a class="btn btn--glass" href="#documentaries">
            <span>See 60-Min Documentary Feature</span>''', '''<a class="btn btn--glass" href="../luxury/">
            <span>Luxury &amp; Horology ↗</span>
            <span class="btn__ico">↗</span>
          </a>
          <a class="btn btn--glass" href="#sites">
            <span>See Live Websites &amp; AI</span>''')
sub('<span>Full Studio Portfolio</span>', '<span>DreamNova Main Site</span>')
s = s.replace('href="https://dreamnova-next.vercel.app/en/portfolio/"', 'href="https://dreamnova-next.vercel.app/en/"')
sub("featuring Brian’s English YouTube Shorts and Bistrot Romain Gary’s French evening spots.",
    "featuring Brian’s English YouTube Shorts, Bistrot Romain Gary’s French evening spots, Hebrew reels for a Jerusalem landscaping company and French Instagram ads for a jewelry brand.")

def short(mp4, poster, tag, lang, title, ctx, foot="1080×1920 · Approved by the client"):
    return f'''
          <article class="shell">
            <div class="core">
              <div class="player-9x16">
                <video controls playsinline preload="metadata" poster="../assets/{poster}" src="../assets/{mp4}"></video>
              </div>
              <div class="vcard__body">
                <div>
                  <div class="vcard__top">
                    <span class="tag">{tag}</span>
                    <span class="tag tag--lang">{lang}</span>
                  </div>
                  <h3 class="vcard__title">{title}</h3>
                  <p class="vcard__ctx">{ctx}</p>
                </div>
                <div class="vcard__foot">
                  <span>{foot}</span>
                  <a class="ext-link" href="../assets/{mp4}" target="_blank" rel="noopener">Direct MP4 ↗</a>
                </div>
              </div>
            </div>
          </article>
'''
isr = short("israel_beit_shemesh.mp4", "israel_beit_shemesh.jpg", "Before / After Reel · 23s", "Hebrew",
            "Nitzan Shebagan — Beit Shemesh Garden, Before &amp; After",
            "Ad reel built from the client’s real project photos: bare yard, soil preparation, then the finished garden — Hebrew captions and logo end card.") + \
      short("israel_mevasseret.mp4", "israel_mevasseret.jpg", "Project Reel · 18s", "Hebrew",
            "Nitzan Shebagan — New Private Garden, Mevasseret Zion",
            "Project reel from real photos of a new private garden — slow camera moves, Hebrew captions, logo end card and instrumental music.") + \
      short("woodeex_03.mp4", "woodeex_03.jpg", "Instagram Ad · 27s", "French",
            "Jewelry Brand — “The Stone Isn’t Everything”",
            "UGC-style ad for an engagement-ring brand: hook headline in the first second, AI presenter, product close-ups of the setting, word-by-word captions, brand end card.",
            foot="1080×1920 · AI presenter · Demo for a jewelry brand") + \
      short("woodeex_04.mp4", "woodeex_04.jpg", "Instagram Ad · 27s", "French",
            "Jewelry Brand — “Price Doesn’t Tell the Whole Story”",
            "Second ad in the series: a sound-led opening on the diamond, then shape, proportions and certificate explained in 25 seconds, captions and brand end card.",
            foot="1080×1920 · AI presenter · Demo for a jewelry brand")
i = s.index('<!-- SECTION 4: OUR LONG-FORM EDITING PROCESS -->')
j = s.rindex('</div>\n      </div>\n    </section>', 0, i)
s = s[:j] + isr + "        " + s[j:]

def site(img, url, tag, lang, title, ctx, host):
    return f'''
          <article class="shell">
            <div class="core">
              <div class="player-16x9">
                <a class="v-cover" href="{url}" target="_blank" rel="noopener" aria-label="Open {host}">
                  <img src="../assets/{img}" alt="{title}" loading="eager">
                  <span class="v-cover__play"><span class="v-cover__dot">↗</span>Open the live site</span>
                </a>
              </div>
              <div class="vcard__body">
                <div>
                  <div class="vcard__top">
                    <span class="tag">{tag}</span>
                    <span class="tag tag--lang">{lang}</span>
                  </div>
                  <h3 class="vcard__title">{title}</h3>
                  <p class="vcard__ctx">{ctx}</p>
                </div>
                <div class="vcard__foot">
                  <span>{host}</span>
                  <a class="ext-link" href="{url}" target="_blank" rel="noopener">Visit ↗</a>
                </div>
              </div>
            </div>
          </article>'''
sites = '''
    <!-- SECTION 4: LIVE WEBSITES & AI -->
    <section class="block" id="sites">
      <div class="container">
        <div class="sec-head">
          <div>
            <p class="eyebrow">04 · Websites &amp; AI Agents (live)</p>
            <h2 class="h2">Live Websites &amp; <em>Working AI.</em></h2>
          </div>
          <p class="sec-lead">
            Client sites, our own studio builds and one labelled concept site, all online right now. Open them on your phone, switch languages, talk to the voice agent.
          </p>
        </div>
        <div class="long-grid">''' + \
  site("site_fogline.jpg", "https://codenolimits.github.io/fogline-psychology-demo/", "Concept Site · Live Demo", "English",
       "Fogline Psychology — Private Practice", "A concept we built for a therapy practice, with sample content: calm layered-hills hero, booking page, intake and client portal page.", "fogline-psychology-demo") + \
  site("site_nitzan.jpg", "https://nitzan-shebagan.co.il", "Client Website · Live", "Hebrew · English · French",
       "Nitzan Shebagan — Garden Design &amp; Landscaping", "Trilingual showcase site for a Jerusalem landscaping company: cinematic hero, project videos, WhatsApp lead buttons.", "nitzan-shebagan.co.il") + \
  site("site_ava.jpg", "https://dreamnova-voice-demo.vercel.app", "AI Voice Agent · Live Demo", "English · French",
       "Ava — AI Phone Receptionist", "A working voice agent you can talk to: answers the call, detects urgency, books the appointment and hands a clean summary to the team.", "dreamnova-voice-demo.vercel.app") + \
  site("site_leeya.jpg", "https://leeya-3d-en.vercel.app", "Personal-Brand Website · Live", "English · Hebrew · French",
       "LeeyaMedia — YouTube Authority Studio", "Immersive 3D brand site for a YouTube strategist: scroll-driven scenes, sound design, three languages.", "leeya-3d-en.vercel.app") + \
  site("site_next.jpg", "https://dreamnova-next.vercel.app/en/", "Studio Website · Live", "English · French · Hebrew",
       "DreamNova — Our Own Studio Site", "Our flagship: WebGL hero, animated sequences, service catalogue and demos — the level we build for clients.", "dreamnova-next.vercel.app") + \
  site("site_3d.jpg", "https://dreamnova-3d-en.vercel.app/", "Studio Website · Live", "English · French · Hebrew",
       "DreamNova — Services &amp; Pricing", "Our second studio site: editorial type, a sculpted 3D hero, offers and prices on the page, and a 3D world to explore.", "dreamnova-3d-en.vercel.app") + '''
        </div>
      </div>
    </section>

'''
sub('    <!-- SECTION 4: OUR LONG-FORM EDITING PROCESS -->', sites + '    <!-- SECTION 5: OUR VIDEO PROCESS -->')
sub('<p class="eyebrow">04 · Built for 40–60 Min YouTube Episodes</p>', '<p class="eyebrow">05 · Video Workflow</p>')
sub('<h2 class="h2">How We Edit Your <em>Long-Form Videos.</em></h2>', '<h2 class="h2">How We Edit <em>Your Videos.</em></h2>')
s = re.sub(r'<h2>Let’s cut your next <em>long-form episode.</em></h2>\s*<p>.*?</p>', '''<h2>Let’s build your <em>next project.</em></h2>
            <p>
              Send a raw Drive folder, a website you want to beat, or just a voice note. David answers personally.
            </p>''', s, count=1, flags=re.S)
s = re.sub(r'<a class="btn btn--gold" href="https://www.instagram.com/dreamnovastudiobyamoregroup/"[^>]*>\s*<span>Reply on Instagram \(@dreamnovastudiobyamoregroup\)</span>',
           f'<a class="btn btn--gold" href="{WA}" target="_blank" rel="noopener">\n                <span>Start your project</span>', s, count=1)
s = re.sub(r'<a class="btn btn--glass" href="https://wa.me/972584921492\?text=Hey[^"]*"[^>]*>\s*<span>Direct WhatsApp \(\+972 58-492-1492\)</span>',
           '<a class="btn btn--glass" href="https://www.instagram.com/dreamnovastudiobyamoregroup/" target="_blank" rel="noopener">\n                <span>Instagram @dreamnovastudiobyamoregroup</span>', s, count=1)
sub('<span>Explore Full DreamNova Portfolio</span>', '<span>DreamNova Main Site</span>')
sub('© 2026 DreamNova Studio · David Amor · Prepared exclusively for Mike Nakh TV (@mikenakhtv)', '© 2026 DreamNova Studio · David Amor')
sub('dreamnova-next.vercel.app/en/portfolio ↗', 'dreamnova-next.vercel.app ↗')
# ── Modernisation du 08/12/2026 (demande de David) : palette sobre (noir, crème, un seul or),
#    preuve d'abord, une seule action (WhatsApp) répétée, ordre pensé pour le prospect. Aucun fait ajouté.
# 1) Héros : une accroche, une phrase, un bouton.
s = re.sub(r'<p class="hero__sub">.*?</p>', '''<p class="hero__sub">
          Long-form YouTube episodes, a 60-minute documentary, vertical reels in three languages and live websites. Press play right here.
        </p>''', s, count=1, flags=re.S)
s = re.sub(r'<div class="hero__actions">.*?</div>', f'''<div class="hero__actions">
          <a class="btn btn--gold" href="{WA}" target="_blank" rel="noopener">
            <span>Start your project</span>
            <span class="btn__ico">↗</span>
          </a>
          <a class="text-link" href="#long-form">See the work ↓</a>
        </div>''', s, count=1, flags=re.S)
# 2) Les chiffres du héros descendent dans « Workflow » : le premier écran ne porte qu'une idée.
m = re.search(r'\n\s*<div class="hero__specs">.*?</div>\n\s*</div>\n(?=\s*</div>\n\s*</section>)', s, flags=re.S)
specs = m.group(0); s = s.replace(specs, "\n", 1)
sub('        <div class="process-grid">', specs.strip("\n") + "\n\n        <div class=\"process-grid\">")
# 3) Ordre des preuves pour le prospect (créateurs, entreprises) : long, reels, sites, films.
cut = lambda a, b: s[s.index(a):s.index(b)]
M1, M2, M3, M4, M5 = ('    <!-- SECTION 1:', '    <!-- SECTION 2:', '    <!-- SECTION 3:',
                      '    <!-- SECTION 4: LIVE WEBSITES', '    <!-- SECTION 5: OUR VIDEO PROCESS -->')
long_, docs, shorts_, sites_ = cut(M1, M2), cut(M2, M3), cut(M3, M4), cut(M4, M5)
again = f'''    <div class="again"><p>Want this for your channel or your brand?</p>
      <a class="btn btn--gold" href="{WA}" target="_blank" rel="noopener"><span>Start your project</span><span class="btn__ico">↗</span></a>
    </div>

'''
s = s[:s.index(M1)] + long_ + shorts_ + again + sites_ + docs + s[s.index(M5):]
for old, new in [("02 · 1-Hour", "04 · 1-Hour"), ("03 · High-Retention", "02 · High-Retention"), ("04 · Websites", "03 · Websites")]:
    sub(old, new)
s = re.sub(r'<nav class="nav__links" aria-label="Sections">.*?</nav>', '''<nav class="nav__links" aria-label="Sections">
      <a href="#long-form">Long-Form</a>
      <a href="#shorts">Reels</a>
      <a href="#sites">Websites</a>
      <a href="#documentaries">Films</a>
      <a href="../luxury/">Luxury ↗</a>
      <a href="#process">Workflow</a>
    </nav>''', s, count=1, flags=re.S)
# 4) Un seul bouton or : WhatsApp. Les autres liens deviennent sobres.
sub('<a class="btn btn--gold btn--sm" href="https://drive.google.com/file/d/1H5q7hg7GIFa6bMQ-lVZ7xUhX7SRYy1hR/view"',
    '<a class="btn btn--glass btn--sm" href="https://drive.google.com/file/d/1H5q7hg7GIFa6bMQ-lVZ7xUhX7SRYy1hR/view"')
s = re.sub(r'(<span>Start your project \(\+972 58-492-1492\)</span>\s*<span class="btn__ico">↗</span>\s*</a>).*?</div>', r'''\1
            </div>
            <p class="cta-more"><a href="https://www.instagram.com/dreamnovastudiobyamoregroup/" target="_blank" rel="noopener">Instagram @dreamnovastudiobyamoregroup ↗</a>
              <a href="https://dreamnova-next.vercel.app/en/" target="_blank" rel="noopener">DreamNova main site ↗</a></p>''', s, count=1, flags=re.S)
sub('<span class="nav__badge">SELECTED WORK</span>', '')
# 5) Palette sobre, couche commune sur les vignettes (couleur rendue au survol et à la lecture).
sub('  </style>', '''
    /* ── Sobre (08/12/2026) ── */
    .hero { padding-top: clamp(104px, 13vw, 150px); padding-bottom: clamp(40px, 6vw, 80px); }
    .hero__bg { background: radial-gradient(50% 60% at 78% 10%, rgba(212,175,55,.10), transparent 70%), var(--bg); }
    .hero__title em, .h2 em, .cta-box h2 em { background: none; color: var(--gold-lt); }
    .hero__sub { color: var(--mute); max-width: 52ch; }
    .hero__actions { align-items: center; gap: 22px; }
    .text-link, .cta-more a { color: var(--ink); font-weight: 600; font-size: 15px; border-bottom: 1px solid var(--line2); padding-bottom: 2px; transition: border-color .3s; }
    .text-link:hover, .cta-more a:hover { border-color: var(--gold-lt); }
    .eyebrow { font: 500 12px/1.3 var(--f-body); letter-spacing: .04em; text-transform: none; color: var(--mute); background: none; box-shadow: none; padding: 0; }
    .pulse { display: none; }
    .tag, .tag--lang { font: 500 12px/1.3 var(--f-body); letter-spacing: .01em; text-transform: none; color: var(--dim); background: none; border: 0; padding: 0; }
    .tag:first-child { color: var(--mute); }
    .shell { background: linear-gradient(160deg, rgba(255,255,255,.07), rgba(255,255,255,.02) 45%, rgba(255,255,255,.04)); }
    .shell:hover { transform: none; }
    .spec-item b, .hero__sub strong { color: var(--ink); }
    .step-num { color: var(--dim); font-family: var(--f-body); font-weight: 500; letter-spacing: .04em; }
    .deliverables-list li::before { color: var(--dim); }
    .ext-link { color: var(--ink); }
    .cta-box { background: linear-gradient(180deg, #100d0a, #090705); }
    .v-cover img, .player-9x16 video:not(.is-on), .player-16x9 video:not(.is-on) { filter: saturate(.55) brightness(.78); transition: filter .5s var(--ease), transform .6s var(--ease); }
    .v-cover:hover img, .v-cover:focus-visible img, .player-9x16 video:hover { filter: none; }
    .v-cover__play { background: rgba(5,4,3,.72); border-color: rgba(244,239,230,.28); color: var(--ink); font-weight: 600; letter-spacing: .01em; }
    .v-cover:hover .v-cover__play { background: var(--ink); color: #0b0907; }
    #process .hero__specs { margin: 0 0 clamp(28px, 4vw, 48px); padding: 0 0 26px; border-top: 0; border-bottom: 1px solid var(--line2); }
    .again { padding: clamp(40px, 6vw, 72px) var(--pad); display: flex; flex-wrap: wrap; gap: 18px 28px; align-items: center; justify-content: center; border-bottom: 1px solid var(--line2); }
    .again p { font: 600 clamp(20px, 2.2vw, 28px)/1.2 var(--f-display); letter-spacing: -.02em; }
    .cta-more { margin-top: 22px !important; display: flex; flex-wrap: wrap; gap: 10px 24px; justify-content: center; }
    .hero { border-bottom: 0; }
    #long-form { padding-top: clamp(8px, 2vw, 24px); }
    #long-form .sec-head { margin-bottom: clamp(20px, 3vw, 36px); }
    @media (max-width: 760px) { #long-form .sec-lead { display: none; } }
    @media (max-width: 520px) { .hero__actions .btn { width: auto; } .again .btn { width: 100%; justify-content: space-between; } }
  </style>''')
sub('</body>', '''  <script>document.addEventListener('play', e => e.target.classList.add('is-on'), true);</script>
</body>''')
assert s.count('btn btn--gold') == 4, s.count('btn btn--gold')  # nav, héros, relance, fin : tous WhatsApp
assert not re.search(r"mike|nakh", s, re.I), re.findall(r".{40}(?:mike|nakh).{40}", s, re.I)
open("portfolio/index.html", "w", encoding="utf-8").write(s)
print("ok", len(s))
