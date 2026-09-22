# -*- coding: utf-8 -*-
import urllib.parse, os

CSS = open('styles.css', encoding='utf-8').read()
JS = open('script.js', encoding='utf-8').read()
LOGO_B64 = open('nav-lockup-b64.txt', encoding='ascii').read().strip()
LOGO_DATA_URI = f"data:image/png;base64,{LOGO_B64}"

def photo_uri(fname):
    b64 = open(fname, encoding='ascii').read().strip()
    return f"data:image/jpeg;base64,{b64}"

KUNDALAHALLI_BADMINTON_PHOTO = photo_uri('kundalahalli-badminton-b64.txt')
WHITEFIELD_FOOTBALL_PHOTO = photo_uri('whitefield-football-b64.txt')
WHITEFIELD_BADMINTON_PHOTO = photo_uri('whitefield-badminton-b64.txt')
ITPL_FOOTBALL_PHOTO = photo_uri('itpl-football-b64.txt')
ITPL_PICKLEBALL_PHOTO = photo_uri('itpl-pickleball-b64.txt')
ITPL_CRICKET_PHOTO = photo_uri('itpl-cricket-b64.txt')
JPNAGAR_BADMINTON_PHOTO = photo_uri('jpnagar-badminton-b64.txt')
JPNAGAR_PICKLEBALL_PHOTO = photo_uri('jpnagar-pickleball-b64.txt')
ECC_BOXCRICKET_PHOTO = photo_uri('ecc-boxcricket-b64.txt')
ECC_BADMINTON_PHOTO = photo_uri('ecc-badminton-b64.txt')
ECC_FOOTBALL_PHOTO = photo_uri('ecc-football-b64.txt')
RMN_POOL_PHOTO = photo_uri('rmn-pool-b64.txt')
RMN_BADMINTON_PHOTO = photo_uri('rmn-badminton-b64.txt')
KUNDALAHALLI_BADMINTON2_PHOTO = photo_uri('kund-badminton2-b64.txt')
KUNDALAHALLI_BADMINTON3_PHOTO = photo_uri('kund-badminton3-b64.txt')
KUNDALAHALLI_BADMINTON4_PHOTO = photo_uri('kund-badminton4-b64.txt')
FAVICON_DATA_URI = f"data:image/png;base64,{open('favicon-b64.txt', encoding='ascii').read().strip()}"
ECC_HERO_TURF_SQUARE = photo_uri('ecc-hero-turf-square-b64.txt')
ECC_HERO_TURF_4X3 = photo_uri('ecc-hero-turf-4x3-b64.txt')
MAHITHA_PHOTO = photo_uri('mahitha-photo-b64.txt')
MAHITHA_TEAM_PHOTO = photo_uri('mahitha-team-b64.txt')
MAHITHA_NCE_GROUP_PHOTO = photo_uri('mahitha-nce-group-b64.txt')

STAR = '<svg viewBox="0 0 24 24"><path d="M12 2l2.9 6.6 7.1.6-5.4 4.7 1.6 7-6.2-3.8L6 21l1.6-7L2.2 9.2l7.1-.6z"/></svg>'
ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 5l7 7-7 7"/></svg>'
PHONE_ICON = '<svg viewBox="0 0 24 24" fill="none" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72c.127.96.362 1.903.7 2.81a2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45c.907.338 1.85.573 2.81.7A2 2 0 0 1 22 16.92z"/></svg>'
PIN_ICON = '<svg viewBox="0 0 24 24" fill="none" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/></svg>'
WA_ICON = '<svg viewBox="0 0 24 24" fill="none" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M21 11.5a8.38 8.38 0 0 1-.9 3.8 8.5 8.5 0 0 1-7.6 4.7 8.38 8.38 0 0 1-3.8-.9L3 21l1.9-5.7a8.38 8.38 0 0 1-.9-3.8 8.5 8.5 0 0 1 4.7-7.6 8.38 8.38 0 0 1 3.8-.9h.5a8.48 8.48 0 0 1 8 8v.5z"/></svg>'
CLOCK_ICON = '<svg viewBox="0 0 24 24" fill="none" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.5 2"/></svg>'
MAIL_ICON = '<svg viewBox="0 0 24 24" fill="none" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="4" width="20" height="16" rx="2"/><path d="m2 7 10 6 10-6"/></svg>'
BURGER = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><path d="M3 6h18M3 12h18M3 18h18"/></svg>'
IG_ICON = '''<svg viewBox="0 0 48 48"><defs><linearGradient id="igGrad" x1="0%" y1="100%" x2="100%" y2="0%"><stop offset="0%" stop-color="#FFDD55"/><stop offset="35%" stop-color="#FF543E"/><stop offset="65%" stop-color="#C837AB"/><stop offset="100%" stop-color="#5F5FEF"/></linearGradient></defs><rect x="2" y="2" width="44" height="44" rx="13" fill="url(#igGrad)"/><rect x="13" y="13" width="22" height="22" rx="7" fill="none" stroke="#fff" stroke-width="2.6"/><circle cx="24" cy="24" r="6.2" fill="none" stroke="#fff" stroke-width="2.6"/><circle cx="32.8" cy="15.2" r="1.8" fill="#fff"/></svg>'''
INSTAGRAM_URL = "https://www.instagram.com/sportfit_banglore/"

ICONS = {
  'badminton': '<svg viewBox="0 0 24 24" fill="none" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M18.5 5.5 5.5 18.5"/><circle cx="19.5" cy="4.5" r="2"/><path d="M13 11l4-4M9 15l4-4M4 20l3-3"/></svg>',
  'cricket': '<svg viewBox="0 0 24 24" fill="none" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M8 9l8 6M16 9l-8 6"/></svg>',
  'football': '<svg viewBox="0 0 24 24" fill="none" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M12 3v18M3 12h18"/></svg>',
  'pickleball': '<svg viewBox="0 0 24 24" fill="none" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><rect x="4" y="4" width="16" height="16" rx="2"/><path d="M4 12h16M12 4v16"/></svg>',
  'swim': '<svg viewBox="0 0 24 24" fill="none" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M2 12c1.5 1.5 3 1.5 4.5 0s3-1.5 4.5 0 3 1.5 4.5 0 3-1.5 4.5 0M2 17c1.5 1.5 3 1.5 4.5 0s3-1.5 4.5 0 3 1.5 4.5 0 3-1.5 4.5 0M12 3v9"/></svg>',
  'kit': '<svg viewBox="0 0 24 24" fill="none" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="7" width="18" height="13" rx="2"/><path d="M8 7V5a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2"/></svg>',
  'coach': '<svg viewBox="0 0 24 24" fill="none" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M22 10L12 5 2 10l10 5 10-5z"/><path d="M6 12v5c0 1.5 3 3 6 3s6-1.5 6-3v-5"/></svg>',
  'tabletennis': '<svg viewBox="0 0 24 24" fill="none" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><circle cx="9" cy="9" r="6"/><path d="M13.5 13.5 21 21"/><circle cx="20" cy="20" r="1.4"/></svg>',
  'info': '<svg viewBox="0 0 24 24" fill="none" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M12 8h.01M11 12h1v5h1"/></svg>',
  'volleyball': '<svg viewBox="0 0 24 24" fill="none" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M12 3c3 3 3 15 0 18M4 8c4 2 12 2 16 0M4 16c4-2 12-2 16 0"/></svg>',
}

def icon(name, size=24):
    return ICONS[name]

def stars(n=5):
    return '<div class="review-stars">' + (STAR*n) + '</div>'

def nav(active_href, call_tel, call_label):
    home_cls = ' class="active"' if active_href == "index.html" else ''
    branches_cls = ' class="active"' if active_href == "branches" else ''
    return f'''<header class="site-header">
  <nav class="nav wrap">
    <a href="index.html" class="brand-logo">
      <img src="{LOGO_DATA_URI}" alt="Sportfit" class="brand-logo-img">
      <span class="brand-tagline">Turf &amp; Courts<br>Bengaluru</span>
    </a>
    <ul class="nav-links" id="navLinks">
      <li><a href="index.html"{home_cls}>Home</a></li>
      <li><a href="index.html#branches"{branches_cls}>Branches</a></li>
      <li><a href="index.html#why">Why Sportfit</a></li>
      <li><a href="index.html#contact">Contact</a></li>
    </ul>
    <div class="nav-actions">
      <a href="{INSTAGRAM_URL}" target="_blank" rel="noopener" class="nav-social" aria-label="Sportfit on Instagram">{IG_ICON}</a>
      <a href="tel:{call_tel}" class="btn btn-primary desktop-only">{PHONE_ICON} {call_label}</a>
      <button class="nav-toggle" id="navToggle" aria-label="Toggle menu" aria-expanded="false">{BURGER}</button>
    </div>
  </nav>
  __TICKER__
</header>'''

def ticker(items):
    row = ''.join(f'<span><span class="ticker-dot"></span> {t}</span>' for t in items)
    return f'''<div class="ticker"><div class="ticker-track">{row}{row}</div></div>'''

def footer():
    branches = [
        ('ecc.html', 'Sportfit ECC'),
        ('itpl.html', 'Sportfit ITPL'),
        ('whitefield.html', 'Sportfit Whitefield'),
        ('jpnagar.html', 'Sportfit JP Nagar'),
        ('kundalahalli.html', 'Sportfit Kundalahalli'),
        ('ramamurthynagar.html', 'Sportfit Ramamurthy Nagar'),
    ]
    b_list = ''.join(f'<li><a href="{h}">{n}</a></li>' for h, n in branches)
    return f'''<footer class="site-footer" id="contact">
  <div class="wrap">
    <div class="footer-grid">
      <div>
        <img src="{LOGO_DATA_URI}" alt="Sportfit" class="footer-logo-img">
        <p style="font-size:14px;max-width:34ch;">Floodlit turf, courts, nets and a pool across six Bengaluru neighbourhoods. Multi-sport, most branches open daily till late or round the clock.</p>
        <p style="font-family:'Space Mono',monospace;font-size:11px;text-transform:uppercase;letter-spacing:0.06em;color:var(--floodlight);margin-top:14px;">Coming soon: the Sportfit App &mdash; booking, coaching, membership &amp; tournaments.</p>
        <a href="{INSTAGRAM_URL}" target="_blank" rel="noopener" class="footer-social-link">{IG_ICON} @sportfit_banglore</a>
      </div>
      <div>
        <h5>Branches</h5>
        <ul>{b_list}</ul>
      </div>
      <div>
        <h5>Get in touch</h5>
        <ul>
          <li><a href="mailto:support@sportfitblr.in">support@sportfitblr.in</a></li>
          <li><a href="tel:+919606922995">Sportfit ECC &middot; 096069 22995</a></li>
          <li><a href="tel:+919606922994">Sportfit ITPL &middot; 096069 22994</a></li>
          <li><a href="tel:+919606503089">Sportfit Whitefield &middot; 096065 03089</a></li>
          <li><a href="tel:+918494984901">Sportfit JP Nagar &middot; 084949 84901</a></li>
          <li><a href="tel:+919743504189">Sportfit Kundalahalli &middot; 097435 04189</a></li>
          <li><a href="tel:+918046162318">Sportfit Ramamurthy Nagar &middot; 080 4616 2318</a></li>
        </ul>
      </div>
      <div>
        <h5>Legal</h5>
        <ul>
          <li><a href="privacy-policy.html">Privacy Policy</a></li>
          <li><a href="terms-and-conditions.html">Terms &amp; Conditions</a></li>
          <li><a href="account-deletion.html">Account Deletion</a></li>
          <li><a href="app-support.html">App Support</a></li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <span>&copy; <span data-year>2026</span> Sportfit. All rights reserved.</span>
      <span>Bengaluru, Karnataka</span>
    </div>
  </div>
</footer>'''

def quickfacts(address, phone_display, phone_tel, hours, rating_line):
    if phone_display.strip().startswith('<a'):
        phone_value = phone_display
    else:
        phone_value = f'<a href="tel:{phone_tel}">{phone_display}</a>'
    return f'''<div class="quickfacts reveal">
      <div class="quickfact"><div class="label">Address</div><div class="value">{address}</div></div>
      <div class="quickfact"><div class="label">Phone</div><div class="value">{phone_value}</div></div>
      <div class="quickfact"><div class="label">Hours</div><div class="value">{hours}</div></div>
      <div class="quickfact"><div class="label">Rating</div><div class="value">{rating_line}</div></div>
    </div>'''

def facility_grid(items, cols_style=''):
    cards = ''
    for i, f in enumerate(items, 1):
        cards += f'''<div class="facility-card reveal">
        <div class="icon">{icon(f["icon"])}</div>
        <div class="num mono">{i:02d}</div>
        <h4>{f["title"]}</h4>
        <p>{f["desc"]}</p>
      </div>'''
    style = f' style="{cols_style}"' if cols_style else ''
    return f'<div class="facility-grid"{style}>{cards}</div>'

def gallery_tile(label, grad, photo=None):
    if photo:
        return f'<div class="gallery-tile has-photo"><img src="{photo}" alt="{label}" loading="lazy"><span>{label}</span></div>'
    return f'<div class="gallery-tile" style="background:linear-gradient(160deg,{grad[0]},{grad[1]});"><span>{label}</span></div>'

def gallery(labels, grads, photos=None):
    photos = photos or {}
    idxs = sorted(photos.keys())
    tiles = ''.join(gallery_tile(labels[i], grads[i], photos[i]) for i in idxs)
    if not tiles:
        return ''
    style = ' style="grid-template-columns:repeat(auto-fit,minmax(220px,1fr));"' if len(idxs) < 4 else ''
    return f'<div class="gallery-strip reveal"{style}>{tiles}</div>'

def review_grid(reviews, ncols=3):
    cards = ''
    for r in reviews:
        who = f'<div class="who">{r["who"]}</div>' if r.get('who') else '<div class="who">Google review</div>'
        cards += f'''<div class="review-card reveal">
        {stars(r.get("n",5))}
        <p>{r["text"]}</p>
        {who}
      </div>'''
    maxw = "max-width:760px;" if ncols < 3 else ""
    style = f' style="grid-template-columns:repeat(auto-fit,minmax(240px,1fr));{maxw}"'
    return f'<div class="review-grid"{style}>{cards}</div>'

def contact_split(address, phone_display, phone_tel, whatsapp_tel, hours_note, maps_query, extra_row='', email=None, phone2_display=None, phone2_tel=None, corporate_note=True):
    wa = ''
    if whatsapp_tel:
        wa = f'''<div class="row">{WA_ICON}<div><div class="t">WhatsApp</div><a class="v" href="https://wa.me/{whatsapp_tel}" target="_blank" rel="noopener">Message on WhatsApp</a></div></div>'''
    mail = ''
    if email:
        mail = f'''<div class="row">{MAIL_ICON}<div><div class="t">Email</div><a class="v" href="mailto:{email}">{email}</a></div></div>'''
    phone2 = ''
    if phone2_display and phone2_tel:
        phone2 = f'''<div class="row">{PHONE_ICON}<div><div class="t">Phone (Alt)</div><a class="v" href="tel:{phone2_tel}">{phone2_display}</a></div></div>'''
    corp = ''
    if corporate_note:
        corp = '<p style="margin-top:16px;font-size:12.5px;color:var(--on-dark-soft);">Ask about special discounts for corporate tournaments.</p>'
    q = urllib.parse.quote_plus(maps_query)
    return f'''<div class="contact-split reveal">
      <div class="contact-info">
        <div class="row">{PIN_ICON}<div><div class="t">Address</div><div class="v">{address}</div></div></div>
        <div class="row">{PHONE_ICON}<div><div class="t">Phone</div><a class="v" href="tel:{phone_tel}">{phone_display}</a></div></div>
        {phone2}
        {wa}
        {mail}
        <div class="row">{CLOCK_ICON}<div><div class="t">Hours</div><div class="v">{hours_note}</div></div></div>
        {extra_row}
        <a href="tel:{phone_tel}" class="btn btn-primary btn-block" style="margin-top:26px;">Call to Book a Slot</a>
        {corp}
      </div>
      <iframe class="map-embed" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://www.google.com/maps?q={q}&output=embed"></iframe>
    </div>'''

def page(title, description, active_href, ticker_items, call_tel, call_label, body, extra_head=''):
    navhtml = nav(active_href, call_tel, call_label).replace('__TICKER__', ticker(ticker_items))
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{description}">
<link rel="icon" type="image/png" href="{FAVICON_DATA_URI}">
<style>
{CSS}
</style>
{extra_head}
</head>
<body>
{navhtml}
{body}
{footer()}
<script>
{JS}
</script>
</body>
</html>'''

# =========================================================
# BRANCH DATA
# =========================================================

BRANCHES_SUMMARY = [
    dict(num="01/06", href="ecc.html", name="Sportfit ECC", area="Pattandur Agrahara, Whitefield",
         chips=["Premium Hybrid Badminton &times;7", "Box Cricket", "Football Turf"], rating="4.4", count="194"),
    dict(num="02/06", href="itpl.html", name="Sportfit ITPL", area="Whitefield",
         chips=["Pickleball &times;5", "Astro Turf &times;4", "Semi-Olympic Pool"], rating="4.7", count="10"),
    dict(num="03/06", href="whitefield.html", name="Sportfit Whitefield", area="Immadihalli, Whitefield",
         chips=["Premium Hybrid Badminton", "Cricket &amp; Box Cricket", "Football"], rating="4.3", count="198"),
    dict(num="04/06", href="jpnagar.html", name="Sportfit JP Nagar", area="JP Nagar 7th Phase",
         chips=["Premium Hybrid Badminton", "Pickleball", "Cricket Nets"], rating="4.4", count="61 (Playo)"),
    dict(num="05/06", href="kundalahalli.html", name="Sportfit Kundalahalli", area="Munnekolala",
         chips=["Premium Hybrid Badminton", "More coming soon"], rating="4.6", count="11"),
    dict(num="06/06", href="ramamurthynagar.html", name="Sportfit Ramamurthy Nagar", area="Akshaya Nagar",
         chips=["Premium Hybrid Badminton &times;4", "Semi-Olympic Pool", "Table Tennis"], rating="4.1", count="212"),
]

# =========================================================
# HOMEPAGE
# =========================================================

def build_index():
    cards = ''
    for b in BRANCHES_SUMMARY:
        chips = ''.join(f'<span class="chip">{c}</span>' for c in b["chips"])
        cards += f'''<a href="{b['href']}" class="branch-card reveal">
        <span class="branch-num mono">{b['num']}</span>
        <h3>{b['name']}</h3>
        <span class="branch-area">{b['area']}</span>
        <div class="branch-facilities">{chips}</div>
        <div class="branch-foot">
          <span class="branch-rating">{STAR} {b['rating']} <span style="color:var(--on-dark-soft)">({b['count']})</span></span>
          <span class="branch-link">View Branch {ARROW}</span>
        </div>
      </a>'''

    body = f'''
<!-- ================= HERO ================= -->
<section class="hero on-dark" id="top">
  <div class="wrap hero-grid">
    <div>
      <span class="status-badge" data-live-status>Open now</span>
      <h1 style="margin-top:22px;">Pick a sport<br>to <em>play.</em></h1>
      <p style="font-family:'Space Mono',monospace;font-size:15px;letter-spacing:0.05em;color:var(--floodlight);margin-top:16px;text-transform:uppercase;font-weight:700;">All Sports. One Roof.</p>
      <p class="lede" style="margin-top:12px;">
        Six floodlit, multi-sport venues across Bengaluru &mdash; football turf, box cricket, badminton, pickleball, cricket nets, table tennis and a semi-Olympic pool, all booked with one phone call.
      </p>
      <div class="hero-actions">
        <a href="#branches" class="btn btn-primary">{ARROW} Explore Branches</a>
        <a href="tel:+919606922995" class="btn btn-ghost">Call Sportfit ECC</a>
      </div>
      <div class="hero-stats">
        <div class="hero-stat"><b><span data-count-to="6">0</span></b><span>Bengaluru Branches</span></div>
        <div class="hero-stat"><b><span data-count-to="7">0</span></b><span>Sports &amp; Activities</span></div>
        <div class="hero-stat"><b>4.1&ndash;4.7{STAR}</b><span>Google Rating Range</span></div>
        <div class="hero-stat"><b class="mono">Daily</b><span>Most Branches Open Late / 24&times;7</span></div>
      </div>
    </div>
    <div class="floodlight-panel">
      <img src="{ECC_HERO_TURF_SQUARE}" alt="Sportfit ECC floodlit football turf at night">
    </div>
  </div>
</section>

<!-- ================= BRANCHES ================= -->
<section id="branches">
  <div class="wrap">
    <div class="section-head reveal">
      <div><span class="eyebrow">Our Locations</span><h2>Six branches.<br>One sport away.</h2></div>
      <p class="lede">Every Sportfit branch is a floodlit, multi-sport venue &mdash; pick the one closest to you and check what's on offer.</p>
    </div>
    <div class="branch-grid" style="grid-template-columns:repeat(auto-fit,minmax(300px,1fr));">{cards}</div>
  </div>
</section>

<!-- ================= WHY SPORTFIT ================= -->
<section id="why" style="background:var(--paper);">
  <div class="wrap">
    <div class="section-head reveal">
      <div><span class="eyebrow">Why Sportfit</span><h2>Built for people who<br>actually show up to play.</h2></div>
    </div>
    <div class="feature-grid">
      <div class="feature reveal"><div class="icon">{icon('football')}</div><h4>FIFA-spec turf</h4><p>9-a-side, FIFA-approved football turf at ECC, plus astro pitches at ITPL and Whitefield &mdash; proper bounce, proper grip.</p></div>
      <div class="feature reveal"><div class="icon">{icon('badminton')}</div><h4>Six neighbourhoods, one standard</h4><p>Premium hybrid badminton courts run consistently across ECC, Whitefield, JP Nagar and Ramamurthy Nagar.</p></div>
      <div class="feature reveal"><div class="icon">{icon('swim')}</div><h4>Beyond the turf</h4><p>Cricket nets, pickleball, table tennis and a semi-Olympic temperature-controlled pool at Ramamurthy Nagar.</p></div>
      <div class="feature reveal"><div class="icon">{icon('coach')}</div><h4>Coaching on request</h4><p>JP Nagar and Ramamurthy Nagar run structured coaching for kids through advanced players.</p></div>
    </div>
  </div>
</section>

<!-- ================= CTA BAND ================= -->
<section class="cta-band" style="padding-top:0;padding-bottom:0;">
  <div class="wrap" style="padding-top:56px;padding-bottom:56px;flex-direction:column;align-items:flex-start;">
    <div>
      <h2>Ready to play?</h2>
      <p>Call your nearest branch and lock your slot</p>
      <p style="font-family:'Space Mono',monospace;font-size:12px;text-transform:uppercase;letter-spacing:0.06em;margin-top:10px;opacity:0.85;">Ask about special discounts for corporate tournaments</p>
    </div>
    <div class="hero-actions" style="margin-top:28px;width:100%;">
      <a href="tel:+919606922995" class="btn btn-outline" style="border-color:var(--pitch);">Call ECC &middot; 096069 22995</a>
      <a href="tel:+919606922994" class="btn btn-outline" style="border-color:var(--pitch);">Call ITPL &middot; 096069 22994</a>
      <a href="tel:+919606503089" class="btn btn-outline" style="border-color:var(--pitch);">Call Whitefield &middot; 096065 03089</a>
      <a href="tel:+918494984901" class="btn btn-outline" style="border-color:var(--pitch);">Call JP Nagar &middot; 084949 84901</a>
      <a href="tel:+919743504189" class="btn btn-outline" style="border-color:var(--pitch);">Call Kundalahalli &middot; 097435 04189</a>
      <a href="tel:+918046162318" class="btn btn-outline" style="border-color:var(--pitch);">Call Ramamurthy Nagar &middot; 080 4616 2318</a>
    </div>
  </div>
</section>

<!-- ================= APP TEASER ================= -->
<section style="background:var(--pitch-2);padding:44px 0;">
  <div class="wrap" style="display:flex;align-items:center;justify-content:center;gap:16px;flex-wrap:wrap;text-align:center;">
    <span class="status-badge" style="background:rgba(255,201,74,0.14);color:var(--floodlight);border-color:rgba(255,201,74,0.35);">Coming Soon</span>
    <p style="margin:0;color:var(--on-dark-soft);font-size:14.5px;max-width:52ch;">The Sportfit App &mdash; booking, coaching, membership &amp; tournaments, all in one place.</p>
  </div>
</section>
'''
    ticker_items = [f'{b["name"]} &mdash; {b["area"]}' for b in BRANCHES_SUMMARY]
    return page(
        "Sportfit — Turf, Courts, Nets &amp; Pool Across Bengaluru",
        "Sportfit runs floodlit multi-sport turfs, courts and a pool across six Bengaluru locations — ECC, ITPL, Whitefield, JP Nagar, Kundalahalli and Ramamurthy Nagar.",
        "index.html", ticker_items, "+919606922995", "Call Now", body
    )

# =========================================================
# FULL BRANCH PAGE BUILDER (ECC / ITPL / Whitefield / JP Nagar / Ramamurthy Nagar)
# =========================================================

def build_branch_page(cfg):
    hero_note = cfg.get('operator_note', '')
    note_html = ''
    if hero_note:
        note_html = f'''<div class="reveal" style="margin-top:18px;padding:14px 18px;border-radius:12px;background:rgba(255,201,74,0.1);border:1px solid rgba(255,201,74,0.3);font-size:13.5px;color:var(--on-dark-soft);max-width:60ch;">
          <strong style="color:var(--floodlight);">Note:</strong> {hero_note}
        </div>'''

    booking_row = ''
    if cfg.get('booking_url'):
        booking_row = f'''<div class="row">{icon('info')}<div><div class="t">Also bookable via</div><a class="v" href="{cfg['booking_url']}" target="_blank" rel="noopener">{cfg['booking_label']}</a></div></div>'''

    qf_phone_display = cfg['phone_display']
    if cfg.get('phone2_display') and cfg.get('phone2_tel'):
        qf_phone_display = f'<a href="tel:{cfg["phone_tel"]}">{cfg["phone_display"]}</a> / <a href="tel:{cfg["phone2_tel"]}">{cfg["phone2_display"]}</a>'

    body = f'''
<!-- ================= BRANCH HERO ================= -->
<section class="hero on-dark" style="padding-bottom:0;">
  <div class="wrap" style="position:relative;z-index:1;">
    <span class="eyebrow on-dark">Branch {cfg['num']} &middot; {cfg['area']}</span>
    <div style="display:flex;align-items:flex-end;justify-content:space-between;gap:24px;flex-wrap:wrap;margin-top:16px;">
      <h1 style="font-size:clamp(2.4rem,5.6vw,4.2rem);">{cfg['name']}</h1>
      {cfg['status_badge']}
    </div>
    <p class="lede" style="margin-top:14px;">{cfg['tagline']}</p>
    {note_html}
    {quickfacts(cfg['address'], qf_phone_display, cfg['phone_tel'], cfg['hours'], cfg['rating_line'])}
  </div>
  <div style="height:64px;"></div>
</section>

<!-- ================= FACILITIES ================= -->
<section>
  <div class="wrap">
    <div class="section-head reveal"><div><span class="eyebrow">On the field</span><h2>What you can book<br>at {cfg['name']}.</h2></div></div>
    {facility_grid(cfg['facilities'], cfg.get('facility_style',''))}
  </div>
</section>

{cfg.get('extra_sections', '')}

<!-- ================= GALLERY ================= -->
<section style="background:var(--paper);padding-top:0;">
  <div class="wrap">
    <div class="section-head reveal">
      <div><span class="eyebrow">On site</span><h2>A look around the venue.</h2></div>
      <a href="{cfg['maps_search_url']}" target="_blank" rel="noopener" class="btn btn-outline">View on Google Maps</a>
    </div>
    {gallery(cfg['gallery_labels'], cfg['gallery_grads'], cfg.get('gallery_photos'))}
  </div>
</section>

<!-- ================= REVIEWS ================= -->
<section>
  <div class="wrap">
    <div class="section-head reveal"><div><span class="eyebrow">Player feedback</span><h2>What people are saying.</h2></div></div>
    {review_grid(cfg['reviews'], cfg.get('review_cols',3))}
    <p style="margin-top:18px;"><a href="{cfg['maps_search_url']}" target="_blank" rel="noopener" class="branch-link" style="color:var(--turf);display:inline-flex;">Read more reviews on Google {ARROW}</a></p>
  </div>
</section>

<!-- ================= CONTACT / MAP ================= -->
<section style="background:var(--paper);">
  <div class="wrap">
    <div class="section-head reveal"><div><span class="eyebrow">Find &amp; book</span><h2>Get to {cfg['name']}.</h2></div></div>
    {contact_split(cfg['address'], cfg['phone_display'], cfg['phone_tel'], cfg.get('whatsapp_tel'), cfg['hours_note'], cfg['maps_query'], booking_row, cfg.get('email'), cfg.get('phone2_display'), cfg.get('phone2_tel'))}
  </div>
</section>
'''
    return page(
        f"{cfg['name']} — {cfg['area']} | Sportfit",
        cfg['meta_desc'],
        "branches", cfg['ticker_items'], cfg['phone_tel'], f"Call {cfg['short_name']}", body
    )


def data_table(headers, rows, label_first_col=True):
    th = ''.join(f'<th>{h}</th>' for h in headers)
    body = ''
    for row in rows:
        tds = ''
        for i, cell in enumerate(row):
            cls = ' class="label-cell"' if (i == 0 and label_first_col) else ''
            tds += f'<td{cls}>{cell}</td>'
        body += f'<tr>{tds}</tr>'
    return f'''<div class="table-wrap"><table class="data-table">
      <thead><tr>{th}</tr></thead>
      <tbody>{body}</tbody>
    </table></div>'''

def coaching_partner_clinch():
    fee_table = data_table(
        ["Classes / Week", "Monthly Fee"],
        [["5 Days/week", "Rs. 4,200"], ["4 Days/week", "Rs. 3,800"], ["3 Days/week", "Rs. 3,400"]]
    )
    weekday_table = data_table(
        ["Monday &ndash; Friday", "Level"],
        [["4:30 PM &ndash; 5:30 PM", "Beginner / Intermediate"], ["5:30 PM &ndash; 6:30 PM", "Beginner / Intermediate"]]
    )
    weekend_table = data_table(
        ["Weekend Batch", "Fee"],
        [["Sat 4:00&ndash;5:30 PM &middot; Sun 10:00&ndash;11:00 AM", "Rs. 2,800 / month"]]
    )
    return f'''<section style="background:var(--paper);padding-top:0;">
  <div class="wrap">
    <div class="section-head reveal"><div><span class="eyebrow">Coaching Partner</span><h2>Badminton Coaching<br>with Clinch.</h2></div></div>
    <div class="partner-card reveal">
      <div class="partner-head">
        <div>
          <h3>Clinch Badminton Academy</h3>
          <div class="partner-sub">Hosted at Sportfit Whitefield &middot; Beginner &amp; Intermediate batches</div>
        </div>
        <span class="partner-pill">{STAR.replace('<svg viewBox="0 0 24 24">','<svg viewBox="0 0 24 24" style="width:12px;height:12px;fill:currentColor;">')} 1 Free Trial Class for All</span>
      </div>
      <div class="table-grid-2">
        <div class="table-block"><h4>Monthly Fee by Frequency</h4>{fee_table}</div>
        <div class="table-block"><h4>Weekday Batch Timing</h4>{weekday_table}</div>
      </div>
      <div class="table-block"><h4>Weekend Batch</h4>{weekend_table}</div>
      <div class="partner-foot">
        <span style="font-size:13px;color:var(--ink-soft);">Call Sportfit Whitefield to book your free trial class.</span>
        <a href="tel:+919606503089" class="btn btn-outline">Call to Book Trial</a>
      </div>
    </div>
  </div>
</section>'''

def coaching_partner_rosh():
    kids_timing = data_table(
        ["Kids Batch", "Monday &ndash; Friday", "Saturday &ndash; Sunday"],
        [["Slot 1", "4 PM &ndash; 5 PM", "9 AM &ndash; 10 AM"],
         ["Slot 2", "5 PM &ndash; 6 PM", "10 AM &ndash; 11 AM"],
         ["Slot 3", "6 PM &ndash; 7 PM", "4 PM &ndash; 5 PM"]]
    )
    adult_timing = data_table(
        ["Adults Batch", "Monday &ndash; Friday", "Saturday &ndash; Sunday"],
        [["Slot 1", "6 AM &ndash; 7 AM", "8 AM &ndash; 9 AM"],
         ["Slot 2", "6 PM &ndash; 7 PM", "&mdash;"]]
    )
    inter_adv_timing = data_table(
        ["Batch", "Monday &ndash; Friday"],
        [["Intermediate", "5 AM&ndash;7 AM &middot; 5 PM&ndash;7 PM"],
         ["Advance", "5 AM&ndash;8:30 AM &middot; 10:30 AM&ndash;1:30 PM"]]
    )
    kids_fee = data_table(
        ["Kids Batch", "5 Days/week", "3 Days/week", "Weekend"],
        [["1 Month", "Rs. 4,000", "Rs. 3,000", "Rs. 2,500"],
         ["3 Month", "Rs. 11,000", "Rs. 8,000", "Rs. 7,000"],
         ["6 Month", "Rs. 22,000", "Rs. 16,000", "Rs. 14,000"],
         ["12 Month", "Rs. 44,000", "Rs. 32,000", "Rs. 28,000"]]
    )
    adult_fee = data_table(
        ["Adult Batch", "5 Days/week", "3 Days/week", "Weekend"],
        [["1 Month", "Rs. 5,000", "Rs. 3,500", "Rs. 3,000"],
         ["3 Month", "Rs. 14,000", "Rs. 9,500", "Rs. 8,000"],
         ["6 Month", "Rs. 28,000", "Rs. 19,000", "Rs. 15,000"],
         ["12 Month", "Rs. 56,000", "Rs. 38,000", "Rs. 30,000"]]
    )
    inter_adv_fee = data_table(
        ["Batch", "1 Month Fee"],
        [["Intermediate &middot; 5 Days/week", "Rs. 7,000"],
         ["Intermediate &middot; 3 Days/week", "Rs. 5,000"],
         ["Advance &middot; 1 Session", "Rs. 10,000"],
         ["Advance &middot; 2 Sessions", "Rs. 15,000"]]
    )
    return f'''<section style="background:var(--paper);padding-top:0;">
  <div class="wrap">
    <div class="section-head reveal"><div><span class="eyebrow">Coaching Partner</span><h2>Badminton Coaching<br>with Rosh Academy.</h2></div></div>
    <div class="partner-card reveal">
      <div class="partner-head">
        <div>
          <h3>Rosh Badminton Academy</h3>
          <div class="partner-sub">Hosted at Sportfit ECC Road &middot; Kids, Adults, Intermediate &amp; Advance batches</div>
        </div>
        <a href="https://www.instagram.com/roshs_badmintonacademy/" target="_blank" rel="noopener" class="partner-pill">Follow on Instagram</a>
      </div>

      <div class="table-block"><h4>Kids Batch &mdash; Timing</h4>{kids_timing}</div>
      <div class="table-block"><h4>Kids Batch &mdash; Coaching Fee</h4>{kids_fee}</div>

      <div class="table-block"><h4>Adults Batch &mdash; Timing</h4>{adult_timing}</div>
      <div class="table-block"><h4>Adult Batch &mdash; Coaching Fee</h4>{adult_fee}</div>

      <div class="table-block"><h4>Intermediate &amp; Advance &mdash; Timing</h4>{inter_adv_timing}</div>
      <div class="table-block"><h4>Intermediate &amp; Advance &mdash; Coaching Fee</h4>{inter_adv_fee}</div>

      <div class="table-block">
        <h4>Student Spotlight</h4>
        <div class="athlete-card reveal">
          <div class="athlete-photo"><img src="{MAHITHA_PHOTO}" alt="Mahitha Naidu Surisetty, badminton player at Rosh Badminton Academy"></div>
          <div class="athlete-body">
            <div class="athlete-tag">Rising Star of Indian Badminton</div>
            <h3>Mahitha Naidu Surisetty</h3>
            <div class="athlete-sub">Under-15 Girls &middot; Age 12 &middot; Coach: Rahul Rawat &middot; Rosh Badminton Academy</div>
            <div class="athlete-highlight"><strong>Selected to represent India at the Asian level in badminton</strong> &mdash; a proud moment for Sportfit ECC and Rosh Badminton Academy.</div>
            <div class="athlete-stats">
              <div class="athlete-stat"><div class="k">All India Ranking &middot; Singles</div><div class="v">Main Draw</div></div>
              <div class="athlete-stat"><div class="k">All India Ranking &middot; Doubles</div><div class="v">#3</div></div>
              <div class="athlete-stat"><div class="k">Karnataka U15 State Rank</div><div class="v">#1 &middot; Singles</div></div>
              <div class="athlete-stat"><div class="k">Titles</div><div class="v">Karnataka State Champion</div></div>
            </div>
            <div class="athlete-medals">
              <div class="athlete-medal"><b>4</b><span>Total Medals</span></div>
              <div class="athlete-medal"><b>1</b><span>Gold</span></div>
              <div class="athlete-medal"><b>2</b><span>Silver</span></div>
              <div class="athlete-medal"><b>1</b><span>Bronze</span></div>
              <div class="athlete-medal"><b>4</b><span>Major Tournaments</span></div>
            </div>
          </div>
        </div>
        <div class="gallery-strip reveal" style="grid-template-columns:repeat(auto-fit,minmax(260px,1fr));margin-top:14px;">
          {gallery_tile("Team lineup, national squad", GRADS[0], MAHITHA_TEAM_PHOTO)}
          {gallery_tile("National Centre of Excellence squad", GRADS[1], MAHITHA_NCE_GROUP_PHOTO)}
        </div>
      </div>

      <div class="partner-foot">
        <span style="font-size:13px;color:var(--ink-soft);">Registration fee: <strong style="color:var(--ink);">Rs. 1,000</strong> &middot; Venue: Sportfit ECC Road</span>
        <a href="tel:+919606922995" class="btn btn-outline">Call to Enrol</a>
      </div>
    </div>
  </div>
</section>'''

def coaching_program_jpnagar():
    fee_table = data_table(
        ["Category", "Monthly Fee"],
        [["Beginner &mdash; 5 Days/Week", "Rs. 4,499"],
         ["Beginner &mdash; 3 Days/Week", "Rs. 2,999"],
         ["Intermediate &mdash; 5 Days/Week", "Rs. 6,499"],
         ["Intermediate &mdash; 3 Days/Week", "Rs. 4,500"],
         ["Advanced &mdash; 5 Days/Week", "Rs. 12,000"],
         ["Elite &mdash; Without Accommodation", "Rs. 22,000"],
         ["Elite &mdash; With Accommodation &amp; Food", "Rs. 30,000"]]
    )
    mail_icon = '<svg viewBox="0 0 24 24" fill="none" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="4" width="20" height="16" rx="2"/><path d="m2 7 10 6 10-6"/></svg>'
    return f'''<section style="background:var(--paper);padding-top:0;">
  <div class="wrap">
    <div class="section-head reveal"><div><span class="eyebrow">Coaching Program</span><h2>Badminton Coaching<br>at Sportfit JP Nagar.</h2></div></div>
    <div class="partner-card reveal">
      <div class="partner-head">
        <div>
          <h3>Beginner to Elite Batches</h3>
          <div class="partner-sub">Structured monthly programs &middot; Elite batch includes optional accommodation &amp; food</div>
        </div>
      </div>
      <div class="table-block"><h4>Monthly Fee by Level</h4>{fee_table}</div>

      <div class="table-block">
        <h4>Coaching Contacts</h4>
        <div class="coach-grid">
          <div class="coach-card">
            <h5>Harshit Mishra</h5>
            <div class="coach-role">Academy Contact</div>
            <div class="coach-detail">{PHONE_ICON}<a href="tel:+916393669962">+91 63936 69962</a></div>
            <div class="coach-detail">{mail_icon}<a href="mailto:harshitmishrabd@gmail.com">harshitmishrabd@gmail.com</a></div>
          </div>
          <div class="coach-card">
            <h5>Sagar Raghuvanshi</h5>
            <div class="coach-role">Badminton Coach</div>
            <div class="coach-detail">{PHONE_ICON}<a href="tel:+917879070658">+91 78790 70658</a></div>
            <div class="coach-detail">{mail_icon}<a href="mailto:sagarlf1hp@gmail.com">sagarlf1hp@gmail.com</a></div>
            <div class="coach-detail">{PIN_ICON}<span>JP Nagar, Bengaluru</span></div>
          </div>
        </div>
      </div>

      <div class="partner-foot">
        <span style="font-size:13px;color:var(--ink-soft);">Venue: Sportfit JP Nagar &middot; Call the branch or reach out directly to enrol.</span>
        <a href="tel:+918494984901" class="btn btn-outline">Call to Enrol</a>
      </div>
    </div>
  </div>
</section>'''

def coaching_program_jpnagar_cricket():
    fee_table = data_table(
        ["Frequency", "Monthly Fee"],
        [["Weekly &mdash; 3 Days/Week", "Rs. 3,000"],
         ["Weekly &mdash; 5 Days/Week", "Rs. 4,000"]]
    )
    return f'''<section style="background:var(--paper);">
  <div class="wrap">
    <div class="section-head reveal"><div><span class="eyebrow">Coaching Program</span><h2>Cricket Coaching<br>at Sportfit JP Nagar.</h2></div></div>
    <div class="partner-card reveal">
      <div class="partner-head">
        <div>
          <h3>Cricket Coaching</h3>
          <div class="partner-sub">Weekly programs &middot; 3 or 5 days a week</div>
        </div>
      </div>
      <div class="table-block"><h4>Monthly Fee by Frequency</h4>{fee_table}</div>
      <div class="partner-foot">
        <span style="font-size:13px;color:var(--ink-soft);">Venue: Sportfit JP Nagar &middot; Call the branch to enrol.</span>
        <a href="tel:+918494984901" class="btn btn-outline">Call to Enrol</a>
      </div>
    </div>
  </div>
</section>'''


def academy_card(name, icon_name, tag, note=None):
    note_html = f'<p style="margin-top:10px;font-size:12.5px;color:var(--ink-faint);">{note}</p>' if note else ''
    return f'''<div class="facility-card reveal">
      <div class="icon">{icon(icon_name)}</div>
      <h4>{name}</h4>
      <p>{tag}</p>
      {note_html}
    </div>'''

def academy_partners_section(heading, subtitle, academies):
    cards = ''.join(academy_card(**a) for a in academies)
    return f'''<section style="background:var(--paper);padding-top:0;">
  <div class="wrap">
    <div class="section-head reveal">
      <div><span class="eyebrow">Academy Partners</span><h2>{heading}</h2></div>
      <p class="lede">{subtitle}</p>
    </div>
    <div class="facility-grid" style="grid-template-columns:repeat(auto-fit,minmax(240px,1fr));">{cards}</div>
  </div>
</section>'''

LIVE_BADGE = '<span class="status-badge" data-live-status>Open now</span>'




def static_badge(text, open_style=True):
    if open_style:
        return f'<span class="status-badge">{text}</span>'
    return f'<span class="status-badge" style="background:rgba(255,201,74,0.14);color:var(--floodlight);border-color:rgba(255,201,74,0.35);">{text}</span>'

GRADS = [("#9B2226","#1A0E0F"), ("#5C1A1C","#1A0E0F"), ("#C4383C","#2A1214"), ("#16324F","#1A0E0F")]

# ---------- ECC ----------
ecc = dict(
    num="01/06", name="Sportfit ECC", short_name="ECC", area="Pattandur Agrahara, Whitefield",
    tagline="Ecumenical Christian Center, Pattandur Agrahara &mdash; badminton, box cricket and football turf under full flood-lighting.",
    status_badge=LIVE_BADGE,
    address="Ecumenical Christian Center, ECC Rd, Pattandur Agrahara, Whitefield, Bengaluru, Karnataka 560066",
    phone_display="096069 22995", phone_tel="+919606922995", whatsapp_tel="919606922995",
    phone2_display="096069 22994", phone2_tel="+919606922994",
    hours="Daily &middot; 5 AM &ndash; 12 AM", hours_note="Open daily, 5 AM &ndash; 12 AM",
    rating_line="4.4 &#9733; &middot; 194 Google reviews",
    facilities=[
        dict(icon="badminton", title="7 Premium Hybrid Badminton Courts", desc="BWF hybrid courts with synthetic flooring &mdash; built for fast rallies and reliable grip, indoors and floodlit."),
        dict(icon="cricket", title="Box Cricket Ground", desc="9-a-side box cricket ground with full netting &mdash; quick-format games for friend groups and corporate leagues."),
        dict(icon="football", title="Football Turf", desc="9-a-side, FIFA-approved turf &mdash; proper bounce and grip for serious 5-a-side to 9-a-side matches."),
    ],
    gallery_labels=["Badminton courts","Box cricket ground","Football turf","Floodlit at night"], gallery_grads=GRADS,
    gallery_photos={0: ECC_BADMINTON_PHOTO, 1: ECC_BOXCRICKET_PHOTO, 2: ECC_HERO_TURF_4X3},
    reviews=[
        dict(text="Players call out the badminton setup specifically, calling it a solid option for the area &mdash; the courts are a regular draw on their own.", n=4),
        dict(text="Reviewers consistently rate the lighting and flooring quality highly, though several note the hourly pricing runs on the higher side.", n=4),
        dict(text="Some feedback flags that per-hour rates, especially for cricket and football slots, feel steep compared to nearby venues.", n=4),
    ],
    maps_search_url="https://www.google.com/search?q=sportfit+ecc", maps_query="Sportfit Ecumenical Christian Center ECC Rd Pattandur Agrahara Whitefield Bengaluru 560066",
    ticker_items=["7 BWF hybrid badminton courts","9-a-side box cricket ground","9-a-side FIFA-approved football turf","<span class=\"lit\">4.4 &#9733; &middot; 194 Google reviews</span>"],
    meta_desc="Sportfit ECC in Pattandur Agrahara, Whitefield: 7 BWF hybrid badminton courts, 9-a-side box cricket ground and a FIFA-approved 9-a-side football turf. Open daily till 12 AM.",
    email="support@sportfitblr.in",
    booking_url="https://playo.co/venues/whitefield-bengaluru/sportfit-ecc-whitefield-bengaluru", booking_label="Book via Playo",
    extra_sections=coaching_partner_rosh() + academy_partners_section(
        "Other Coaching Partners at Sportfit ECC.",
        "Alongside Rosh Badminton Academy, Shooterz also runs coaching on-site.",
        [dict(name="Shooterz Academy", icon_name="football", tag="Football &amp; Cricket Coaching")]
    ),
)

# ---------- ITPL ----------
itpl = dict(
    num="02/06", name="Sportfit ITPL", short_name="ITPL", area="Whitefield",
    tagline="Pickleball, astro turf, cricket nets and an indoor pool &mdash; a multi-sport venue built for training seriously or playing casually.",
    status_badge=static_badge("Hours Vary by Sport", open_style=False),
    address="Ecumenical Christian Centre, ECC Rd, Pattandur Agrahara, Whitefield, Bengaluru, Karnataka 560066",
    phone_display="096069 22994", phone_tel="+919606922994", whatsapp_tel="919606922994",
    phone2_display="096069 22995", phone2_tel="+919606922995",
    hours="Pickleball: 5 AM&ndash;12 AM &middot; Football &amp; Cricket: 5 AM&ndash;10 PM",
    hours_note="Pickleball: 5 AM &ndash; 12 AM &middot; Football &amp; Cricket: 5 AM &ndash; 10 PM",
    rating_line="4.7 &#9733; &middot; 10 Google reviews",
    facilities=[
        dict(icon="pickleball", title="5 Pickleball Courts", desc="Indoor synthetic courts for consistent bounce and play, whatever the weather is doing outside."),
        dict(icon="football", title="4 Astro Turf Pitches", desc="New astro turf pitches set up for football and box cricket &mdash; quick-format matches, day or night."),
        dict(icon="cricket", title="5 Cricket Nets", desc="Dedicated nets with ample run-up space &mdash; built for players who want serious, focused practice."),
        dict(icon="swim", title="Semi-Olympic Indoor Pool", desc="A temperature-controlled, semi-Olympic indoor pool &mdash; swim year-round regardless of the weather outside."),
        dict(icon="volleyball", title="Volleyball &amp; Throwball", desc="Courts set up for both volleyball and throwball &mdash; casual games or structured play."),
    ],
    facility_style="grid-template-columns:repeat(auto-fit,minmax(250px,1fr));",
    gallery_labels=["Pickleball courts","Astro turf pitches","Cricket nets","Floodlit at night"], gallery_grads=[GRADS[3],GRADS[0],GRADS[1],GRADS[2]],
    gallery_photos={0: ITPL_PICKLEBALL_PHOTO, 1: ITPL_FOOTBALL_PHOTO, 2: ITPL_CRICKET_PHOTO},
    reviews=[
        dict(text="Reviewers recommend it as a spot worth visiting in Bengaluru, calling out the centre itself as part of the draw.", who="&mdash; Sandeep Gowda, Google review"),
        dict(text="Players describe it as a good place to get outdoor games in, fitting for both casual and regular play.", who="&mdash; Rajesh Ramu, Google review"),
    ],
    review_cols=2,
    maps_search_url="https://www.google.com/search?q=sportfit+itpl", maps_query="Sportfit Ecumenical Christian Centre ECC Rd Pattandur Agrahara Whitefield Bengaluru 560066",
    ticker_items=["5 indoor synthetic pickleball courts","4 astro turf pitches","Semi-Olympic indoor pool &middot; volleyball &amp; throwball","<span class=\"lit\">4.7 &#9733; &middot; 10 Google reviews</span>"],
    meta_desc="Sportfit ITPL in Whitefield: 5 indoor synthetic pickleball courts, 4 astro turf pitches, 5 cricket nets and access to Cult Swimming. Open daily till 12 AM.",
    email="plsportsecc@gmail.com",
    booking_url="https://playo.co/venues/whitefield-bengaluru/sportfit-itpl-whitefield-bengaluru", booking_label="Book via Playo",
    extra_sections=academy_partners_section(
        "Academy Partners at Sportfit ITPL.",
        "Specialist academies running dedicated programs across football, cricket and swimming.",
        [
            dict(name="Real Madrid Football", icon_name="football", tag="Football Coaching", note="Delivered by Conscient Sports"),
            dict(name="King&rsquo;s Football Academy", icon_name="football", tag="Football Coaching"),
            dict(name="Alchemy", icon_name="coach", tag="Sports Academy"),
            dict(name="Shooterz Cricket Academy", icon_name="cricket", tag="Cricket Coaching"),
            dict(name="Swimming Coaching", icon_name="swim", tag="Cult Swimming", note="Schedule &amp; pricing to be updated soon"),
        ]
    ),
)

# ---------- WHITEFIELD ----------
whitefield = dict(
    num="03/06", name="Sportfit Whitefield", short_name="Whitefield", area="Immadihalli, Whitefield",
    tagline="Premium hybrid badminton courts (24/7), plus cricket and football courts, in Immadihalli.",
    status_badge=static_badge("Badminton Open 24/7"),
    address="30 Feet, Immadihalli Main Rd, Hagadur, Immadihalli, Whitefield, Bengaluru, Karnataka 560066",
    phone_display="096065 03089", phone_tel="+919606503089", whatsapp_tel="919606503089",
    hours="Badminton: 24/7 &middot; Football/Box Cricket: 5 AM&ndash;10:30 PM",
    hours_note="Badminton: open 24/7 &middot; Football &amp; Box Cricket: 5 AM &ndash; 10:30 PM",
    rating_line="4.3 &#9733; &middot; 198 Google reviews",
    facilities=[
        dict(icon="badminton", title="Premium Hybrid Badminton Courts", desc="Whitefield's signature hybrid badminton courts &mdash; open 24/7, bookable via the Playo app for an extra discount."),
        dict(icon="cricket", title="Cricket &amp; Box Cricket", desc="Courts set up for both full cricket practice and quick box-cricket games, 5 AM to 10:30 PM."),
        dict(icon="football", title="Football Courts", desc="Football courts for evening matches, open 5 AM to 10:30 PM daily."),
        dict(icon="kit", title="Cricket Bats Available", desc="Forgot your kit? Cricket bats are available on site, so you don't need to carry your own."),
    ],
    facility_style="grid-template-columns:repeat(auto-fit,minmax(250px,1fr));",
    gallery_labels=["Hybrid badminton courts","Cricket courts","Football courts","Floodlit at night"], gallery_grads=GRADS,
    gallery_photos={0: WHITEFIELD_BADMINTON_PHOTO, 2: WHITEFIELD_FOOTBALL_PHOTO},
    reviews=[
        dict(text="Reviewers describe the courts as excellent and well maintained, with staff repeatedly praised as friendly."),
        dict(text="Feedback calls it a good spot for box cricket, though a few mention the playing area runs a little smaller than expected."),
        dict(text="Guests specifically highlight how clean the washrooms and change rooms are kept."),
    ],
    maps_search_url="https://www.google.com/search?q=sportfit+whitefield", maps_query="Sportfit 30 Feet Immadihalli Main Rd Hagadur Whitefield Bengaluru 560066",
    ticker_items=["Premium hybrid badminton &middot; open 24/7","Cricket, box cricket &amp; football &middot; 5 AM&ndash;10:30 PM","Book via Playo app for extra discount","<span class=\"lit\">4.3 &#9733; &middot; 198 Google reviews</span>"],
    meta_desc="Sportfit Whitefield in Immadihalli: premium hybrid badminton courts open 24/7, plus cricket, box cricket and football courts. Cricket bats available on site.",
    booking_url="https://playo.co/venues/whitefield-bengaluru/sportfit-whitefield-bengaluru", booking_label="Book via Playo (extra discount)",
    email="sportfitblr@gmail.com",
    extra_sections=coaching_partner_clinch() + academy_partners_section(
        "Football Academies at Sportfit Whitefield.",
        "Independent football coaching partners running programs on our turf.",
        [
            dict(name="Glacier Football Academy", icon_name="football", tag="Football Coaching"),
            dict(name="Play India Football Academy", icon_name="football", tag="Football Coaching"),
        ]
    ),
)

# ---------- JP NAGAR ----------
jpnagar = dict(
    num="04/06", name="Sportfit JP Nagar", short_name="JP Nagar", area="JP Nagar 7th Phase",
    tagline="A premium multi-sport club for badminton, pickleball and cricket nets, with coaching for every level.",
    status_badge=static_badge("Open till 11 PM"),
    address="No. 104, Changamaraju Farm, 2nd Main Rd, Guru Raghavendra Nagar, Eswara Layout, JP Nagar 7th Phase, Bengaluru, Karnataka 560078",
    phone_display="084949 84901", phone_tel="+918494984901", whatsapp_tel="918494984901",
    hours="Daily &middot; 5 AM &ndash; 11 PM", hours_note="Open daily, 5 AM &ndash; 11 PM",
    rating_line="4.4 &#9733; &middot; 61 reviews (Playo)",
    facilities=[
        dict(icon="badminton", title="Premium Hybrid Badminton Courts", desc="Premium courts at the centre of this multi-sport club &mdash; consistent surface, good lighting, plenty of side space."),
        dict(icon="pickleball", title="Pickleball", desc="Dedicated pickleball courts for a sport that's quickly picking up pace across the city."),
        dict(icon="cricket", title="Cricket Nets", desc="Practice nets for players who want to work on their game away from a full pitch."),
        dict(icon="coach", title="Coaching Programs", desc="Professional coaching for kids, beginners, intermediate and advanced players across the club's sports."),
    ],
    facility_style="grid-template-columns:repeat(auto-fit,minmax(250px,1fr));",
    gallery_labels=["Badminton courts","Pickleball courts","Cricket nets","Floodlit at night"], gallery_grads=[GRADS[2],GRADS[3],GRADS[1],GRADS[0]],
    gallery_photos={0: JPNAGAR_BADMINTON_PHOTO, 1: JPNAGAR_PICKLEBALL_PHOTO},
    reviews=[
        dict(text="Visitors describe the venue as a nice place to play, calling out the atmosphere as a highlight."),
        dict(text="Reviewers note there's enough seating space on site, plus a comfortable buffer between the court and the walls."),
        dict(text="A few players suggest visiting early morning or in the evening for the best overall experience."),
    ],
    maps_search_url="https://www.google.com/search?q=sportfit+jp+nagar", maps_query="Sportfit No 104 Changamaraju Farm 2nd Main Rd Eswara Layout JP Nagar 7th Phase Bengaluru 560078",
    ticker_items=["Premium hybrid badminton, pickleball &amp; cricket nets","Coaching for every level","Book via the Playo app","<span class=\"lit\">4.4 &#9733; &middot; 61 reviews (Playo)</span>"],
    meta_desc="Sportfit JP Nagar in JP Nagar 7th Phase: premium hybrid badminton courts, pickleball, cricket nets and professional coaching. Open daily, 5 AM to 11 PM.",
    booking_url="https://playo.co/venues/eswara%20layout/sportfit-jp-nagar-eswara-layout-bengaluru", booking_label="Book via Playo",
    email="sportfitjpnagar@gmail.com",
    extra_sections=coaching_program_jpnagar() + coaching_program_jpnagar_cricket(),
)

# ---------- RAMAMURTHY NAGAR ----------
ramamurthynagar = dict(
    num="06/06", name="Sportfit Ramamurthy Nagar", short_name="Ramamurthy Nagar", area="Akshaya Nagar, Ramamurthy Nagar",
    tagline="Four premium hybrid courts and a semi-Olympic, temperature-controlled indoor pool &mdash; Sportfit's most complete single-site setup.",
    status_badge=static_badge("Check Hours", open_style=False),
    operator_note="This branch is currently run by Cult.fit under the Sportfit name. Facility details here may be updated as operations evolve.",
    address="1, 5th B Cross Rd, Akshaya Nagar 1st Block, Akshaya Nagar, Ramamurthy Nagar, Bengaluru, Karnataka 560016",
    phone_display="080 4616 2318", phone_tel="+918046162318", whatsapp_tel=None,
    hours="Hours vary through the week", hours_note="Timing varies by day &mdash; call ahead to confirm before you visit",
    rating_line="4.1 &#9733; &middot; 212 Google reviews",
    facilities=[
        dict(icon="badminton", title="4 Premium Hybrid Badminton Courts", desc="Four premium hybrid-surface courts, built for serious badminton rallies with consistent bounce."),
        dict(icon="swim", title="Semi-Olympic Indoor Pool", desc="A temperature-controlled, semi-Olympic swimming pool &mdash; swim year-round regardless of the weather outside."),
        dict(icon="tabletennis", title="Table Tennis", desc="Table tennis facility on site for casual games and focused practice alike."),
        dict(icon="coach", title="Swimming &amp; Badminton Coaching", desc="Structured coaching available for beginners through advanced players, across both swimming and badminton."),
    ],
    facility_style="grid-template-columns:repeat(auto-fit,minmax(250px,1fr));",
    gallery_labels=["Semi-Olympic pool","Hybrid badminton courts","Table tennis","Floodlit at night"], gallery_grads=[GRADS[3],GRADS[0],GRADS[1],GRADS[2]],
    gallery_photos={0: RMN_POOL_PHOTO, 1: RMN_BADMINTON_PHOTO},
    reviews=[
        dict(text="Reviewers describe the space as well maintained and cosy &mdash; a comfortable spot for a cardio session."),
        dict(text="Coaching gets called out specifically, with reviewers rating the coaches here as excellent."),
    ],
    review_cols=2,
    maps_search_url="https://www.google.com/search?q=sportfit+ramamurthy+nagar", maps_query="1 5th B Cross Rd Akshaya Nagar 1st Block Ramamurthy Nagar Bengaluru 560016",
    ticker_items=["4 premium hybrid badminton courts","Semi-Olympic, temperature-controlled pool","Table tennis &amp; structured coaching","<span class=\"lit\">4.1 &#9733; &middot; 212 Google reviews</span>"],
    meta_desc="Sportfit Ramamurthy Nagar in Akshaya Nagar: 4 premium hybrid badminton courts and a semi-Olympic, temperature-controlled indoor pool, plus table tennis and coaching.",
)

for cfg in [ecc, itpl, whitefield, jpnagar, ramamurthynagar]:
    fname = cfg['short_name'].lower().replace(' ', '') + '.html'
    # explicit filenames to match footer/nav links
    mapping = {'ecc':'ecc.html','itpl':'itpl.html','whitefield':'whitefield.html','jpnagar':'jpnagar.html','ramamurthynagar':'ramamurthynagar.html'}
    key = cfg['short_name'].lower().replace(' ', '')
    fname = mapping.get(key, fname)
    open(fname, 'w', encoding='utf-8').write(build_branch_page(cfg))
    print(fname, "built")

# =========================================================
# KUNDALAHALLI — lighter page (facility list not yet provided)
# =========================================================

def build_kundalahalli():
    body = f'''
<section class="hero on-dark" style="padding-bottom:0;">
  <div class="wrap" style="position:relative;z-index:1;">
    <span class="eyebrow on-dark">Branch 05/06 &middot; Munnekolala</span>
    <div style="display:flex;align-items:flex-end;justify-content:space-between;gap:24px;flex-wrap:wrap;margin-top:16px;">
      <h1 style="font-size:clamp(2.4rem,5.6vw,4.2rem);">Sportfit Kundalahalli</h1>
      {static_badge("Open 24 Hours")}
    </div>
    <p class="lede" style="margin-top:14px;">Our Munnekolala branch, rated 4.6 by players &mdash; badminton is confirmed on-site, with the rest of the facility list being added to this page.</p>
    {quickfacts("Mvn Reddy Building, Silver Springs Layout, Munnekolala, Bengaluru, Karnataka 560037", "097435 04189", "+919743504189", "Open 24 hours", "4.6 &#9733; &middot; 11 Google reviews")}
  </div>
  <div style="height:64px;"></div>
</section>

<section>
  <div class="wrap">
    <div class="section-head reveal"><div><span class="eyebrow">On the field</span><h2>What you can book<br>at Sportfit Kundalahalli.</h2></div></div>
    <div class="facility-grid" style="grid-template-columns:repeat(auto-fit,minmax(250px,1fr));">
      <div class="facility-card reveal">
        <div class="icon">{icon('badminton')}</div>
        <div class="num mono">01</div>
        <h4>Premium Hybrid Badminton Courts</h4>
        <p>Badminton is confirmed at this branch &mdash; call ahead for current court availability and rates.</p>
      </div>
      <div class="facility-card reveal">
        <div class="icon">{icon('info')}</div>
        <h4>More facilities coming soon</h4>
        <p>The rest of the facility list for Sportfit Kundalahalli is being finalised. Call the branch directly for current offerings and pricing beyond badminton.</p>
      </div>
    </div>
  </div>
</section>

<section style="background:var(--paper);padding-top:0;">
  <div class="wrap">
    <div class="section-head reveal">
      <div><span class="eyebrow">On site</span><h2>A look around the venue.</h2></div>
    </div>
    <div class="gallery-strip reveal" style="grid-template-columns:repeat(auto-fit,minmax(220px,1fr));">
      {gallery_tile("Badminton courts", GRADS[0], KUNDALAHALLI_BADMINTON_PHOTO)}
      {gallery_tile("Badminton courts", GRADS[1], KUNDALAHALLI_BADMINTON2_PHOTO)}
      {gallery_tile("Badminton courts", GRADS[2], KUNDALAHALLI_BADMINTON3_PHOTO)}
      {gallery_tile("Badminton courts", GRADS[3], KUNDALAHALLI_BADMINTON4_PHOTO)}
    </div>
  </div>
</section>

<section style="background:var(--paper);">
  <div class="wrap">
    <div class="section-head reveal"><div><span class="eyebrow">Find &amp; book</span><h2>Get to Sportfit Kundalahalli.</h2></div></div>
    {contact_split("Mvn Reddy Building, Silver Springs Layout, Munnekolala, Bengaluru, Karnataka 560037", "097435 04189", "+919743504189", "919743504189", "Open 24 hours, every day", "Mvn Reddy Building Silver Springs Layout Munnekolala Bengaluru 560037", email="dmse4us@gmail.com")}
  </div>
</section>
'''
    return page(
        "Sportfit Kundalahalli — Munnekolala | Sportfit",
        "Sportfit Kundalahalli in Munnekolala, Bengaluru: badminton courts confirmed on-site. Open 24 hours, rated 4.6 by players. Full facility details coming soon.",
        "branches", ["Sportfit Kundalahalli &middot; Munnekolala","Badminton courts confirmed","Open 24 hours","<span class=\"lit\">4.6 &#9733; &middot; 11 Google reviews</span>"],
        "+919743504189", "Call Kundalahalli", body
    )

open('kundalahalli.html', 'w', encoding='utf-8').write(build_kundalahalli())
print("kundalahalli.html built")

def legal_hero(eyebrow_text, title, updated):
    return f'''<section class="legal-hero">
  <div class="wrap">
    <span class="eyebrow">{eyebrow_text}</span>
    <h1>{title}</h1>
    <p class="updated">Last updated: {updated}</p>
  </div>
</section>'''

LEGAL_TICKER = ["Sportfit &middot; Six branches across Bengaluru", "Questions about this page? Contact us below", "Sportfit &middot; Six branches across Bengaluru", "Questions about this page? Contact us below"]

def build_privacy_policy():
    body = legal_hero("Legal", "Privacy Policy", "5 September 2026") + f'''
<section style="padding-bottom:0;">
  <div class="wrap legal-content">
    <div class="legal-note"><strong>In short:</strong> we collect the contact details you give us to confirm bookings and respond to enquiries, we don't sell your data, and you can ask us to delete it at any time.</div>

    <h2>1. Who we are</h2>
    <p>Sportfit operates floodlit multi-sport venues across six locations in Bengaluru: ECC, ITPL, Whitefield, JP Nagar, Kundalahalli and Ramamurthy Nagar. This policy explains what personal information we collect through our website, phone/WhatsApp bookings, coaching programs, and the Sportfit App (once launched), and how we use it.</p>

    <h2>2. Information we collect</h2>
    <p>We collect information you provide directly to us, including:</p>
    <ul>
      <li><strong>Contact details</strong> &mdash; name, phone number, and email address, when you call, WhatsApp, email, or book a slot at any branch.</li>
      <li><strong>Booking information</strong> &mdash; branch, sport, date and time of your booking or coaching enrolment.</li>
      <li><strong>Coaching &amp; membership details</strong> &mdash; for players enrolling in academy programs (e.g. Rosh Academy, Clinch, Shooterz), the information needed to register you or your child for coaching batches.</li>
      <li><strong>App data (once the Sportfit App launches)</strong> &mdash; account details, device information, and in-app booking or payment history.</li>
    </ul>
    <p>We do not knowingly collect sensitive personal data such as government ID numbers or financial account details through this website.</p>

    <h2>3. How we use your information</h2>
    <ul>
      <li>To confirm and manage your court, turf, or coaching bookings.</li>
      <li>To contact you about your booking, schedule changes, or venue updates.</li>
      <li>To respond to enquiries sent by phone, WhatsApp, or email.</li>
      <li>To coordinate coaching program enrolment with our academy partners.</li>
      <li>To improve our facilities and services.</li>
    </ul>

    <h2>4. Third-party services</h2>
    <p>Some bookings are made through third-party platforms we work with, including <strong>Playo</strong> (for slot booking at select branches) and <strong>Cult.fit</strong> (which currently operates Sportfit Ramamurthy Nagar). When you book through these platforms, their own privacy policies also apply to the information you provide them. Independent coaching academies operating at our venues (such as Rosh Academy, Clinch, Shooterz, Glacier, Play India, Real Madrid Football by Conscient Sports, King&rsquo;s Football Academy, and Alchemy) may separately collect information for their own coaching registration &mdash; please refer to their own policies for that data.</p>
    <p>We do not sell your personal information to advertisers or data brokers.</p>

    <h2>5. Children&rsquo;s data</h2>
    <p>Our coaching programs include batches for children. Where a child is enrolled in coaching, we collect contact information from a parent or guardian, and use it solely to coordinate that coaching program.</p>

    <h2>Sportfit Coach / Trainer App</h2>
    <p>The Sportfit Coach app is an operations tool provided for authorised adult academy staff. For coach accounts, we process name, email, phone number, and authentication tokens. The app processes athlete data (such as attendance and coaching remarks) purely on behalf of the academy. The Coach app is not offered to children. Data collected via the Coach app is encrypted in transit and stored securely on Google Cloud for academy operations. Coach accounts can be deleted within the app's Profile section or by contacting support.</p>

    <h2>6. Cookies &amp; tracking</h2>
    <p>Our website does not currently use cookies, analytics scripts, or third-party tracking. If this changes in the future, we will update this policy accordingly.</p>

    <h2>7. Data retention &amp; security</h2>
    <p>We retain your contact and booking information only as long as needed to provide our services and respond to your enquiries, or as required by law. We take reasonable measures to protect the information we hold, though no method of storage or transmission can be guaranteed 100% secure.</p>

    <h2>8. Your rights</h2>
    <p>You can ask us at any time to access, correct, or delete the personal information we hold about you. See our <a href="account-deletion.html">Account Deletion</a> page for how to request this.</p>

    <h2>9. Changes to this policy</h2>
    <p>We may update this policy from time to time, including as the Sportfit App launches and evolves. The &ldquo;Last updated&rdquo; date at the top of this page will reflect the most recent revision.</p>

    <h2>10. Contact us</h2>
    <p>For any privacy-related questions or requests, email us at <a href="mailto:support@sportfitblr.in">support@sportfitblr.in</a>, or contact your nearest branch directly.</p>

    <div class="legal-note"><strong>Note:</strong> this policy is intended as a clear, good-faith description of our data practices for players and app store review. It is not a substitute for legal advice &mdash; we recommend having it reviewed by a lawyer before final publication, particularly once in-app payments or accounts are introduced.</div>
  </div>
</section>'''
    return page(
        "Privacy Policy | Sportfit",
        "Sportfit's Privacy Policy: what personal information we collect, how it's used, and how to request deletion of your data.",
        "legal", LEGAL_TICKER, "+919606922995", "Call Sportfit ECC", body
    )

def build_terms():
    body = legal_hero("Legal", "Terms &amp; Conditions", "5 September 2026") + f'''
<section style="padding-bottom:0;">
  <div class="wrap legal-content">
    <div class="legal-toc">
      <div class="t">On this page</div>
      <ul>
        <li><a href="#bookings">Bookings &amp; reservations</a></li>
        <li><a href="#cancellations">Cancellations &amp; refunds</a></li>
        <li><a href="#coaching">Coaching programs &amp; academy partners</a></li>
        <li><a href="#conduct">Venue rules &amp; conduct</a></li>
        <li><a href="#liability">Liability &amp; assumption of risk</a></li>
        <li><a href="#corporate">Corporate &amp; tournament bookings</a></li>
        <li><a href="#media">Photography &amp; CCTV</a></li>
        <li><a href="#minors">Minors</a></li>
        <li><a href="#law">Governing law</a></li>
      </ul>
    </div>

    <p>These Terms &amp; Conditions govern your use of Sportfit&rsquo;s venues, bookings, and (once launched) the Sportfit App, across all six Bengaluru branches. By booking a slot, enrolling in a coaching program, or using our venues, you agree to these terms.</p>

    <h2 id="bookings">1. Bookings &amp; reservations</h2>
    <p>Slots can be booked by phone, WhatsApp, or through the Playo app at participating branches. A booking is only confirmed once acknowledged by branch staff. Please arrive on time &mdash; late arrival may reduce your playing time without a change to the fee, at the branch&rsquo;s discretion.</p>

    <h2 id="cancellations">2. Cancellations &amp; refunds</h2>
    <p>Cancellation and refund terms may vary by branch and booking channel. As a general guide:</p>
    <ul>
      <li>Cancellations made with reasonable advance notice may be eligible for rescheduling.</li>
      <li>No-shows and late cancellations may not be refunded.</li>
      <li>Bookings made through Playo follow Playo&rsquo;s own cancellation policy.</li>
    </ul>
    <p>Please confirm the specific cancellation window and refund terms with your branch at the time of booking.</p>

    <h2 id="coaching">3. Coaching programs &amp; academy partners</h2>
    <p>Coaching programs at Sportfit venues (including Rosh Academy, Clinch, Shooterz, Glacier Football Academy, Play India Football Academy, Real Madrid Football by Conscient Sports, King&rsquo;s Football Academy, and Alchemy) are run by independent third-party academies. Sportfit provides the venue; enrolment, coaching fees, batch timings, and coaching quality are the responsibility of the respective academy. Registration fees and coaching fees, once paid to an academy, follow that academy&rsquo;s own refund policy.</p>

    <h2 id="conduct">4. Venue rules &amp; conduct</h2>
    <ul>
      <li>Appropriate sports footwear is required on all courts and turf.</li>
      <li>Outside food, glass containers, and smoking are not permitted on playing surfaces.</li>
      <li>Players are expected to treat staff, coaches, and other players with respect.</li>
      <li>Any damage to equipment or facilities caused by misuse may be charged to the responsible party.</li>
    </ul>

    <h2 id="liability">5. Liability &amp; assumption of risk</h2>
    <p>Sports and physical activity carry an inherent risk of injury. By using Sportfit venues, you acknowledge this risk and participate at your own discretion. Sportfit takes reasonable care to maintain safe facilities, but is not liable for injuries arising from normal play, except where caused by our proven negligence. We recommend players warm up appropriately and use suitable protective equipment for their sport.</p>

    <h2 id="corporate">6. Corporate &amp; tournament bookings</h2>
    <p>Special rates are available for corporate tournaments and large group bookings &mdash; contact your nearest branch to discuss availability and pricing. Corporate bookings may be subject to a separate written agreement.</p>

    <h2 id="media">7. Photography &amp; CCTV</h2>
    <p>Our venues may use CCTV for security purposes. Sportfit may also photograph or film general venue activity for marketing purposes (e.g. social media). If you'd prefer not to be featured in promotional photos or video, please let branch staff know.</p>

    <h2 id="minors">8. Minors</h2>
    <p>Players under 18 participating in open play or coaching programs must be enrolled or accompanied by a parent or guardian, who accepts these terms on the minor&rsquo;s behalf.</p>

    <h2 id="law">9. Governing law</h2>
    <p>These terms are governed by the laws of India, with the courts of Bengaluru, Karnataka having jurisdiction over any disputes.</p>

    <h2>10. Changes to these terms</h2>
    <p>We may update these terms from time to time. Continued use of our venues or the Sportfit App after changes are posted constitutes acceptance of the revised terms.</p>

    <h2>11. Contact us</h2>
    <p>Questions about these terms can be sent to <a href="mailto:support@sportfitblr.in">support@sportfitblr.in</a>, or raised with your nearest branch.</p>

    <div class="legal-note"><strong>Note:</strong> these terms are a solid starting draft covering the essentials &mdash; bookings, cancellations, coaching partners, and liability &mdash; but the specific cancellation windows, refund percentages, and liability language should be reviewed by a lawyer and matched to your actual operating policies before publishing, especially given the injury-risk and refund clauses.</div>
  </div>
</section>'''
    return page(
        "Terms &amp; Conditions | Sportfit",
        "Sportfit's Terms & Conditions covering bookings, cancellations, coaching programs, venue rules, and liability across all branches.",
        "legal", LEGAL_TICKER, "+919606922995", "Call Sportfit ECC", body
    )

def build_account_deletion():
    body = legal_hero("Legal", "Account Deletion", "5 September 2026") + f'''
<section style="padding-bottom:0;">
  <div class="wrap legal-content">
    <p>You can request deletion of your personal data held by Sportfit at any time, whether it was collected through a phone booking, WhatsApp, email, coaching enrolment, or (once launched) the Sportfit App.</p>

    <h2>Right now: bookings via phone, WhatsApp &amp; Playo</h2>
    <p>Sportfit doesn&rsquo;t yet have in-app user accounts &mdash; bookings today are handled by branch staff over phone, WhatsApp, or through Playo. To request deletion of any personal data we hold about you:</p>
    <div class="support-card">
      <h3>Email us</h3>
      <p style="margin-bottom:0;">Send a deletion request to <a href="mailto:support@sportfitblr.in">support@sportfitblr.in</a> with the subject line &ldquo;Data Deletion Request&rdquo;, including your name and the phone number used for your bookings. We aim to complete deletion requests within 30 days.</p>
    </div>
    <p>If you booked through Playo, you can also manage or delete your Playo account data directly within the Playo app, in addition to contacting us.</p>

    <h2>Once the Sportfit App launches</h2>
    <p>When the Sportfit App becomes available, you&rsquo;ll be able to request account deletion directly from within the app, under <strong>Settings &rarr; Account &rarr; Delete Account</strong>. This will remove your profile, booking history, and any saved preferences from our systems, in line with our <a href="privacy-policy.html">Privacy Policy</a>.</p>

    <h2>Delete a Sportfit Coach / Trainer Account</h2>
    <p>If you are an authorised academy coach or staff member using the Sportfit Coach app, you have two ways to delete your account:</p>
    <ul>
      <li><strong>Inside the app:</strong> Open the app, navigate to <strong>Profile &amp; account</strong>, and select <strong>Delete my account permanently</strong>. Review the explanation and confirm.</li>
      <li><strong>By request:</strong> If you cannot access the app, submit a deletion request through our <a href="/app-support.html">support page</a> using your registered staff email address. We may verify your identity and academy association before deletion.</li>
    </ul>
    <p><strong>What is removed:</strong> Deleting a coach account removes your login credentials, contact details, profile text, and notification tokens. Operational records (like attendance logs and broadcasts you created) may be retained in anonymised form for academy operations, safety, and legal compliance.</p>

    <h2>What gets deleted</h2>
    <ul>
      <li>Your name, phone number, and email address held in our records.</li>
      <li>Your booking and coaching enrolment history.</li>
      <li>Any account or profile data created in the Sportfit App.</li>
    </ul>
    <p>Some information may be retained where required by law (for example, financial records for tax purposes) even after an account deletion request.</p>

    <h2>Questions</h2>
    <p>If you have any questions about this process, email <a href="mailto:support@sportfitblr.in">support@sportfitblr.in</a>.</p>
  </div>
</section>'''
    return page(
        "Account Deletion | Sportfit",
        "How to request deletion of your personal data and account information from Sportfit.",
        "legal", LEGAL_TICKER, "+919606922995", "Call Sportfit ECC", body
    )

def build_app_support():
    body = legal_hero("Legal", "App Support", "5 September 2026") + f'''
<section style="padding-bottom:0;">
  <div class="wrap legal-content">
    <p>Need help with the Sportfit App, or ran into a bug or booking issue? We're here to help.</p>

    <div class="support-card">
      <h3>Dedicated app support email</h3>
      <p style="margin-bottom:0;"><a href="mailto:support@sportfitblr.in">support@sportfitblr.in</a><br>For app troubleshooting, bugs, login issues, and booking or payment problems within the app. We aim to respond within 1&ndash;2 business days.</p>
    </div>

    <h2>When you write in, please include:</h2>
    <ul>
      <li>Your name and the phone number linked to your booking (if applicable).</li>
      <li>Your device type and OS (e.g. iPhone 14, iOS 18 / Samsung Galaxy S23, Android 15).</li>
      <li>A short description of the issue, and a screenshot if possible.</li>
    </ul>

    <h2>Common issues</h2>
    <h3>App won&rsquo;t open or keeps crashing</h3>
    <p>Try force-closing the app and reopening it, or restarting your device. If the issue continues, make sure you&rsquo;re on the latest version of the app from the App Store or Play Store.</p>
    <h3>Booking not showing up</h3>
    <p>Bookings can take a few minutes to sync. If it still doesn&rsquo;t appear after refreshing, contact the branch directly to confirm your slot, and email us the details so we can investigate.</p>
    <h3>Payment issue</h3>
    <p>If a payment was deducted but your booking wasn&rsquo;t confirmed, don&rsquo;t rebook &mdash; email us with your payment reference and we&rsquo;ll sort it out.</p>

    <h2>Booking or venue questions (not app-related)?</h2>
    <p>For questions about slot availability, court timings, or coaching programs at a specific branch, it&rsquo;s fastest to contact that branch directly &mdash; see every branch&rsquo;s number in the footer below, or visit its <a href="index.html#branches">branch page</a>.</p>
  </div>
</section>'''
    return page(
        "App Support | Sportfit",
        "Get help with the Sportfit App — troubleshooting, bugs, and booking or payment support.",
        "legal", LEGAL_TICKER, "+919606922995", "Call Sportfit ECC", body
    )

open('privacy-policy.html', 'w', encoding='utf-8').write(build_privacy_policy())
print("privacy-policy.html built")
open('terms-and-conditions.html', 'w', encoding='utf-8').write(build_terms())
print("terms-and-conditions.html built")
open('account-deletion.html', 'w', encoding='utf-8').write(build_account_deletion())
print("account-deletion.html built")
open('app-support.html', 'w', encoding='utf-8').write(build_app_support())
print("app-support.html built")

open('index.html', 'w', encoding='utf-8').write(build_index())
print("index.html built")


