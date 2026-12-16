#!/usr/bin/env python3
"""
Static site generator for the Action Roofing & Construction redesign.

Run from anywhere:   python3 _build/build.py
It writes every page (index.html + sub-pages) into the project root, sharing one
header, footer, chatbot and design system (assets/css/site.css, assets/js/site.js).
Edit content here (or in _build/home.html for the home page), then re-run.
"""
import math, pathlib, json, html as H

ROOT = pathlib.Path(__file__).resolve().parent.parent
BUILD = ROOT / '_build'
PHONE, TEL = '(512) 844.1802', 'tel:+15128441802'
ADDR1, ADDR2 = '7200 Ranch Road 2243', 'Georgetown, TX 78628'
GOOGLE_REVIEWS = 'https://search.google.com/local/reviews?placeid=ChIJ3QCIBU3NRIYREaZ3LlAX090'
SOCIAL = [('Facebook', 'https://www.facebook.com/ActionRoofingAustin', 'fb'), ('Instagram', 'https://www.instagram.com/actionroofingaustin/', 'ig'),
          ('YouTube', 'https://www.youtube.com/channel/UChh6774T4N_P_-NXEiGswqA', 'yt'), ('LinkedIn', 'https://www.linkedin.com/company/action-roofing-austin/', 'in')]
LOGO = 'https://sp-ao.shortpixel.ai/client/to_auto,q_glossy,ret_img,w_700,h_317/https://actionroofingaustin.com/wp-content/uploads/2022/03/action-roofing-logo.png'


def img(path, w=1400):
    """Optimised CDN URL for an image already hosted on the client's WordPress uploads."""
    return f'https://sp-ao.shortpixel.ai/client/to_auto,q_glossy,ret_img,w_{w}/https://actionroofingaustin.com/wp-content/uploads/{path}'


# Real photos from the live site, by role
IM = {
    'vintage1': '2022/04/20180815140743_00001-2.jpg', 'vintage2': '2022/04/20180815140932_00001-2-1.jpg',
    'drawing': '2022/11/action-roofing-local-georgetown-roofer-1.jpg', 'courthouse': '2024/03/Georgetown-TX-USA.webp',
    'inspect': '2023/08/Roofing-Contractor-Services-1.jpg', 'install': '2023/08/Roof-Installation-Services-1.jpg',
    'storm_house': '2023/03/2023-03-29-storm-restoration-roofing-AR.jpg', 'tree': '2022/06/Storm-Damage.png',
    'aerial': '2022/06/residential-replacement-shingle-2.jpg', 'metal_res': '2022/06/residential-metal-roofing.jpg',
    'metal_home': '2023/03/053c526967aad3c120230316-165-6g3trk.jpg', 'com_metal': '2022/09/commercial-metal-roofing-georgetown-tx.jpg',
    'com_bldg': '2022/03/warszawska-rog-szerokiej-TCkIri6lxEo-unsplash.jpg', 'crew': '2022/04/Untitled-design-8.jpg',
    'hail': '2022/09/2022-9-21-hail-damage-roof-repair-insurance-claim-AR.jpg', 'storm_rest': '2022/10/2022-10-7-storm-restoration-roofing-0-AR.jpg',
    'gutter': '2022/03/1200-gutter-roof-repairman-SBI-300934451.jpg', 'wind': '2022/03/1200-fixing-damaged-roof-shingles-a-section-was-blown-off-after-a-storm-with-high-winds-cau-SBI-301040734-copy.jpg',
    'exterior': '2022/04/d48c1d06a8f0c94e20220406-4326-4sh2uj.jpg', 'metal_crew': '2023/08/Best-Roofing-Company-Near-Me-1.jpg',
    'roofer': '2023/08/Roofing-Companies-Near-Me-1.jpg', 'aerial2': '2023/08/Roofing-Installation-Services-1.jpg',
    'nailing': '2022/07/roofing-contractors-georgetown-tx.jpg', 'cedar': '2022/11/cedar_park_roofing.jpg',
    'roofwork': '2022/06/photo-roof-work-shranked.webp',
}


def ic(name, cls='ic'):
    return f'<svg class="{cls}"><use href="#i-{name}"/></svg>'


# ------------------------------------------------------------------ pages / nav
RES = [('residential-roofing.html', 'Residential Roofing', 'home', 'Repairs & replacements for Central Texas homes'),
       ('roof-replacement.html', 'Roof Replacement', 'layers', 'When it is time for a brand-new roof'),
       ('roof-repair.html', 'Roof Repair', 'tool', 'Leaks, storm damage, flashing & more'),
       ('metal-roofing.html', 'Metal Roofing', 'grid', 'Built to last 50+ years'),
       ('emergency-roofing.html', 'Emergency Roofing', 'bolt', 'Fast response when it cannot wait'),
       ('roof-warranty.html', 'Roof Warranty', 'award', '5-year limited workmanship warranty')]
COM = [('commercial-roofing.html', 'Commercial Roofing', 'building', 'Inspections, repairs, replacements, upkeep'),
       ('commercial-roof-replacement.html', 'Commercial Roof Replacement', 'layers', 'A long-term investment, planned right'),
       ('commercial-roof-repair.html', 'Commercial Roof Repair', 'tool', 'Fix it promptly, minimize disruption'),
       ('commercial-metal-roofing.html', 'Commercial Metal Roofing', 'grid', 'Durable, sustainable, efficient')]
ABOUT = [('about.html', 'About Us', 'users', 'Family-owned since 2005'),
         ('reviews.html', 'Roofing Reviews', 'star', '4.9★ from 321 Google reviews'),
         ('referral-rewards.html', 'Referral Rewards', 'gift', 'Gift cards, TVs & a tropical trip'),
         ('project-gallery.html', 'Project Gallery', 'img', 'See our recent roofs'),
         ('blog.html', 'Roofing Blog', 'book', 'Tips & advice from our team')]
STORM_SIDE = [('storm-damage.html', 'Storm Damage', 'storm', ''), ('emergency-roofing.html', 'Emergency Roofing', 'bolt', ''),
              ('roof-repair.html', 'Roof Repair', 'tool', ''), ('roof-replacement.html', 'Roof Replacement', 'layers', '')]

# [name, slug, lat, lon, county]
CITIES = [('Georgetown', 'georgetown-tx', 30.633, -97.677, 'Williamson'), ('Austin', 'austin-tx', 30.267, -97.743, 'Travis'),
          ('Belton', 'belton-tx', 31.056, -97.464, 'Bell'), ('Cedar Park', 'cedar-park-tx', 30.505, -97.820, 'Williamson'),
          ('Killeen', 'killeen-tx', 31.117, -97.728, 'Bell'), ('Lakeway', 'lakeway-tx', 30.364, -97.980, 'Travis'),
          ('Leander', 'leander-tx', 30.579, -97.853, 'Williamson'), ('Liberty Hill', 'liberty-hill-tx', 30.665, -97.922, 'Williamson'),
          ('Pflugerville', 'pflugerville-tx', 30.439, -97.620, 'Travis'), ('Round Rock', 'round-rock-tx', 30.508, -97.679, 'Williamson'),
          ('Salado', 'salado-tx', 30.947, -97.539, 'Bell'), ('Temple', 'temple-tx', 31.098, -97.343, 'Bell')]
city_file = lambda slug: f'roofing-{slug}.html'


def pl(f, t, i, d, cur):
    return f'<a class="pl{" act" if f == cur else ""}" href="{f}"><span class="pi">{ic(i)}</span><span><b>{t}</b><small>{d}</small></span></a>'


def header(active, cur):
    def dd(key, href, label, panel_cls, inner):
        act = ' act' if active == key else ''
        return (f'<div class="mi dd"><a class="ml{act}" href="{href}">{label}</a>'
                f'<button class="dd-x" type="button" aria-expanded="false" aria-label="{label} menu">{ic("down")}</button>'
                f'<div class="panel {panel_cls}">{inner}</div></div>')
    about = ''.join(pl(*x, cur) for x in ABOUT)
    res = ''.join(pl(*x, cur) for x in RES) + pl('project-gallery.html', 'Project Gallery', 'img', 'Recent roofs across Central Texas', cur) + \
        f'<div class="pfoot"><span>Free inspection · {PHONE}</span><a href="residential-roofing.html">All residential {ic("arrow")}</a></div>'
    com = ''.join(pl(*x, cur) for x in COM) + f'<div class="pfoot"><span>Free commercial roof inspection</span><a href="commercial-roofing.html">Overview {ic("arrow")}</a></div>'
    cit = ''.join(f'<a class="pc{" act" if city_file(s) == cur else ""}" href="{city_file(s)}">{ic("pin")}{n}</a>' for n, s, *_ in CITIES) + \
        f'<div class="pfoot"><span>Williamson County &amp; Central Texas</span><a href="service-areas.html">All service areas {ic("arrow")}</a></div>'
    a = lambda key: ' act' if active == key else ''
    return f'''
<div class="top"><div class="wrap">
  <span>{ic("shield")}Family-owned · Fully insured · Serving All Of Central Texas since 2005</span>
  <span>{ic("pin")}<span class="addr">{ADDR1}, Georgetown, TX &nbsp;·&nbsp;</span> <a href="{TEL}">{PHONE}</a></span>
</div></div>
<header id="hdr"><div class="wrap nav">
  <a class="logo" href="index.html" aria-label="Action Roofing &amp; Construction — home">
    <img src="{LOGO}" alt="Action Roofing and Construction Logo" width="124" height="56" onerror="this.parentNode.classList.add('nologo')">
    <span class="lt"><b>ACTION</b> ROOFING</span>
  </a>
  <nav class="menu" id="menu" aria-label="Main">
    {dd('about', 'about.html', 'About', '', about)}
    {dd('res', 'residential-roofing.html', 'Residential', 'wide', res)}
    {dd('com', 'commercial-roofing.html', 'Commercial', '', com)}
    <div class="mi"><a class="ml{a('storm')}" href="storm-damage.html">Storm Damage</a></div>
    {dd('areas', 'service-areas.html', 'Service Area', 'cities', cit)}
    <div class="mi"><a class="ml{a('contact')}" href="contact.html">Contact</a></div>
    <a class="tel" href="{TEL}">{ic("phone")}{PHONE}</a>
    <a class="btn btn-red mag" href="#estimate">Free Estimate</a>
  </nav>
  <button class="burger" id="burger" aria-label="Open menu" aria-expanded="false" aria-controls="menu"><span></span><span></span><span></span></button>
</div></header>'''


def social(cls=''):
    return f'<div class="social {cls}">' + ''.join(f'<a href="{u}" aria-label="{n}" rel="noopener" target="_blank"><svg><use href="#i-{k}"/></svg></a>' for n, u, k in SOCIAL) + '</div>'


def footer():
    lis = lambda items: ''.join(f'<li><a href="{f}">{t}</a></li>' for f, t, *_ in items)
    return f'''
<footer><div class="wrap">
  <div class="fg">
    <div><div class="flogo"><img src="{LOGO}" alt="Action Roofing and Construction" loading="lazy"></div>
      <p>Family-owned roofing contractor serving Williamson County and all of Central Texas since 2005. Performance. Precision. Pride.</p>
      {social()}
      <a class="btn btn-red btn-sm" href="#estimate" style="margin-top:20px">Get a Free Estimate</a></div>
    <div><h4>Services</h4><ul>{lis(RES[:5])}{lis(COM[:1])}<li><a href="storm-damage.html">Storm Damage</a></li></ul></div>
    <div><h4>Company</h4><ul>{lis(ABOUT)}<li><a href="roof-warranty.html">Roof Warranty</a></li><li><a href="service-areas.html">Service Areas</a></li></ul></div>
    <div><h4>Contact</h4><ul>
      <li class="fci">{ic("pin")}<span>{ADDR1}<br>{ADDR2}</span></li>
      <li class="fci">{ic("phone")}<a href="{TEL}">{PHONE}</a></li>
      <li class="fci">{ic("mail")}<a href="contact.html">Send us a message</a></li>
      <li class="fci">{ic("chat")}<a href="#" data-chat="">Chat with our assistant</a></li></ul></div>
  </div>
  <div class="fb"><span>© <span class="yr">2026</span> Action Roofing &amp; Construction Inc. All rights reserved.</span><span>{" · ".join(f'<a href="{city_file(s)}">{n}</a>' for n, s, *_ in CITIES[:6])}</span></div>
</div></footer>'''


EXTRA_ICONS = '''
  <symbol id="i-layers" viewBox="0 0 24 24"><path d="m12 2 10 5-10 5L2 7Z"/><path d="m2 12 10 5 10-5M2 17l10 5 10-5"/></symbol>
  <symbol id="i-grid" viewBox="0 0 24 24"><path d="M3 9h18M3 15h18M9 3v18M15 3v18"/><rect x="3" y="3" width="18" height="18" rx="2"/></symbol>
  <symbol id="i-award" viewBox="0 0 24 24"><circle cx="12" cy="9" r="6"/><path d="m8.2 13.8-1.7 8.2L12 19l5.5 3-1.7-8.2"/></symbol>
  <symbol id="i-users" viewBox="0 0 24 24"><circle cx="9" cy="8" r="4"/><path d="M2 21v-1a7 7 0 0 1 14 0v1M16 3.1a4 4 0 0 1 0 7.8M22 21v-1a7 7 0 0 0-4-6.3"/></symbol>
  <symbol id="i-star" viewBox="0 0 24 24"><path d="m12 2 3.1 6.3 6.9 1-5 4.9 1.2 6.8L12 17.8 5.8 21l1.2-6.8-5-4.9 6.9-1Z"/></symbol>
  <symbol id="i-gift" viewBox="0 0 24 24"><rect x="3" y="8" width="18" height="4" rx="1"/><path d="M12 8v13M19 12v9H5v-9M7.5 8a2.5 2.5 0 0 1 0-5C11 3 12 8 12 8s1-5 4.5-5a2.5 2.5 0 0 1 0 5"/></symbol>
  <symbol id="i-book" viewBox="0 0 24 24"><path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20V2H6.5A2.5 2.5 0 0 0 4 4.5Z"/><path d="M4 19.5A2.5 2.5 0 0 0 6.5 22H20v-5"/></symbol>
  <symbol id="i-mail" viewBox="0 0 24 24"><rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 6-10 7L2 6"/></symbol>
  <symbol id="i-drop" viewBox="0 0 24 24"><path d="M12 2.7s7 7.3 7 12.3a7 7 0 0 1-14 0c0-5 7-12.3 7-12.3Z"/></symbol>
  <symbol id="i-sun" viewBox="0 0 24 24"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></symbol>
  <symbol id="i-leaf" viewBox="0 0 24 24"><path d="M11 20A7 7 0 0 1 9.8 6.1C15.5 5 17 4.5 19 2c1 2 2 4.2 2 8 0 5.5-4.8 10-10 10Z"/><path d="M2 21c0-3 1.9-5.4 5.1-6"/></symbol>
  <symbol id="i-ext" viewBox="0 0 24 24"><path d="M15 3h6v6M10 14 21 3M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/></symbol>
  <symbol id="i-fb" viewBox="0 0 24 24"><path d="M14 8h3V4h-3a4 4 0 0 0-4 4v2H8v4h2v8h4v-8h3l1-4h-4V8a0 0 0 0 1 0 0Z"/></symbol>
  <symbol id="i-ig" viewBox="0 0 24 24"><path d="M7 2h10a5 5 0 0 1 5 5v10a5 5 0 0 1-5 5H7a5 5 0 0 1-5-5V7a5 5 0 0 1 5-5Zm0 2a3 3 0 0 0-3 3v10a3 3 0 0 0 3 3h10a3 3 0 0 0 3-3V7a3 3 0 0 0-3-3Zm5 3.5a4.5 4.5 0 1 1 0 9 4.5 4.5 0 0 1 0-9Zm0 2a2.5 2.5 0 1 0 0 5 2.5 2.5 0 0 0 0-5ZM17.5 5.5a1 1 0 1 1 0 2 1 1 0 0 1 0-2Z"/></symbol>
  <symbol id="i-yt" viewBox="0 0 24 24"><path d="M22.5 7.2a3 3 0 0 0-2.1-2.1C18.5 4.6 12 4.6 12 4.6s-6.5 0-8.4.5A3 3 0 0 0 1.5 7.2 31 31 0 0 0 1 12a31 31 0 0 0 .5 4.8 3 3 0 0 0 2.1 2.1c1.9.5 8.4.5 8.4.5s6.5 0 8.4-.5a3 3 0 0 0 2.1-2.1A31 31 0 0 0 23 12a31 31 0 0 0-.5-4.8ZM9.8 15V9l5.4 3Z"/></symbol>
  <symbol id="i-in" viewBox="0 0 24 24"><path d="M4.5 3a2 2 0 1 1 0 4 2 2 0 0 1 0-4ZM3 9h3v12H3Zm6 0h3v1.7c.6-1 1.9-2 3.9-2C19 8.7 21 10.4 21 14v7h-3v-6.3c0-1.8-.6-3-2.3-3-1.6 0-2.7 1.1-2.7 3V21H9Z"/></symbol>
</svg>'''


def sprite():
    s = (BUILD / 'partials' / 'sprite.html').read_text()
    return s.replace('</svg>', EXTRA_ICONS, 1) if 'i-layers' not in s else s


def head(title, desc, extra=''):
    full = f'{title} | Action Roofing & Construction' if title else 'Action Roofing & Construction'
    return f'''<!DOCTYPE html>
<html lang="en" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{H.escape(full)}</title>
<meta name="description" content="{H.escape(desc)}">
<meta name="theme-color" content="#121922">
<meta property="og:title" content="{H.escape(full)}">
<meta property="og:description" content="{H.escape(desc)}">
<meta property="og:image" content="https://actionroofingaustin.com/wp-content/uploads/2022/03/action-roofing-logo.png">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Cpath d='M6 44 32 14l26 30' fill='none' stroke='%23c8202b' stroke-width='9' stroke-linejoin='round'/%3E%3Crect x='26' y='34' width='12' height='12' fill='%23121922'/%3E%3C/svg%3E">
<script>document.documentElement.classList.replace('no-js','js')</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="preconnect" href="https://sp-ao.shortpixel.ai" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;700;800&family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/site.css">
<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"RoofingContractor","name":"Action Roofing & Construction Inc.","url":"https://actionroofingaustin.com/","logo":"https://actionroofingaustin.com/wp-content/uploads/2022/03/action-roofing-logo.png","telephone":"+1-512-844-1802","foundingDate":"2005","slogan":"Performance. Precision. Pride.","address":{{"@type":"PostalAddress","streetAddress":"7200 Ranch Road 2243","addressLocality":"Georgetown","addressRegion":"TX","postalCode":"78628","addressCountry":"US"}},"areaServed":{json.dumps([c[0] for c in CITIES])},"aggregateRating":{{"@type":"AggregateRating","ratingValue":"4.9","reviewCount":"321"}},"sameAs":{json.dumps([u for _, u, _ in SOCIAL])}}}
</script>{extra}
</head>'''


def floating():
    return f'''
<button class="totop" id="totop" aria-label="Back to top"><svg class="rg" viewBox="0 0 54 54"><circle cx="27" cy="27" r="25"/></svg>{ic("up")}</button>
<div class="mbar" id="mbar"><a class="btn btn-dark" href="{TEL}">{ic("phone")}Call now</a><a class="btn btn-red" href="#estimate">Free Estimate</a></div>
{(BUILD / 'partials' / 'chat.html').read_text()}'''


def estimate():
    return f'''
<section class="est" id="estimate"><div class="wrap">
  <div class="rv rv-l">
    <h2>Ready to get started?</h2>
    <p style="font-size:19px;color:#ffe3e5">Get your free all-home inspection and see how your exterior is holding up. Quality work from a roofing contractor you can trust.</p>
    <ul class="chk">
      <li>{ic("check")}Free estimates</li><li>{ic("check")}Emergency service &amp; quick response</li>
      <li>{ic("check")}Fully insured for your protection</li><li>{ic("check")}Help with insurance claims</li>
    </ul>
    <a class="bigtel" href="{TEL}">{ic("phone")}{PHONE}</a>
  </div>
  <form class="eform rv rv-r" id="form" data-form="estimate" novalidate>
    <h3>Start here for a Free Estimate</h3>
    <p class="sub">We'll reach out to schedule your inspection.</p>
    <div class="fl"><input id="fName" name="name" placeholder=" " required autocomplete="name"><label for="fName">Full name *</label></div>
    <div class="fl"><input id="fPhone" name="phone" type="tel" placeholder=" " required autocomplete="tel" inputmode="tel"><label for="fPhone">Phone *</label></div>
    <div class="fl f"><input id="fEmail" name="email" type="email" placeholder=" " autocomplete="email"><label for="fEmail">Email</label></div>
    <div class="fl"><select id="fSvc" name="service"><option>Residential roofing</option><option>Commercial roofing</option><option>Storm / hail damage</option><option>Metal roofing</option><option>Roof repair</option><option>Emergency repair</option><option>Gutters / paint</option></select><label for="fSvc">Service</label></div>
    <div class="fl"><input id="fCity" name="city" placeholder=" " autocomplete="address-level2"><label for="fCity">City</label></div>
    <div class="fl f"><textarea id="fMsg" name="msg" rows="3" placeholder=" "></textarea><label for="fMsg">Tell us about your roof</label></div>
    <button class="btn btn-red" type="submit">Request Free Estimate {ic("arrow", "ic go")}</button>
    {ok_box()}
    <p class="priv">We never share your information.</p>
  </form>
</div></section>'''


def ok_box():
    return '<div class="ok" role="status"><svg viewBox="0 0 34 34" fill="none" stroke="#17663b" stroke-width="2.5" stroke-linecap="round"><circle cx="17" cy="17" r="11"/><path d="m12 17 4 4 7-8"/></svg><span class="okT"></span></div>'


def fl(name, label, typ='text', req=False, full=False, ac='', extra=''):
    i = f'f_{name}'
    return (f'<div class="fl{" f" if full else ""}"><input id="{i}" name="{name}" type="{typ}" placeholder=" "{" required" if req else ""}'
            f'{f" autocomplete={chr(34)}{ac}{chr(34)}" if ac else ""}{extra}><label for="{i}">{label}{" *" if req else ""}</label></div>')


def page(fname, title, desc, active, body, home=False):
    out = head(title, desc) + f'\n<body class="{"home" if home else "sub"}">\n' + sprite()
    if home:
        out += f'\n<div class="pre" id="pre" aria-hidden="true"><div class="pre-in"><img src="{LOGO}" alt=""><div class="bar"><i></i></div></div></div>'
    out += '\n<div class="progress" id="progress"></div>' + header(active, fname) + '\n<main>\n' + body + estimate() + '\n</main>' + footer() + floating()
    out += '\n<script src="assets/js/site.js" defer></script>\n</body>\n</html>\n'
    (ROOT / fname).write_text(out)
    return fname


# ------------------------------------------------------------------ building blocks
def phero(crumbs, h1, lead, image, pill='Serving All Of Central Texas', ctas=None, pos='center'):
    cr = '<a href="index.html">Home</a>' + ''.join(
        f'<span class="sep">/</span>' + (f'<a href="{h}">{t}</a>' if h else f'<b>{t}</b>') for t, h in crumbs)
    ctas = ctas if ctas is not None else f'<a class="btn btn-red mag" href="#estimate">Get a Free Estimate {ic("arrow", "ic go")}</a><a class="btn btn-ghost mag" href="{TEL}">{ic("phone")}{PHONE}</a>'
    return f'''
<section class="phero">
  <div class="phero-bg" style="background-image:url('{img(image, 1600)}');background-position:{pos}"></div>
  <div class="wrap">
    <nav class="crumbs rv" aria-label="Breadcrumb">{cr}</nav>
    <div class="pill rv"><span class="dot"></span>{pill}</div>
    <h1 class="split">{h1}</h1>
    <p class="lead rv">{lead}</p>
    <div class="cta rv">{ctas}</div>
  </div>
</section>
<section class="qbar" aria-label="Why Action Roofing"><div class="wrap"><div class="qin rv">
  <div class="qi"><span class="ib">{ic("tag")}</span><div><b>Free estimates</b><small>All-home inspection</small></div></div>
  <div class="qi"><span class="ib">{ic("shield")}</span><div><b>Fully insured</b><small>For your protection</small></div></div>
  <div class="qi"><span class="ib">{ic("star")}</span><div><b>4.9 ★ on Google</b><small>321 reviews</small></div></div>
  <div class="qi"><span class="ib">{ic("clock")}</span><div><b>Quick response</b><small>Emergency service</small></div></div>
</div></div></section>'''


def side(items, cur, title='Our services'):
    nav = ''.join(f'<a class="{"act" if f == cur else ""}" href="{f}">{t}{ic("arrow")}</a>' for f, t, *_ in items)
    return f'''<aside class="aside">
  <div class="scard rv"><h3>Free estimate</h3><p>Free, no-obligation inspection from a local, family-owned roofer.</p>
    <a class="ph-big" href="{TEL}">{ic("phone")}{PHONE}</a>
    <a class="btn btn-red" href="#estimate">Request a Free Estimate</a>
    <a class="btn btn-ghost" href="#" data-chat="" style="margin-top:10px">{ic("chat")}Ask our assistant</a></div>
  <nav class="snav rv" aria-label="{title}"><h4>{title}</h4>{nav}</nav>
  <div class="srate rv"><b>4.9</b><div><div class="stars">★★★★★</div><small class="mut">321 Google reviews</small><br><a href="reviews.html" class="hl" style="font-weight:700;font-size:14px">Read reviews →</a></div></div>
</aside>'''


def ticks(items, two=False, cls=''):
    return f'<ul class="ticks{" two" if two else ""} {cls}">' + ''.join(f'<li><span>{x}</span></li>' for x in items) + '</ul>'


def fcards(items, cols='g3'):
    """items: (icon, title, text[, link])"""
    out = ''
    for n, it in enumerate(items, 1):
        i, t, p, *l = it
        link = f'<a class="lnk" href="{l[0]}">Learn more {ic("arrow")}</a>' if l else ''
        out += f'<div class="fc rv"><span class="bignum">{n:02d}</span><span class="ib">{ic(i)}</span><h3>{t}</h3><p>{p}</p>{link}</div>'
    return f'<div class="fgrid {cols}">{out}</div>'


def process(items):
    return '<div class="proc">' + ''.join(f'<div class="pcard rv"><h3>{t}</h3><p>{p}</p></div>' for t, p in items) + '</div>'


def figure(image, alt, cap='', w=1400):
    c = f'<figcaption>{cap}</figcaption>' if cap else ''
    return f'<figure class="figure rv"><img src="{img(image, w)}" alt="{alt}" loading="lazy">{c}</figure>'


def split(text_html, image, alt, tag='', rev=False, dark=False):
    t = f'<div class="tagb">{tag}</div>' if tag else ''
    return f'''<div class="split2{" rev" if rev else ""}">
  <div class="rv rv-l">{text_html}</div>
  <div class="imgf rv rv-r"><div class="ph clip"><img src="{img(image, 1200)}" alt="{alt}" loading="lazy"></div>{t}</div>
</div>'''


def scards(items):
    return '<div class="scards">' + ''.join(
        f'<a class="sc rv" href="{f}"><img src="{img(im, 800)}" alt="" loading="lazy"><h3>{t}</h3><p>{d}</p><span class="lnk">Learn more {ic("arrow")}</span></a>'
        for f, t, d, im in items) + '</div>'


def faq(items, title='Frequently asked questions', kick='FAQs'):
    qa = ''.join(f'<div class="qa"><button type="button" aria-expanded="false">{q}<span class="pm" aria-hidden="true"></span></button><div class="ans"><div><p>{a}</p></div></div></div>' for q, a in items)
    return f'''<section class="sec soft"><div class="wrap" style="max-width:900px">
  <div class="shd c rv"><div class="kick">{kick}</div><h2>{title}</h2><p>Still have a question? <a href="#" data-chat="" class="hl" style="font-weight:700">Ask our assistant</a> or call {PHONE}.</p></div>
  <div class="faq-l rv">{qa}</div>
</div></section>'''


def ctaband(title, text, btn='Get a Free Estimate'):
    return f'''<section class="sec tight"><div class="wrap"><div class="ctab rv">
  <div><h2>{title}</h2><p>{text}</p></div>
  <div class="acts"><a class="btn btn-white mag" href="#estimate">{btn} {ic("arrow", "ic go")}</a><a class="btn btn-ghost mag" href="{TEL}">{ic("phone")}{PHONE}</a></div>
</div></div></section>'''


def head_sh(kick, h2, p='', center=False):
    return f'<div class="shd{" c" if center else ""} rv"><div class="kick">{kick}</div><h2>{h2}</h2>{f"<p>{p}</p>" if p else ""}</div>'


FAQS = {
    'local': ('Why hire a local roofing company over a national one?', 'Local roofers know Central Texas weather and building codes, and they usually respond faster. We\'ve been based in Georgetown since 2005.'),
    'metal_adv': ('What are the advantages of metal roofing?', 'Metal roofs can last 50+ years, resist wind and fire, and need little maintenance.'),
    'inspect': ('When should I get a roof inspection?', 'About every three years, after major storms, and before buying or selling a home.'),
    'signs': ('What are the signs I need roof repair?', 'Water stains, shingle granules in your gutters, hail or ice damage, and pest nests near flashing.'),
    'diy': ('Do I need a professional to fix a roof leak?', 'Usually yes — DIY roof repairs can be unsafe and often don\'t last.'),
    'hail_cost': ('How much does hail storm roof repair cost?', 'Minor fixes can run a few hundred dollars, while extensive work can reach $10,000 or more. Homeowner\'s insurance may cover part of it.'),
    'claim_time': ('How long do I have to file an insurance claim?', 'Typically one to three years depending on the state, but many policies require prompt reporting — so call soon after a storm.'),
    'hail_signs': ('How can I tell if my roof has hail damage?', 'Look for dents, dings, splatter marks, cracked or missing shingle pieces, and exposed substrate.'),
    'metal_cost': ('What is the average cost of a metal roof in Austin?', 'Roughly $6,200 to $34,000 total, or about $6 to $12 per square foot, depending on size and material.'),
    'prevent': ('How can I prevent storm damage?', 'Inspect regularly, trim nearby trees, clean gutters, and consider added storm protection.'),
    'hire': ('What should I look for when hiring a roofer?', 'A valid license, liability insurance, knowledge of local codes, good reviews, warranties, and clear communication. Compare several quotes.'),
    'emergency': ('Who should I call for emergency roof repair?', f'A licensed, experienced, insured contractor with a good reputation — call us at {PHONE}.'),
    'warranty': ('Do you offer a warranty?', 'Yes. New roof projects we complete in Central Texas include a 5-year limited workmanship warranty, and we help you work with the manufacturer on product warranties.'),
}
F = lambda *keys: [FAQS[k] for k in keys]
pages = []

# ================================================================== HOME
home = (BUILD / 'home.html').read_text()
pages.append(page('index.html', '', 'Action Roofing & Construction Inc. — family-owned roofing contractor in Georgetown, TX serving Austin and all of Central Texas since 2005. Residential, commercial and storm damage roofing. Free estimates.', 'home', home, home=True))

# ================================================================== ABOUT
body = phero([('About', None)], 'About Action Roofing <em>&amp; Construction</em>',
             'A local, family-owned roofing company with a long history in Texas — proudly serving Central Texas since 2005.', IM['vintage1'], pill='Family owned since 2005', pos='center 35%')
body += f'''<section class="sec"><div class="wrap">{split(
    f"""<div class="kick">Why Action Roofing?</div><h2>Roofing has always been part of our <span class="hl">family</span></h2>
    <p class="mut" style="font-size:17px">Hiring a roofing contractor may seem like a daunting task — but not with our team. Action Roofing &amp; Construction is a local, family-owned roofing company with a long history in Texas.</p>
    <p class="mut">Owner <strong style="color:var(--ink)">Mike Smola</strong> has been building homes since 1975. His father Don, a carpenter, founded his own roofing company in 1960. Mike opened Smola Enterprises in 1983 and moved into Action Roofing in 2005.</p>
    <div class="callout"><span class="ib">{ic('target')}</span><div><h3>Our mission</h3><p>To complete every project with Performance, Precision and Pride.</p></div></div>""",
    IM['vintage2'], 'Vintage photo of two roofers installing shingles', tag='<b>1960</b><span>Three generations<br>of building Texas</span>')}</div></section>
<section class="sec dark"><div class="wrap split2">
  <div class="rv rv-l"><div class="kick">Our story</div><h2>Three generations of Texas craftsmanship</h2>
    <p>From a carpenter's roofing company in 1960 to one of Central Texas' most trusted family roofers today.</p>
    <img src="{img(IM['drawing'], 700)}" alt="Child's drawing of roofing with Dad, from the Action Roofing family" loading="lazy" style="border-radius:20px;margin-top:26px;max-height:420px;width:auto;box-shadow:0 30px 60px -30px #000;transform:rotate(-2deg)"></div>
  <div class="tline">
    <div class="tl-i rv"><b>1960</b><h3>The family business begins</h3><p>Mike's father Don, a carpenter, founds his own roofing company.</p></div>
    <div class="tl-i rv"><b>1975</b><h3>Mike starts building homes</h3><p>Mike Smola begins a lifetime in Texas construction.</p></div>
    <div class="tl-i rv"><b>1983</b><h3>Smola Enterprises</h3><p>Mike opens his own construction company.</p></div>
    <div class="tl-i rv"><b>2005</b><h3>Action Roofing &amp; Construction</h3><p>Mike moves into Action Roofing, serving Georgetown, Austin and all of Central Texas.</p></div>
    <div class="tl-i rv"><b>Today</b><h3>4.9★ from 321 Google reviews</h3><p>Thousands of residential and commercial roofs installed and repaired.</p></div>
  </div>
</div></section>
<section class="sec"><div class="wrap">{head_sh('Our core values', 'Performance. Precision. <span class="hl">Pride.</span>', 'The three values behind every roof we build.', True)}
{fcards([('bolt', 'Performance', 'We bring peak performance to every roofing project — roofs built to stand up to severe Texas weather.'),
         ('target', 'Precision', 'A highly trained crew delivering exceptional service and craftsmanship across Central Texas.'),
         ('heart', 'Pride', 'A personal touch on every job. When you partner with us, you\'re family.')])}</div></section>
<section class="sec soft"><div class="wrap split2">
  <div class="rv rv-l"><div class="kick">Our services</div><h2>Residential &amp; commercial roofing — and more</h2><p class="mut">One local team for your roof and the rest of your exterior.</p>
  {ticks(['Residential roof repairs', 'Residential roof replacement &amp; installation', 'Commercial roof repairs', 'Commercial roof replacement &amp; installation', 'Storm damage repairs', 'Shingles &amp; metal roofing', 'Siding &amp; windows', 'Painting services'], two=True)}
  <a class="btn btn-dark mag" href="residential-roofing.html">Explore services {ic('arrow', 'ic go')}</a></div>
  <div class="rv rv-r">{scards([('residential-roofing.html', 'Residential', 'Repairs &amp; full replacements', IM['aerial']), ('commercial-roofing.html', 'Commercial', 'Plans built around your business', IM['com_bldg'])])}</div>
</div></section>
<section class="sec"><div class="wrap" style="display:flex;gap:30px;align-items:center;justify-content:space-between;flex-wrap:wrap">
  <div class="rv"><div class="kick">Proud members of</div><h2 style="margin:0">Rooted in our community</h2></div>
  <div class="rv" style="display:flex;gap:40px;align-items:center;flex-wrap:wrap">
    <img src="{img('2022/03/georgetown-tx-chamberv2-removebg-preview-1.png', 400)}" alt="Georgetown TX Chamber of Commerce" style="height:64px;width:auto" loading="lazy">
    <img src="{img('2022/03/ARLogo.png', 300)}" alt="Action Roofing Georgetown Texas logo" style="height:80px;width:auto" loading="lazy"></div>
</div></section>''' + ctaband('Treated like family', 'Whether you need a minor repair or a full replacement, expect personal service from a local team.')
pages.append(page('about.html', 'About Us', 'Family-owned roofing company in Georgetown, TX. Owner Mike Smola has been building homes since 1975; Action Roofing has served Central Texas since 2005.', 'about', body))

# ================================================================== RESIDENTIAL
def service_page(fname, title, desc, crumbs, h1, lead, hero, group, prose, extra, faqs, related, cta, active, pos='center'):
    body = phero(crumbs, h1, lead, hero, pos=pos)
    body += f'<section class="sec"><div class="wrap lay"><article class="prose">{prose}</article>{side(group, fname, "Residential roofing" if group is RES else "Commercial roofing" if group is COM else "Storm services")}</div></section>'
    body += extra
    if related:
        body += f'<section class="sec"><div class="wrap">{head_sh("Related services", "More ways we can help")}{scards(related)}</div></section>'
    if faqs:
        body += faq(faqs)
    body += ctaband(*cta)
    return page(fname, title, desc, active, body)


R = lambda f, t, d, im: (f, t, d, IM[im])
pages.append(service_page('residential-roofing.html', 'Residential Roofing', 'Residential roofing company in Georgetown & Central Texas — roof repair, replacement, metal and emergency roofing from a family-owned team.',
    [('Residential Roofing', None)], 'Residential <em>Roofing</em>', 'Looking for roofing companies in Central Texas? Expect a personal touch — and to be treated like family.', IM['aerial'], RES,
    f'''<p class="lede">Action Roofing is a local, family-owned roofing company with a personal touch and decades of Central Texas experience. We've been building Central Texas for three generations and have installed and repaired thousands of residential and commercial roofing systems.</p>
    <p>Whether you need a minor repair or a full roof replacement, you can expect to be treated like family.</p>
    {figure(IM['aerial'], 'Aerial view of a residential shingle roof replacement by Action Roofing', 'Residential roof replacement · Central Texas')}
    <h2>Roof repair</h2>
    <p>Roof problems that go unaddressed quickly become major issues. These are the most common kinds of damage we see across Central Texas:</p>
    {ticks(['<strong>Leaks</strong> — water can build up unseen; watch for discolored or damp spots on walls and ceilings', '<strong>Severe heat</strong> — Texas summers can crack, discolor or blister shingles', '<strong>Severe weather</strong> — thunderstorms, wind, hail, ice and snow', '<strong>Poor installation</strong> — can significantly shorten a roof\'s lifespan'])}
    <h2>Roof installation</h2>
    <p>With over <strong>100 years of combined experience</strong>, our team helps you select the best products, sets honest timelines, and talks with your insurance company and adjuster — for a truly hassle-free experience.</p>
    <div class="callout"><span class="ib">{ic('home')}</span><div><h3>Repair or replace?</h3><p>Not sure whether it's time for a repair or a complete replacement? We'll help you decide with a complimentary, no-obligation inspection.</p></div></div>''',
    f'<section class="sec soft"><div class="wrap">{head_sh("Residential services", "Everything your home\'s roof needs", "", True)}{fcards([(i, t, d, f) for f, t, i, d in RES[1:]] + [("img", "Project Gallery", "See recent roof replacements across Central Texas.", "project-gallery.html")])}</div></section>',
    F('signs', 'inspect', 'hire', 'local'), None, ('Let\'s look at your roof — free', 'Book a complimentary, no-obligation inspection with our family-owned team.'), 'res'))

pages.append(service_page('roof-replacement.html', 'Residential Roof Replacement', 'Residential roof replacement in Georgetown, Austin & Central Texas. Honest recommendations, clear timelines and a clean job site.',
    [('Residential', 'residential-roofing.html'), ('Roof Replacement', None)], 'Residential Roof <em>Replacement</em>', 'A successful roof replacement starts with the right company — a family-owned team that is with you every step of the way.', IM['aerial2'], RES,
    f'''<p class="lede">The right roofer can decide whether your new roof lasts for years — or needs replacing well before it should. As a family-owned roofing company, we take that responsibility personally.</p>
    <h2>Your partner every step of the way</h2>
    <p>Too many roofing companies are uncommunicative, slow, or leave a mess behind. Here's what we promise instead:</p>
    {ticks(['Close contact from your very first call', 'A timeline we will stick to', 'Help choosing the roofing material and design for your home and budget', 'Prompt disclosure of any problems or unexpected issues', 'A full cleanup — and a check that you\'re completely satisfied'])}
    {figure(IM['install'], 'Roofer installing new shingles with a nail gun', 'New shingle installation')}
    <h2>When should I replace my roof?</h2>
    <p>A roof replacement is a major investment, so our team helps you decide between repair and replacement. Replacement is usually the right call when:</p>''',
    f'''<section class="sec soft"><div class="wrap">{head_sh("Signs it's time", "When a replacement makes sense", "", True)}
    {fcards([('clock', 'Aging roof or expiring warranty', 'Older roofs are harder to repair because damage becomes structural. Tell us when your roof was last replaced.'),
             ('drop', 'Widespread leaks or severe damage', 'Repairs suit minor issues; major leaks, drafts or severe storm damage often call for replacement.'),
             ('home', 'A new look for your home', 'Boost curb appeal before selling — or switch materials, like metal, for better performance and energy savings.'),
             ('award', 'Austin\'s go-to replacement company', 'Three generations of roofing in Austin and Central Texas, built on performance, precision and pride.')], 'g4')}</div></section>''',
    F('inspect', 'hire', 'local'), [R('metal-roofing.html', 'Metal Roofing', 'Built to last 50+ years', 'metal_home'), R('roof-repair.html', 'Roof Repair', 'Fix it before it spreads', 'wind'), R('roof-warranty.html', 'Roof Warranty', '5-year workmanship warranty', 'install')],
    ('Start with a free inspection', 'We\'ll give you an honest recommendation — repair or replace — and a timeline we stick to.'), 'res'))

pages.append(service_page('roof-repair.html', 'Roof Repair', 'Roof repair in Georgetown, Austin & Central Texas — leaks, hail and wind damage, flashing, gutters. Free inspections from expert service technicians.',
    [('Residential', 'residential-roofing.html'), ('Roof Repair', None)], 'Residential Roof <em>Repair</em>', 'Roof repair solutions from expert service technicians — extend your roof\'s life and avoid a costlier replacement.', IM['wind'], RES,
    f'''<p class="lede">Our expert service technicians handle everything from small patch jobs to major repairs — always aiming for 100% customer satisfaction. A timely repair can extend the life of your roof and save you from a costlier replacement.</p>
    <h2>Repairs for many common issues</h2>
    {ticks(['Leaks', 'Wind damage, hail damage and other storm damage', 'Deteriorating flashing and decking', 'Damaged gutters or a clogged drainage system', 'Poor maintenance and neglect'], two=True)}
    {figure(IM['inspect'], 'Ladder against a shingle roof during a repair inspection', 'Roof inspection')}
    <h2>Signs you need a roof repair</h2>
    <p>Contact us if you notice any of these:</p>
    {ticks(['Leaks or water stains on the ceiling', 'Cracked or missing shingles', 'Dings or dents after a hail storm', 'Damaged or rusted flashing', 'Excessive asphalt granules in gutters', 'Damage to other exterior parts, like siding', 'A sagging roof line'], two=True, cls='warn')}
    <div class="callout"><span class="ib">{ic('clock')}</span><div><h3>Don't delay — schedule an inspection</h3><p>Damage gets worse over time and leaves your roof exposed to the next storm. Inspections are often free, especially after hail or high winds.</p></div></div>
    <h2>Performance, precision and pride — on every project</h2>
    <p>We don't do cut-rate work. We give your roof a full top-to-bottom inspection, diagnose and document every issue, recommend the right repairs — and stand behind our work after it's done.</p>''',
    '', F('signs', 'diy', 'hail_signs', 'hail_cost'), [R('emergency-roofing.html', 'Emergency Roofing', 'When it can\'t wait', 'storm_rest'), R('roof-replacement.html', 'Roof Replacement', 'When repair isn\'t enough', 'aerial2'), R('storm-damage.html', 'Storm Damage', 'Hail, wind & insurance help', 'hail')],
    ('Schedule your inspection today', 'We\'ll diagnose and document every issue, then recommend the right repair.'), 'res'))

pages.append(service_page('metal-roofing.html', 'Metal Roofing', 'Metal roofing contractors in Georgetown, TX. Residential metal roof installation, replacement, repair and maintenance built to last 50+ years.',
    [('Residential', 'residential-roofing.html'), ('Metal Roofing', None)], 'Residential Metal <em>Roofing</em>', 'Long-lasting, durable, sustainable and stylish — installed by Central Texas metal roofing specialists.', IM['metal_res'], RES,
    f'''<p class="lede">More homeowners are switching from asphalt shingles to metal — it's long-lasting, durable, sustainable and stylish. But metal takes more skill and precision to install than other materials, so it should always be installed by an experienced contractor.</p>
    {figure(IM['metal_home'], 'Completed home with a new metal roof in Central Texas', 'Residential metal roof · Central Texas')}
    <h2>Residential metal roofing services</h2>
    <p>We specialize in carefully planned and executed metal roof installations.</p>
    {ticks(['<strong>Installation &amp; replacement</strong> — we plan every detail, including fasteners and drainage, before a single panel goes on, and help you choose the type and style of metal', '<strong>Repairs</strong> — a thorough inspection diagnoses all damage, deterioration and problem areas before a complete repair', '<strong>Maintenance</strong> — ongoing service to keep your roof in peak condition'])}
    <h2>Why choose metal for your home?</h2>
    <p>Metal costs more up front than asphalt — but here's what you get for it:</p>''',
    f'''<section class="sec dark"><div class="wrap">
      <div class="sband rv" style="margin-bottom:60px"><div class="st"><b data-n="50" data-suf="+">50+</b><span>Years expected lifespan</span></div><div class="st"><b data-n="70" data-suf="+">70+</b><span>Years with maintenance</span></div><div class="st"><b data-pre="$" data-n="6">$6</b><span>to $12 per sq ft in Austin</span></div><div class="st"><b>100%</b><span>Recyclable at end of life</span></div></div>
      {fcards([('shield', 'Durable &amp; long-lasting', 'Resists high winds, hail and extreme heat. Aluminum and steel roofs are expected to last at least 50 years — often 70+.'),
               ('leaf', 'Sustainable &amp; efficient', 'Made largely from recycled material and recyclable at end of life. Light colors reflect summer heat to cut cooling costs.'),
               ('spark', 'Versatile &amp; stylish', 'Available in a wide range of colors, shapes and styles to suit any home.')])}</div></section>''',
    F('metal_adv', 'metal_cost'), [R('commercial-metal-roofing.html', 'Commercial Metal', 'Metal for your business', 'metal_crew'), R('roof-replacement.html', 'Roof Replacement', 'Switching from shingles?', 'aerial'), R('project-gallery.html', 'Project Gallery', 'See finished roofs', 'metal_home')],
    ('The leading metal roofing contractor in Central TX', 'Get a free estimate for your new metal roof.'), 'res'))

pages.append(service_page('emergency-roofing.html', 'Emergency Roof Repair', 'Emergency roof repair and replacement in Austin & Central Texas. Highly responsive, insurance help, family-owned. Call (512) 844.1802.',
    [('Residential', 'residential-roofing.html'), ('Emergency Roofing', None)], 'Emergency <em>Roofing</em>', 'Your go-to roofer for emergency roof repair and replacement in Austin and surrounding areas — standing by when it can\'t wait.', IM['storm_rest'], RES,
    f'''<div class="callout"><span class="ib">{ic('phone')}</span><div><h3>Roof emergency? Call now</h3><p>Reach our team at <a href="{TEL}">{PHONE}</a>. Delay leaves your home exposed.</p></div></div>
    <h2>Standing by to restore your roof</h2>
    <p class="lede">We're highly responsive and available at a moment's notice. Our first step is always to <strong>cover the damage and protect your home</strong> — then we complete the full repair or replacement as quickly as possible.</p>
    {figure(IM['tree'], 'Tree fallen on a house roof after a storm', 'Storm &amp; fallen-tree damage', 900)}
    <h2>Restoring more than just your roof</h2>
    <p>Storms, fallen trees and fires often damage siding, gutters and other parts of your exterior too. We've been roofing since 2005, and our team's construction and home-repair experience dates back to 1975, when owner and founder Mike Smola began building homes — over <strong>100 years of combined construction experience</strong>.</p>
    <h2>True customer advocates: insurance help</h2>
    <p>We help you through the claims process with a thorough inspection and in-depth documentation of the damage. A team member walks your property with the adjuster to help you receive a fair insurance payout.</p>
    <h2>Our family is here to protect yours</h2>
    <p>We treat every customer as a neighbor and friend — with dignity and respect.</p>''',
    f'<section class="sec soft"><div class="wrap">{head_sh("What happens next", "Our emergency response", "", True)}{process([("Call us", f"Reach our team at {PHONE} — we\'re highly responsive."), ("Protect your home", "We cover the damage first to stop further harm."), ("Document for insurance", "Detailed photos and notes — we can meet your adjuster."), ("Repair or replace", "We complete the full restoration, inside and out.")])}</div></section>',
    F('emergency', 'diy', 'claim_time'), [R('storm-damage.html', 'Storm Damage', 'Hail, wind & claims', 'hail'), R('roof-repair.html', 'Roof Repair', 'Leaks & damaged shingles', 'wind'), R('roof-replacement.html', 'Roof Replacement', 'A brand-new roof', 'aerial2')],
    ('Don\'t wait — call today', 'Delay leaves your home exposed. Schedule a free inspection now.', 'Request Emergency Help'), 'res'))

warranty_ex = '''<ol class="xlist">
<li>Damage from causes beyond normal use, including:<ol><li>Acts of God, such as hail storms or storms of unusual intensity.</li><li>Wind velocities greater than 54 miles per hour (Beaufort scale no. 9).</li><li>Traffic on the roof or impact from falling objects.</li></ol></li>
<li>Damage from inadequate attic ventilation.</li>
<li>Damage from alterations made after completion that were not authorized in writing by a company representative.</li>
<li>Damage from building settlement, or buckling or cracking of the roof deck, walls or foundations.</li>
<li>Any repair or replacement cost not authorized in writing by a company representative.</li>
<li>The warranty is effective only upon payment in full of the contract and is non-transferable.</li>
<li>Covers repair of the product installed by the company only, excluding building damage and interior contents. Limited to the initial roofing contract cost, reduced by 10% for each year from the completion date.</li>
<li>Claims must be submitted within sixty (60) days of discovering the defect, with a complete, detailed description.</li>
<li>The warranty cannot be changed once issued and is not valid unless signed by an authorized representative.</li></ol>'''
pages.append(service_page('roof-warranty.html', 'Roof Warranty', 'Action Roofing provides a 5-year limited workmanship warranty on new roof projects in Central Texas. Coverage, exclusions and warranty requests.',
    [('Residential', 'residential-roofing.html'), ('Roof Warranty', None)], 'Roof Warranty from <em>Action Roofing</em>', 'Proudly serving Central Texas since 2005 — and standing behind every new roof we install.', IM['install'], RES,
    f'''<p class="lede">Action Roofing provides a <strong>5-year limited workmanship warranty</strong> on new roof projects we complete in Central Texas. If problems arise after installation, you can submit a warranty repair request below.</p>
    <h2>What does our new roof warranty cover?</h2>
    {ticks(['Errors or mishaps during installation. If your roof leaks because of a defect in our original workmanship, we repair the defective area(s) at no charge.', 'Five years from the date of project completion.', 'If a manufactured product fails, we arrange for a manufacturer\'s representative to contact you so you can file under the manufacturer\'s warranty — and we keep helping throughout your roof\'s service life.'])}
    <h2>What damage isn't covered?</h2>
    {warranty_ex}
    <div class="callout"><span class="ib">{ic('dollar')}</span><div><h3>Service charge</h3><p>If roof damage is found not to be caused by our workmanship, a charge of $125.00 plus $35.00 per hour of travel time to and from the repair address applies.</p></div></div>
    <h2>How do I know if damage is covered?</h2>
    <p>Water damage can come from sources other than your roof, such as plumbing or HVAC. A telltale sign: a leak that drips when it isn't raining. If you're unsure of the cause, <a href="contact.html">contact us</a> before filing a warranty request.</p>''',
    f'''<section class="sec soft" id="warranty-request"><div class="wrap" style="max-width:860px">{head_sh("Warranty request", "Submit a warranty repair request", "For new roofs completed by Action Roofing within the last five years.", True)}
    <form class="gform rv" data-form="warranty" novalidate data-ok="Thanks {{name}}! We received your warranty request and will contact you soon.">
      {fl('name', 'Full name', req=True, ac='name')}{fl('phone', 'Phone', 'tel', True, ac='tel')}
      {fl('address', 'Property address', req=True, full=True, ac='street-address')}
      {fl('install_date', 'Roof installation date (MM/DD/YYYY)', req=True, extra=' inputmode="numeric"')}{fl('email', 'Email', 'email', ac='email')}
      <div class="fl f"><textarea id="f_issue" name="issue" rows="3" placeholder=" "></textarea><label for="f_issue">Describe the problem</label></div>
      <label class="chkl full"><input type="checkbox" name="preauth" required> I agree to a $195 credit card preauthorization. *</label>
      <button class="btn btn-red" type="submit">Submit Warranty Request {ic('arrow', 'ic go')}</button>
      {ok_box()}
    </form></div></section>''',
    [FAQS['warranty']], [R('roof-replacement.html', 'Roof Replacement', 'New roofs with warranty', 'aerial2'), R('roof-repair.html', 'Roof Repair', 'Out-of-warranty repairs', 'wind'), R('contact.html', 'Contact Us', 'Not sure if you\'re covered?', 'roofer')],
    ('Our core values: Performance, Precision, Pride', 'When you partner with us, you\'re family — before and after the job.'), 'res'))

# ================================================================== COMMERCIAL
pages.append(service_page('commercial-roofing.html', 'Commercial Roofing', 'Commercial roofing contractor in Austin & Central Texas — inspections, repairs, replacements and maintenance planned around your business.',
    [('Commercial Roofing', None)], 'Commercial <em>Roofing</em>', 'Premier commercial roofing in Austin and Central Texas — individualized recommendations, strategic planning and ongoing support.', IM['com_bldg'], COM,
    f'''<p class="lede">Commercial roofing projects require an experienced roofer who knows when it's time to repair, restore or replace. As a local commercial roofer serving Central Texas, we offer:</p>
    {ticks(['Roof inspections', 'Roof repairs', 'Roof replacements', 'Roof maintenance', 'Windows, siding &amp; doors'], two=True)}
    <h2>Commercial roof inspection</h2>
    <p>We offer a <strong>free inspection</strong> before any project. Our team inspects every square inch of your existing system, factors in your timeline, and plans the work to avoid disrupting your daily operations — using only the highest quality materials.</p>
    <h2>Commercial roof repair</h2>
    <p>We plan around your business: agreeing on a timeline, minimizing disruption, noise and building access issues, and meeting our deadlines.</p>
    {figure(IM['metal_crew'], 'Crew installing a metal roof on a building', 'Commercial installation')}
    <h2>Commercial roof installation</h2>
    <p>Your replacement plan is built around your business. We explain the process up front and keep disturbance to a minimum.</p>
    <h2>Ongoing maintenance &amp; support</h2>
    <p>As a local business ourselves, we offer service after the sale — with a focus on honesty, precision and customer satisfaction.</p>''',
    f'''<section class="sec dark"><div class="wrap split2">
      <div class="rv rv-l"><div class="kick">Best commercial roofer in Central TX</div><h2>Over 3 generations of experience</h2><p>We work with a wide range of commercial roofing systems and exterior services.</p>
      {ticks(['Metal roofing', 'Slate roofing', 'Low-slope roofing', 'Storm damage repair', 'Roof inspections', 'Gutter systems', 'Carpentry', 'Siding &amp; painting'], two=True)}</div>
      <div class="rv rv-r">{scards([(f, t, d, IM[im]) for (f, t, _, d), im in zip(COM[1:], ['aerial2', 'crew', 'metal_crew'])])}</div></div></section>''',
    F('inspect', 'hire', 'metal_adv'), None, ('A family-owned business, local and client-centric', 'Tell us about your building and we\'ll plan a free commercial inspection.'), 'com'))

pages.append(service_page('commercial-roof-replacement.html', 'Commercial Roof Replacement', 'Commercial roof replacement in Georgetown & Central Texas. Honest recommendations, energy-efficient systems that can last 20–50+ years.',
    [('Commercial', 'commercial-roofing.html'), ('Roof Replacement', None)], 'Commercial Roof <em>Replacement</em>', 'Your commercial roof is the first line of defense against rain, extreme temperatures and more.', IM['com_bldg'], COM,
    f'''<p class="lede">Warning signs like leaks and rising energy bills can mean your commercial roof is failing. Not every issue requires a replacement — we inspect your roof and give you an honest recommendation.</p>
    <h2>Does my commercial roof need to be replaced?</h2>
    <p>Replacement becomes more likely in these situations:</p>''',
    f'''<section class="sec soft"><div class="wrap">{fcards([('storm', 'Severe roof damage', 'Minor problems are fixed by repair. When damage is widespread, replacement becomes more cost-effective.'),
             ('clock', 'Near the end of its life', 'Aging roofs have deeper problems, so repairs only act as a stopgap — and issues increase year by year.'),
             ('layers', 'Time for an upgrade', 'Modern systems offer better durability and energy efficiency.'),
             ('dollar', 'A long-term investment', 'A new commercial roof can last 20–30 years depending on material — and more than 50 for metal. Energy savings can help it pay for itself.')], 'g4')}</div></section>
    <section class="sec dark"><div class="wrap"><div class="sband rv"><div class="st"><b>20–30</b><span>Years for many commercial systems</span></div><div class="st"><b data-n="50" data-suf="+">50+</b><span>Years for metal</span></div><div class="st"><b data-n="3">3</b><span>Generations of experience</span></div><div class="st"><b>Free</b><span>Commercial inspection</span></div></div></div></section>''',
    F('inspect', 'metal_adv'), [R('commercial-roof-repair.html', 'Commercial Repair', 'Fix it promptly', 'crew'), R('commercial-metal-roofing.html', 'Commercial Metal', 'Built to last 50+ years', 'metal_crew'), R('storm-damage.html', 'Storm Damage', 'Hail & wind restoration', 'hail')],
    ('Your top commercial roofing company', 'We build to the highest standards, never cut corners — and treat you like family. Request an inspection and quote.'), 'com'))

pages.append(service_page('commercial-roof-repair.html', 'Commercial Roof Repair', 'Commercial roof repair near you in Central Texas — leaks, membrane cracks, storm damage and flashing. Free inspection and budget-friendly recommendations.',
    [('Commercial', 'commercial-roofing.html'), ('Roof Repair', None)], 'Commercial Roof <em>Repair</em>', 'Not every problem needs a teardown. Central Texas\' premier, locally owned roofing company can help.', IM['crew'], COM,
    f'''<p class="lede">Repairs are most effective when done promptly — small cracks can grow into leaks or wider damage. Catch problems early and you'll protect your building, your people and your budget.</p>
    <h2>Is a repair right for my commercial roof?</h2>
    <p>Common problems that can be fixed with a repair:</p>
    {ticks(['Minor or isolated leaks', 'Cracks or gaps in the membrane', 'Damage due to wind, hail and severe weather', 'Damaged flashing and other components', 'Poor maintenance'], two=True)}
    <p>The best way to decide is an inspection — and ours is free.</p>
    {figure(IM['roofer'], 'Roofer inspecting a roof edge from a ladder', 'Roof inspection')}
    <h2>Why choose Action Roofing?</h2>''',
    f'<section class="sec soft"><div class="wrap">{fcards([("target", "Individualized recommendations", "Every project is its own problem. We start with a free inspection and propose next steps that fit your budget."), ("users", "More than just a sale", "We aim for long-term relationships with local businesses — service you can count on, year after year."), ("clock", "Prompt, planned repairs", "We schedule around your operations to minimize disruption.")])}</div></section>',
    F('signs', 'inspect'), [R('commercial-roof-replacement.html', 'Commercial Replacement', 'When repair isn\'t enough', 'com_bldg'), R('commercial-metal-roofing.html', 'Commercial Metal', 'Durable & sustainable', 'metal_crew'), R('storm-damage.html', 'Storm Damage', 'Hail & wind', 'hail')],
    ('Request an inspection and quote', 'Free commercial roof inspection with budget-friendly recommendations.'), 'com'))

pages.append(service_page('commercial-metal-roofing.html', 'Commercial Metal Roofing', 'Commercial metal roofing contractors in Georgetown, TX — installation, replacement, inspection, repair and maintenance of durable, sustainable metal roofs.',
    [('Commercial', 'commercial-roofing.html'), ('Metal Roofing', None)], 'Commercial Metal <em>Roofing</em>', 'Metal is the perfect choice for many commercial properties — and we install, repair and maintain it.', IM['metal_crew'], COM,
    f'''<p class="lede">We work with a wide range of metal roofing materials and plan every commercial metal roof from start to finish with the owner.</p>
    <h2>Our commercial metal roofing services</h2>
    {ticks(['<strong>Installations &amp; replacements</strong>', '<strong>Inspections &amp; repairs</strong>', '<strong>Maintenance</strong> to monitor the health of your roof'])}
    <div class="figure rv" style="display:grid;grid-template-columns:1fr 1fr;gap:0"><img src="{img(IM['com_metal'], 600)}" alt="A commercial metal roof in Georgetown Texas" loading="lazy" style="aspect-ratio:3/4"><img src="{img(IM['metal_res'], 900)}" alt="Metal roof installation in progress" loading="lazy" style="aspect-ratio:3/4"></div>
    <h2>Why choose metal for a commercial roof?</h2>''',
    f'''<section class="sec dark"><div class="wrap">
      <div class="sband rv" style="margin-bottom:60px"><div class="st"><b data-n="50" data-suf="+">50+</b><span>Years expected lifespan</span></div><div class="st"><b data-n="70" data-suf="+">70+</b><span>Years when maintained</span></div><div class="st"><b data-n="95" data-suf="%">95%</b><span>Recycled material (up to)</span></div><div class="st"><b>~100%</b><span>Recyclable at end of life</span></div></div>
      {fcards([('shield', 'Supreme durability', 'Metal easily stands up to hail, high winds and heat — protecting employees, merchandise, stock and equipment.'),
               ('clock', 'Unmatched longevity', 'Single-ply membranes typically last 20–30 years. A new metal roof is expected to last at least 50.'),
               ('leaf', 'Highly sustainable', 'Made with up to 95% recycled materials and nearly 100% recyclable at the end of its life.'),
               ('sun', 'A long-term investment', 'Metal insulates, and light-colored coatings reflect summer heat — often offsetting the higher initial cost.')], 'g4')}</div></section>''',
    F('metal_adv', 'metal_cost'), [R('metal-roofing.html', 'Residential Metal', 'Metal for your home', 'metal_home'), R('commercial-roof-replacement.html', 'Commercial Replacement', 'Plan your new roof', 'com_bldg'), R('commercial-roof-repair.html', 'Commercial Repair', 'Fix problems early', 'crew')],
    ('Your commercial metal roofing contractors', 'Serving Austin and Central Texas since 2005. Request a free commercial estimate.'), 'com'))

# ================================================================== STORM
pages.append(service_page('storm-damage.html', 'Storm Damage Repair', 'Storm damage repair in Austin & Central Texas — roof, siding and gutter hail damage, insurance claim help and reinspections after a denial.',
    [('Storm Damage', None)], 'Storm Damage <em>Services</em>', 'Local experts in storm damage repair — and in helping you work with your insurance company.', IM['hail'], STORM_SIDE,
    f'''<p class="lede">Central Texas storms can cause damage you can't see from the ground. After any major storm, have your roof inspected. Signs to look for:</p>
    {ticks(['Torn or damaged shingles', 'Dents or holes in your roof', 'Leaks or water spots', 'Dents in metal flashing', 'Dents in siding', 'Loose granules on the ground beneath your roofline', 'Dents on your vehicle'], two=True, cls='warn')}
    {figure(IM['storm_house'], 'Home after storm restoration roofing by Action Roofing', 'Storm restoration · Central Texas')}
    <h2>A local company you can trust</h2>
    <p>Our team's construction experience in Central Texas dates back to 1975. We restore roofs, siding, windows, gutters and more after storms — one contractor for the whole job.</p>''',
    f'''<section class="sec soft"><div class="wrap">{head_sh("Storm services", "Hail damage restoration", "", True)}
      {fcards([('home', 'Roof hail damage', 'Inspection, documentation and full repair or replacement of hail-damaged roofs.'), ('layers', 'Siding hail damage', 'We help with siding claims and restore your exterior.'), ('drop', 'Gutter hail damage', 'A repair or replacement plan for dented or damaged gutters.')])}</div></section>
    <section class="sec dark"><div class="wrap split2">
      <div class="rv rv-l"><div class="kick">Facing a claim denial?</div><h2>All hope is not lost — file for a reinspection</h2>
        <p>Denials can often be challenged, typically by requesting a reinspection with a roofer present. Common reasons claims get missed:</p>
        {ticks(['Payouts that only cover gutters, metal vents and flashing — shingle damage is often denied', 'Adjusters are often from out of town and may not know local building codes (most policies cover code upgrades)'])}
        <h3 style="font-size:24px;text-transform:uppercase;margin-top:26px">The reinspection process</h3>
        {ticks(['<strong>Ask good questions</strong> — ask why your roof didn\'t qualify, and mention neighbors who got replacements', '<strong>Contact a roofing professional immediately</strong> — before you file for reinspection', '<strong>Find what may have been missed</strong> — a roofer can document damage the first inspection overlooked'])}</div>
      <div class="imgf rv rv-r"><div class="ph clip"><img src="{img(IM['exterior'], 1100)}" alt="Home exterior under restoration after storm damage" loading="lazy"></div><div class="tagb"><b>3</b><span>Steps to work<br>with your insurer</span></div></div></div></section>
    <section class="sec"><div class="wrap">{head_sh("Insurance help", "Let us help you work with your insurance company", "", True)}
      {process([('Thorough inspection', 'We inspect your property and document every bit of storm damage.'), ('Meet the adjuster', 'A team member meets your adjuster on site and shares our findings.'), ('Restore your home', 'We plan and complete all repairs to restore your roof and exterior.')])}</div></section>''',
    F('hail_signs', 'claim_time', 'hail_cost', 'prevent'), [R('emergency-roofing.html', 'Emergency Roofing', 'Fast response', 'storm_rest'), R('roof-replacement.html', 'Roof Replacement', 'A brand-new roof', 'aerial2'), R('roof-repair.html', 'Roof Repair', 'Fix storm damage', 'wind')],
    ('Free, no-obligation storm inspection', 'Contact us today — we\'ll document the damage and help with your claim.'), 'storm'))

# ================================================================== GALLERY
G = [('aerial', 'shingle', 'Shingle roof replacement', 'Aerial view · Central Texas'), ('metal_home', 'metal', 'New metal roof', 'Residential metal roofing'),
     ('storm_house', 'storm', 'Storm restoration', 'Roof replaced after storm damage'), ('aerial2', 'shingle', 'Full re-roof in progress', 'Aerial view of tear-off and install'),
     ('metal_res', 'metal', 'Metal roof installation', 'Panels going on a Texas home'), ('hail', 'storm', 'Hail damage repair', 'Insurance claim restoration'),
     ('crew', 'shingle repair', 'Crew at work', 'Shingle installation on a steep roof'), ('storm_rest', 'storm', 'Storm restoration', 'Roof and exterior restoration'),
     ('install', 'shingle', 'New shingle installation', 'Precision nailing on every course'), ('exterior', 'storm', 'Exterior restoration', 'Roof, siding and more'),
     ('inspect', 'repair', 'Roof inspection', 'Free inspection and estimate'), ('metal_crew', 'metal', 'Metal roofing crew', 'Standing on a finished metal roof'),
     ('roofer', 'repair', 'Inspection &amp; repair', 'Checking the roof edge and gutters'), ('nailing', 'shingle', 'Shingle detail', 'Installing new shingles'),
     ('cedar', 'shingle', 'Cedar Park roofing', 'Roofer at work in Cedar Park, TX'), ('wind', 'repair', 'Wind damage repair', 'Blown-off shingles replaced')]
gi = ''.join(f'<figure class="gi rv" tabindex="0" role="button" data-cat="{c}" data-full="{img(IM[k], 1800)}" aria-label="View larger: {t}"><img src="{img(IM[k], 800)}" alt="{t} — {s}" loading="lazy"><span class="zoom">{ic("search")}</span><figcaption><b>{t}</b><small>{s}</small></figcaption></figure>' for k, c, t, s in G)
body = phero([('About', 'about.html'), ('Project Gallery', None)], 'Roofing Project <em>Gallery</em>', 'Roof replacements across Central Texas — from Hutto and Killeen to Georgetown and Austin. We share the shingle used on each house.', IM['aerial'],
             ctas=f'<a class="btn btn-red mag" href="#estimate">Schedule my inspection {ic("arrow", "ic go")}</a><a class="btn btn-ghost mag" href="{TEL}">{ic("phone")}{PHONE}</a>')
body += f'''<section class="sec"><div class="wrap">{head_sh("Our work", "Simplifying the roofing process", "Action Roofing takes the stress out of your roof replacement. Browse recent projects — tap any photo to enlarge.", True)}
<div class="fchips rv" role="group" aria-label="Filter projects"><button class="on" data-f="all" aria-pressed="true">All projects</button><button data-f="shingle" aria-pressed="false">Shingle roofs</button><button data-f="metal" aria-pressed="false">Metal roofs</button><button data-f="storm" aria-pressed="false">Storm restoration</button><button data-f="repair" aria-pressed="false">Inspections &amp; repairs</button></div>
<div class="gal-grid" id="galGrid">{gi}</div></div></section>
<div class="lbox" id="lbox" role="dialog" aria-modal="true" aria-label="Project photo"><button class="lx" type="button" aria-label="Close">{ic("x")}</button><button class="lp" type="button" aria-label="Previous photo">{ic("left")}</button><figure><img alt=""><figcaption></figcaption></figure><button class="ln" type="button" aria-label="Next photo">{ic("arrow")}</button></div>''' + ctaband('Want a roof like these?', 'Curious what a specific shingle may look like on your home? Let\'s talk.', 'Schedule my inspection')
pages.append(page('project-gallery.html', 'Roofing Project Gallery', 'Photos of recent roof replacements, metal roofs and storm restoration projects by Action Roofing across Central Texas.', 'about', body))

# ================================================================== REVIEWS
body = phero([('About', 'about.html'), ('Reviews', None)], 'Roofing <em>Reviews</em>', 'Read reviews of our work and find out what you\'ll love about Action Roofing.', IM['storm_house'],
             ctas=f'<a class="btn btn-red mag" href="{GOOGLE_REVIEWS}" target="_blank" rel="noopener">Read all on Google {ic("ext")}</a><a class="btn btn-ghost mag" href="#estimate">Get a Free Estimate</a>')
body += f'''<section class="sec"><div class="wrap">
  <div class="rsum rv"><div><div class="big">4.9</div><div class="stars">★★★★★</div></div>
    <div><h2 style="font-size:clamp(28px,3vw,40px);margin-bottom:6px">Rated 4.9 from 321 Google reviews</h2><p class="mut" style="margin:0">Customers often mention our help with insurance claims, punctual and clean crews, and responsive owners and staff.</p></div>
    <a class="btn btn-dark" href="{GOOGLE_REVIEWS}" target="_blank" rel="noopener">Leave a review {ic("star")}</a></div>
  <div class="feat-q rv" style="margin-top:30px"><div class="bigav">RC</div><div><p class="q">“It Was a Great Experience!”</p><p>“Taylor was very professional and answered any and all my questions.” — <strong style="color:#fff">Randy C.</strong></p></div></div>
  <div class="rgrid" id="rgrid"></div>
  <p class="note">Review highlights summarized from Google reviews — replace with full review text before launch.</p>
</div></section>
<section class="sec soft"><div class="wrap">{head_sh("A wide range of services", "Protecting your property from every angle", "", True)}
{fcards([('home', 'Residential roofing', 'Inspections, repairs, and complete replacements and installations from a family-owned roofer.', 'residential-roofing.html'),
         ('building', 'Commercial roofing', 'Commercial repairs and full replacements, with expertise in metal roofing.', 'commercial-roofing.html'),
         ('storm', 'Storm restoration', 'We restore roofs, siding, windows, gutters and decks after storms — the only contractor you need.', 'storm-damage.html')])}</div></section>''' + ctaband('The difference is in our values', 'Performance, precision and pride. Contact us today to schedule an inspection!')
pages.append(page('reviews.html', 'Roofing Reviews', 'Action Roofing & Construction is rated 4.9 stars from 321 Google reviews. Read what Central Texas homeowners say about our roofing work.', 'about', body))

# ================================================================== REFERRAL
lv = lambda tier, name, n, items, top=False: (f'<div class="lv rv{" top" if top else ""}"><span class="tier">{tier}</span><h3>{name}</h3><div class="need">Submit <b>{n}</b> qualified lead{"s" if n > 1 else ""}</div>'
                                              + (f'<div class="or">Choose one</div>' if len(items) > 1 else '') + '<ul>' + ''.join(f'<li>{x}</li>' for x in items) + '</ul></div>')
body = phero([('About', 'about.html'), ('Referral Rewards', None)], 'Referral <em>Rewards</em>', 'You have a lot of choices when it comes to roofers — so we want to thank you for choosing Action Roofing.', IM['metal_home'],
             ctas=f'<a class="btn btn-red mag" href="#refer">Submit a referral {ic("arrow", "ic go")}</a><a class="btn btn-ghost mag" href="{GOOGLE_REVIEWS}" target="_blank" rel="noopener">Leave a Google review</a>', pill='Elite Referral Reward program')
body += f'''<section class="sec"><div class="wrap">{head_sh("How it works", "Refer friends. Earn rewards.", "We are proud of the service we provide and the quality of each job. Our referral program thanks customers who send friends and family our way.", True)}
{process([('Leave a review', 'Leave an honest review on Google Reviews.'), ('Submit a referral', 'Fill out the referral form with your name and your friend\'s contact info.'), ('Earn a point', 'When your referral becomes a closed project, you earn one Referral Reward point.'), ('Cash in or save', 'Cash in a point right away — or save up for a higher-level reward.')])}</div></section>
<section class="sec soft"><div class="wrap">{head_sh("Reward levels", "Pick your reward", "", True)}
<div class="levels">{lv('Level 1', 'The Good Neighbor', 1, ['$250 Visa Gift Card'])}
{lv('Level 2', "We're Friends!", 3, ['32GB iPad / AirPods combo', '55" Vizio Class M-Series TV', '$500 donation to a non-profit in your name', '$500 Southwest Airlines gift card', '$500 Visa gift card', '$500 Amazon gift card'])}
{lv('Level 3', "We're Family!", 5, ['50" Vizio V-Series TV', 'Gaming package — Oculus Quest 2 &amp; Nintendo Switch', '$1,000 Visa gift card'])}
{lv('Level 4', 'Tropical Trip', 10, ['1-week all-inclusive resort stay', 'Roundtrip airfare for 2 from AUS', 'Accommodations included'], top=True)}</div>
<div class="fine rv" style="margin-top:30px"><strong>*Qualified leads &amp; program terms</strong><ul>
<li>A qualified lead is the purchase of a new or replacement roof of at least 2,000 square feet.</li>
<li>Referrals must be made within a 12-month period starting from receipt of final payment on the first referral.</li>
<li>Points must be final billed to count for that calendar year. Each reward can be cashed in once.</li>
<li>Referrals must be submitted through the online referral form. Participants must be 18 or older.</li>
<li>Participants must leave an online review on Yelp or Google Reviews, verified at redemption.</li></ul></div></div></section>
<section class="sec" id="refer"><div class="wrap" style="max-width:900px">{head_sh("Have a referral for us? Hooray!", "Submit your referral", "Just fill out the form to get started — we'll track your points once the referred project is complete.", True)}
<form class="gform rv" data-form="referral" novalidate data-ok="Thanks {{name}}! We received your referral — we'll be in touch.">
  <fieldset><legend><span>1</span>Your information</legend>
    {fl('name', 'Full name', req=True, ac='name')}{fl('phone', 'Phone', 'tel', True, ac='tel')}
    {fl('email', 'Email', 'email', True, ac='email')}{fl('address', 'Address', req=True, ac='street-address')}
    {fl('city', 'City', req=True, ac='address-level2')}{fl('zip', 'ZIP code', req=True, ac='postal-code', extra=' inputmode="numeric"')}</fieldset>
  <fieldset><legend><span>2</span>Who are you referring?</legend>
    {fl('ref_name', 'Referral name', req=True)}{fl('ref_phone', 'Referral phone', 'tel', True)}
    {fl('ref_email', 'Referral email', 'email', True)}{fl('ref_address', 'Referral address', req=True)}
    {fl('ref_city', 'Referral city', req=True)}{fl('ref_zip', 'Referral ZIP code', req=True, extra=' inputmode="numeric"')}</fieldset>
  <button class="btn btn-red" type="submit">Submit Referral {ic('gift')}</button>
  {ok_box()}
  <p class="priv">State: Texas. Referral rewards subject to the program terms above.</p>
</form></div></section>'''
pages.append(page('referral-rewards.html', 'Referral Rewards', 'Refer a friend to Action Roofing and earn rewards — from a $250 Visa gift card to a tropical trip for two.', 'about', body))

# ================================================================== CONTACT
body = phero([('Contact', None)], 'Contact <em>Us</em>', 'We offer free estimates for most services and look forward to scheduling your appointment at a time that is convenient for you.', IM['roofer'],
             ctas=f'<a class="btn btn-red mag" href="{TEL}">{ic("phone")}Call {PHONE}</a><a class="btn btn-ghost mag" href="#" data-chat="">{ic("chat")}Chat with us</a>')
body += f'''<section class="sec"><div class="wrap">
<div class="ccards">
  <a class="ccard rv" href="{TEL}"><span class="ib">{ic("phone")}</span><small>Call us</small><b>{PHONE}</b><span class="mut">Fastest way to reach our team</span></a>
  <a class="ccard rv" href="https://maps.google.com/?q=7200+Ranch+Road+2243+Georgetown+TX+78628" target="_blank" rel="noopener"><span class="ib">{ic("pin")}</span><small>Visit</small><b>{ADDR1}</b><span class="mut">{ADDR2}</span></a>
  <a class="ccard rv" href="#estimate"><span class="ib">{ic("tag")}</span><small>Free estimate</small><b>Request online</b><span class="mut">We'll call to schedule</span></a>
  <a class="ccard rv" href="#" data-chat=""><span class="ib">{ic("chat")}</span><small>24/7 assistant</small><b>Ask a question</b><span class="mut">Instant answers, any time</span></a>
</div></div></section>
<section class="sec soft"><div class="wrap split2">
  <div class="rv rv-l"><div class="kick">Send us a message</div><h2>How can we help?</h2>
    <form class="gform" data-form="contact" novalidate style="margin-top:24px">
      {fl('name', 'Full name', req=True, ac='name')}{fl('phone', 'Phone', 'tel', True, ac='tel')}
      {fl('email', 'Email', 'email', True, full=True, ac='email')}
      {fl('address', 'Address', full=True, ac='street-address')}
      <div class="fl f"><textarea id="f_msg" name="msg" rows="4" placeholder=" "></textarea><label for="f_msg">Message</label></div>
      <button class="btn btn-red" type="submit">Send Message {ic("send")}</button>
      {ok_box()}
    </form></div>
  <div class="rv rv-r"><div class="mapframe"><iframe title="Map to Action Roofing, 7200 Ranch Road 2243, Georgetown TX" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://maps.google.com/maps?q=7200%20Ranch%20Road%202243%20Georgetown%20TX%2078628&amp;z=12&amp;output=embed"></iframe></div>
    <div style="display:flex;justify-content:space-between;align-items:center;gap:16px;flex-wrap:wrap;margin-top:24px"><div><strong>Follow us</strong><br><span class="mut">News, projects &amp; tips</span></div>{social("lt")}</div></div>
</div></section>'''
pages.append(page('contact.html', 'Contact Us', 'Contact Action Roofing & Construction — 7200 Ranch Road 2243, Georgetown, TX 78628 · (512) 844.1802. Free estimates for most services.', 'contact', body))

# ================================================================== BLOG
POSTS = [('residential-roofing-repair', 'Residential Roofing Repair', 'August 27, 2024', 'inspect', 'Repair'), ('roofing-storm-damage', 'Roofing Storm Damage', 'August 22, 2024', 'tree', 'Storm'),
         ('storm-roof-damage', 'Storm Roof Damage', 'August 20, 2024', 'storm_house', 'Storm'), ('residential-roof-service', 'Residential Roof Service', 'August 15, 2024', 'install', 'Residential'),
         ('storm-damage-roof-repair', 'Storm Damage Roof Repair', 'August 13, 2024', 'storm_rest', 'Storm'), ('licensed-roofers-near-me', 'Licensed Roofers Near Me', 'August 8, 2024', 'metal_crew', 'Hiring'),
         ('reputable-roofing-contractors-near-me', 'Reputable Roofing Contractors Near Me', 'August 6, 2024', 'aerial2', 'Hiring'), ('georgetown-roofing', 'Georgetown Roofing', 'August 1, 2024', 'courthouse', 'Local'),
         ('residential-roof-repair-near-me', 'Residential Roof Repair Near Me', 'July 25, 2024', 'hail', 'Repair'), ('recommended-roofers-near-me', 'Recommended Roofers Near Me', 'July 23, 2024', 'crew', 'Hiring'),
         ('roofer', 'Roofer', 'July 18, 2024', 'nailing', 'Tips'), ('reliable-roofing-companies-near-me', 'Roofing Companies Near Me', 'July 16, 2024', 'aerial', 'Hiring'),
         ('evaluate-roofing-contractor-near-me', 'Roofing Contractor Near Me', 'July 11, 2024', 'crew', 'Hiring'), ('roofing', 'Roofing', 'July 9, 2024', 'install', 'Tips'),
         ('roof-repair-tips', 'Roof Repair', 'July 4, 2024', 'wind', 'Repair'), ('professional-roofer-near-me', 'Roofer Near Me', 'July 2, 2024', 'roofer', 'Hiring'),
         ('repairs-roof', 'Repairs Roof', 'June 27, 2024', 'exterior', 'Repair'), ('roof-contractors-near-me', 'Roof Contractors Near Me', 'June 25, 2024', 'aerial2', 'Hiring'),
         ('roofing-contractor', 'Roofing Contractor', 'June 20, 2024', 'nailing', 'Tips'), ('roofing-repairs', 'Roofing Repairs', 'June 18, 2024', 'gutter', 'Repair'),
         ('roofer-near-me', 'Roofer Near Me', 'June 13, 2024', 'crew', 'Hiring'), ('roof-companies', 'Roof Companies', 'June 11, 2024', 'roofer', 'Tips'),
         ('roofing-companies-near-me', 'Roofing Companies Near Me', 'June 6, 2024', 'metal_home', 'Hiring'), ('roofing-company', 'Roofing Company', 'June 4, 2024', 'wind', 'Tips')]
cards = ''.join(f'<a class="bc rv" href="https://actionroofingaustin.com/{s}/" target="_blank" rel="noopener"><div class="im"><img src="{img(IM[k], 700)}" alt="" loading="lazy"><span class="cat">{c}</span></div><div class="bd"><time>{d}</time><h3>{t}</h3><span class="lnk">Read article {ic("ext")}</span></div></a>' for s, t, d, k, c in POSTS)
body = phero([('About', 'about.html'), ('Blog', None)], 'Our <em>Blog</em>', 'Roofing tips and advice from our team — repairs, storm damage, choosing a contractor and more.', IM['crew'])
body += f'<section class="sec"><div class="wrap">{head_sh("Latest articles", "Roofing advice from Central Texas pros", "", True)}<div class="bgrid">{cards}</div><p class="note" style="text-align:center;margin-top:30px"><a class="btn btn-line" href="https://actionroofingaustin.com/blog/" target="_blank" rel="noopener">Older articles {ic("ext")}</a></p></div></section>'
pages.append(page('blog.html', 'Roofing Blog', 'Roofing blog from Action Roofing & Construction in Georgetown, Texas — repair tips, storm damage advice and how to choose a roofer.', 'about', body))

# ================================================================== SERVICE AREAS + CITIES
HQ = CITIES[0]


def miles(a, b):
    R = 3958.8
    la1, lo1, la2, lo2 = map(math.radians, (a[2], a[3], b[2], b[3]))
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 2 * R * math.asin(math.sqrt(h))


def bearing(a, b):
    dy, dx = b[2] - a[2], (b[3] - a[3]) * math.cos(math.radians(a[2]))
    return ['east', 'northeast', 'north', 'northwest', 'west', 'southwest', 'south', 'southeast'][round(math.degrees(math.atan2(dy, dx)) / 45) % 8]


map_block = lambda focus='': f'<div class="map rv rv-z"><svg id="mapSvg" data-focus="{focus}" role="img" aria-label="Map of the Action Roofing service area around Georgetown, Texas"></svg><div class="legend"><span><i></i>HQ · Georgetown, TX</span></div></div>'
ccards = lambda skip='': ''.join(
    f'<a class="cc rv{" hq" if s == "georgetown-tx" else ""}" href="{city_file(s)}"><span class="pin">{ic("pin")}</span><h3>{n}</h3><small>{cty} County · {"Our home base" if s == "georgetown-tx" else f"~{round(miles(HQ, c))} mi from our office"}</small><span class="lnk">Roofing in {n} {ic("arrow")}</span></a>'
    for c in CITIES for n, s, _, _, cty in [c] if s != skip)
body = phero([('Service Areas', None)], 'Action Roofing <em>Service Areas</em>', 'Providing quality roofing and construction across Williamson County and all of Central Texas since 2005.', IM['aerial'])
body += f'''<section class="sec"><div class="wrap split2">
  <div class="rv rv-l"><div class="kick">Where we work</div><h2>Serving all of Central Texas</h2><p class="mut">Based in Georgetown on Ranch Road 2243, our crews serve homeowners and businesses from Austin to Temple. Don't see your city? Call us — we likely cover it.</p>
  {ticks(['Williamson County — Georgetown, Round Rock, Cedar Park, Leander, Liberty Hill', 'Travis County — Austin, Pflugerville, Lakeway', 'Bell County — Temple, Belton, Killeen, Salado'])}
  <a class="btn btn-red mag" href="{TEL}">{ic("phone")}{PHONE}</a></div>
  {map_block()}</div></section>
<section class="sec soft"><div class="wrap">{head_sh("Choose your city", "Local roofing near you", "", True)}<div class="cgrid">{ccards()}</div></div></section>''' + ctaband('Proudly serving Central Texas since 2005', 'Free estimates for homes and businesses across the region.')
pages.append(page('service-areas.html', 'Service Areas', 'Action Roofing serves Georgetown, Austin, Round Rock, Cedar Park, Leander, Liberty Hill, Pflugerville, Lakeway, Killeen, Belton, Salado and Temple, TX.', 'areas', body))

LOCAL = {
    'georgetown-tx': ('Georgetown sits at the edge of the Texas Hill Country, known for its historic downtown and beautiful town square — and it\'s our home. Our office is right here on Ranch Road 2243.', 'courthouse', 'center 40%'),
    'austin-tx': ('Austin is one of the fastest-growing cities in the country — and it sits squarely in Central Texas storm territory. From new builds to older homes, we help Austin homeowners and businesses keep their roofs ready for hail, wind and summer heat.', 'aerial2', 'center'),
    'round-rock-tx': ('About 20 miles north of Austin, Round Rock is a city that regularly wins awards for livability. We help Round Rock homeowners and businesses protect their properties from Central Texas hail and high winds.', 'storm_house', 'center'),
}
ROT = ['aerial', 'install', 'metal_home', 'inspect', 'storm_rest', 'crew', 'metal_res', 'exterior', 'aerial2', 'hail', 'roofer']
for idx, c in enumerate(CITIES):
    n, s, la, lo, cty = c
    d = round(miles(HQ, c))
    near = sorted((x for x in CITIES if x[1] != s), key=lambda x: miles(c, x))[:4]
    intro, hero_k, pos = LOCAL.get(s, (f'{n} is in {cty} County, about {d} miles {bearing(HQ, c)} of our Georgetown office — well within our everyday service area. Like the rest of Central Texas, {n} sees hail, high winds and intense summer heat, and we\'re ready to help when your roof takes a hit.', ROT[idx % len(ROT)], 'center'))
    where = 'right here in Georgetown' if s == 'georgetown-tx' else f'just ~{d} miles away in Georgetown'
    body = phero([('Service Areas', 'service-areas.html'), (n, None)], f'Roofing Contractors <em>{n}, TX</em>', f'Providing quality roofing and construction in {n}, TX since 2005 — residential, commercial and storm restoration from a local, family-owned team.', IM[hero_k], pill=f'Serving {n} &amp; {cty} County', pos=pos)
    body += f'''<section class="sec"><div class="wrap split2">
  <div class="rv rv-l"><div class="kick">Proudly serving {n}, TX</div><h2>Your trusted roofers in <span class="hl">{n}</span></h2>
    <p class="mut" style="font-size:17px">{intro}</p>
    <p class="mut">We're a full-service roofing contractor based {where}. Whether you need a quick repair, a full replacement or help after a storm, expect honest recommendations, clear timelines and a clean job site.</p>
    {ticks(['Free inspections &amp; estimates', 'Help with insurance claims', 'Fully insured for your protection', '4.9★ from 321 Google reviews'], two=True)}
    <div class="cta" style="margin:26px 0 0"><a class="btn btn-red mag" href="#estimate">Get a Free Estimate {ic('arrow', 'ic go')}</a><a class="btn btn-line" href="{TEL}">{ic('phone')}{PHONE}</a></div></div>
  {map_block(s)}</div></section>
<section class="sec soft"><div class="wrap">{head_sh("Full service roofing", f"Roofing services in {n}", "Don't delay — book your free inspection today.", True)}
{scards([('residential-roofing.html', 'Residential Roofing', f'Inspections, repairs and complete replacements for {n} homes.', IM['aerial']),
         ('commercial-roofing.html', 'Commercial Roofing', f'Repairs and replacements for {n} businesses, with metal roofing expertise.', IM['com_bldg']),
         ('storm-damage.html', 'Storm Restoration', 'Roofs, siding, windows, gutters and more — the only contractor you need after a storm.', IM['hail'])])}</div></section>
<section class="sec dark"><div class="wrap">{head_sh("The difference is in our values", "Performance. Precision. Pride.", f"Why {n} homeowners choose Action Roofing.", True)}
{fcards([('bolt', 'Performance', 'Roofs built to stand up to severe Texas weather.'), ('target', 'Precision', 'A highly trained crew and attention to every detail.'), ('heart', 'Pride', 'Personal service — when you partner with us, you\'re family.')])}</div></section>
<section class="sec"><div class="wrap">{head_sh("Nearby", f"Also serving near {n}", "", True)}<div class="cgrid">''' + ''.join(
        f'<a class="cc rv" href="{city_file(x[1])}"><span class="pin">{ic("pin")}</span><h3>{x[0]}</h3><small>~{round(miles(c, x))} mi from {n}</small><span class="lnk">Roofing in {x[0]} {ic("arrow")}</span></a>' for x in near) + '</div></div></section>'
    body += faq([(f'Do you serve all of {n}?', f'Yes — {n} is part of our regular Central Texas service area. Call {PHONE} or request a free estimate below.'), FAQS['inspect'], FAQS['hail_signs'], FAQS['claim_time']])
    pages.append(page(city_file(s), f'Roofing Contractors {n}, TX', f'Roofing contractor in {n}, TX — residential, commercial and storm damage roofing from Action Roofing, a family-owned Central Texas roofer since 2005. Free estimates.', 'areas', body))

print(f'Built {len(pages)} pages:', ', '.join(pages))
