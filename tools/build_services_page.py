#!/usr/bin/env python3
"""Build services.html. Content from the cne-eg.com "Services" menu:
beIN CONNECT, beIN BOX OFFICE, CNE showrooms, beIN/OSN dealers, beIN decoders & tuning,
subscriptions and CNE Business. Run from the repo root:  python3 tools/build_services_page.py
"""
import sys, pathlib, json, datetime, urllib.parse
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from build_offer_pages import ROOT, OLD, HOTLINE, WA, ico, e, btn, sec_head, section, card, note, shell, set_meta

SAT = 'Nilesat or Es’hailsat'
# tuning steps per decoder (from /partners/bein/tuning/); the satellite step reads "Nilesat" or "Es'hailsat"
STEPS_MENU = ['Press <b>Menu</b> on your remote control.', 'Select <b>Settings</b>.', 'Scroll down to <b>Installation</b> and press OK.',
              'Select <b>beIN Installation</b> and press OK.', 'Enter the password <b>0000</b>.', 'Select <b>Universal</b> and press OK.',
              f'Make sure the selected satellite is <b>{SAT}</b>.', 'Scroll down to <b>Start Scan</b>.', 'When the scan finishes, select <b>Watch TV Now</b> and press OK.']
STEPS_1000 = ['Press the <b>beIN</b> button on your remote control.', 'Select <b>Settings</b>.', 'Scroll down to <b>Installation</b> and press OK.',
              'Enter the password <b>0000</b>.', 'Scroll down to <b>Search Channels</b>.', f'Make sure the selected satellite is <b>{SAT}</b>.',
              'Scroll down to <b>Transponder</b> and press OK.', 'Select <b>User Define</b> and press OK.', 'Add the frequency manually (see the frequency table below).']
STEPS_HOME = ['Press <b>Home</b>, then <b>Channel Setting</b> → <b>Search Channel</b>.', 'Enter the PIN code <b>0000</b>.', f'Choose the satellite: <b>{SAT}</b>.',
              'Under the satellite name, press <b>Transponder</b>.', 'Choose <b>User Define</b>, fill in the frequency data and press OK.',
              'Press the <b>(+)</b> button on the remote and open <b>Search Option</b>.', 'Set <b>Network search: OFF</b>, <b>Scrambled type: All</b>, <b>Channel type: All</b>, then press OK.',
              'Choose <b>Search</b>, then select <b>Save</b>.']
# menu labels are what the receiver shows on screen, so they stay in English on the Arabic site too
_keep = lambda steps: [__import__('re').sub(r'<b>(?!' + SAT + r'</b>)', '<b translate="no">', x) for x in steps]
STEPS_MENU, STEPS_1000, STEPS_HOME = _keep(STEPS_MENU), _keep(STEPS_1000), _keep(STEPS_HOME)
DECODERS = [('beIN 4K Box', 'bein-4k-box', '/uploads/PDF/Sagemcom 4K Decoder ne.pdf', STEPS_MENU),
            ('beIN 1000s', 'bein-1000s', '/uploads/PDF/beIN 1000s Decoder.pdf', STEPS_1000),
            ('Humax HD Mini', 'humax-hd-mini', '/uploads/PDF/Humax HD Mini Decoder.pdf', STEPS_MENU),
            ('beIN C1', 'bein-c1', '/uploads/PDF/Humax C1 Decoder.pdf', STEPS_HOME),
            ('Humax 3030', 'humax-3030', '/uploads/PDF/Humax 3030 Decoder.pdf', STEPS_MENU),
            ('Humax 4030', 'humax-4030', '/uploads/PDF/Humax 4030 Decoder.pdf', STEPS_HOME)]
FREQ = {
 'Nilesat': [('11013', 'Horizontal', '2/3', 'beIN SPORTS 1, beIN SPORTS 2, beIN SPORTS 3, beIN SPORTS MAX 2, beIN SPORTS MAX 3, beIN SPORTS XTRA 5, beIN SPORTS XTRA 7'),
             ('11054', 'Horizontal', '2/3', 'beIN SPORTS 4, beIN SPORTS 6, beIN SPORTS 8, beIN SPORTS, beIN SPORTS MAX 5, beIN SPORTS XTRA 3, beIN SPORTS XTRA 8'),
             ('12604', 'Horizontal', '2/3', 'beIN SPORTS XTRA 1, beIN SPORTS MAX 1, 4K, beIN SPORTS MAX 4, beIN SPORTS XTRA 6, beIN SPORTS XTRA 9'),
             ('12245', 'Vertical', '2/3', 'beIN SPORTS 5, beIN SPORTS 7, beIN SPORTS XTRA 2, beIN News, beIN SPORTS MAX 6, beIN SPORTS 9, beIN SPORTS XTRA 4'),
             ('11919', 'Horizontal', '3/4', 'AlKass 1, AlKass 2, AlKass 3, AlKass 4')],
 'Es’hailsat': [('10810', 'Horizontal', '2/3', 'beIN SPORTS 1, beIN SPORTS 2, beIN SPORTS 3, beIN SPORTS 5, beIN SPORTS XTRA 1'),
                ('10810', 'Vertical', '2/3', 'beIN SPORTS 8, beIN News, beIN SPORTS MAX 1, beIN SPORTS MAX 6, beIN SPORTS XTRA 3, beIN SPORTS XTRA 4, beIN SPORTS XTRA 9'),
                ('10850', 'Vertical', '2/3', 'beIN SPORTS 7, beIN SPORTS 1 EN, beIN SPORTS 2 FR, beIN SPORTS MAX 2, beIN SPORTS 9, beIN SPORTS XTRA 7'),
                ('10850', 'Horizontal', '2/3', 'beIN SPORTS XTRA 2, beIN SPORTS, beIN SPORTS MAX 3, beIN SPORTS MAX 4, beIN SPORTS MAX 5, beIN SPORTS XTRA 5, beIN SPORTS XTRA 6, beIN SPORTS XTRA 8'),
                ('10890', 'Horizontal', '2/3', 'beIN MOVIES 2, beIN MOVIES 4, Nat Geographic, Nat Geographic WILD, BBC Earth, Food Network HD'),
                ('11310', 'Horizontal', '2/3', 'beIN DRAMA 1, 4K, beIN BOX OFFICE 1'),
                ('11350', 'Vertical', '2/3', 'beIN MOVIES 3, Star Action, Star Movies, Star World HD, Baby TV, Disney Channel, Disney Junior'),
                ('11390', 'Vertical', '2/3', 'beIN SPORTS 4, beIN SPORTS 6, beIN SPORTS 2 EN, beIN SPORTS 1 FR, beIN SERIES 2, beIN BOX OFFICE 2'),
                ('11390', 'Horizontal', '2/3', 'beIN MOVIES 1, beIN SERIES 1, HGTV, beJunior, Jeem, Baraem, Bloomberg'),
                ('11430', 'Vertical', '2/3', 'beIN GOURMET, Cartoonito, Cartoon Network HD, Cartoon Network Arabia, CNN HD, Discovery Channel'),
                ('10770', 'Horizontal', '3/4', 'AlKass 5, AlKass 6, AlKass 7, AlKass 8'),
                ('10770', 'Vertical', '3/4', 'AlKass 1, AlKass 4'),
                ('12245', 'Vertical', '3/4', 'AlKass 1, AlKass 2, AlKass 3, AlKass 4')]}

SERVICES = [('subscribe', 'refresh', 'Subscribe & renew', 'New, renew or manage'),
            ('connect', 'mobile', 'beIN CONNECT', 'Watch on your devices'),
            ('box-office', 'film', 'BOX OFFICE', 'New movies at home'),
            ('showrooms', 'store', 'Showrooms & dealers', 'Help near you'),
            ('tuning', 'tv', 'Decoders & tuning', 'Set up your receiver'),
            ('business', 'briefcase', 'CNE Business', 'For venues & companies')]
NUM = {s[0]: f'{i:02d}' for i, s in enumerate(SERVICES, 1)}

def head(sid, eyebrow, title, sub='', red=''):
    return sec_head(NUM[sid] + ' · ' + eyebrow, title, sub, red)

def hero():
    tiles = ''.join(f'<a class="sv-tile" href="#{i}"><span class="op-ico">{ico(c)}</span><b>{e(t)}</b><small>{e(d)}</small><span class="go">Go {ico("download")}</span></a>'
                    for i, c, t, d in SERVICES)
    return (f'<section class="ab-hero"><div class="wrap">'
            f'<nav class="op-crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span>/</span><b aria-current="page">Services</b></nav>'
            f'<div class="ab-hero-grid"><div><span class="eyebrow">CNE services</span>'
            f'<h1 class="ab-title">Everything you need, <span>from sign-up to screen.</span></h1>'
            f'<p class="ab-lead">Subscribe or renew in minutes, stream on your phone with beIN CONNECT, rent the latest movies, get help at a showroom, tune your receiver, or set up TV for your business — all with CNE.</p>'
            f'<div class="op-cta">{btn("New subscription", "offer-order-online.html", "red", "cart")}{btn("Call 16162", "tel:16162", "line", "phone")}</div></div>'
            f'<figure class="ab-visual"><img src="services/showroom-hero.webp" alt="A CNE agent helping a customer choose a receiver in a showroom" width="1800" height="1012" fetchpriority="high">'
            f'<div class="ab-badge"><i>{ico("store")}</i><span><b>2 showrooms</b><small>Open daily, 9 AM – 9 PM</small></span></div></figure></div>'
            f'<div class="sv-index">{tiles}</div></div></section>')

def subscribe():
    return section('<div class="ab-anchor" id="subscribe">' + head('subscribe', 'Subscriptions', 'Subscribe,', 'Start watching, keep watching, or manage your account online.', 'renew, manage.')
        + '<div class="sv-trio">'
        + card('cart', 'New subscription', 'Order your receiver and package online and have it delivered in 2–5 days.', 'offer-order-online.html', 'Order online', hot=True)
        + card('refresh', 'Renew your subscription', 'Renew online, in the CNE app, with your smart card number, by bank transfer or at a branch.', 'offer-bein-subscription.html', 'All renewal options')
        + card('user', 'Manage subscription', 'Log in to see your subscription details and manage your account.', 'https://sbs.cne-eg.com/login.aspx', 'Log in')
        + '</div>'
        + '<div class="op-cta" style="margin-top:22px">' + btn('Compare packages', 'index.html#packages', 'line', 'list') + btn('Pay in installments with valU', 'offer-valu.html', 'line', 'card') + '</div></div>')

def connect():
    terms = [('tv', 'Available with a satellite subscription.'), ('mobile', 'Works on smartphones, tablets, laptops and computers.'),
             ('shield', 'A verification code is sent to your phone, email and decoder to complete registration.'), ('globe', 'Registration is available only through the CNE website.'),
             ('trophy', 'Content follows your main subscription — not add-on event packages.'), ('user', 'Watch on one device at a time.'),
             ('zap', 'Quality depends on your internet speed, data quota and provider.'), ('calendar', 'Registered devices can’t be removed until the end of the current calendar month.')]
    t = ''.join(f'<div class="sv-term"><span class="op-ico">{ico(i)}</span><p>{e(s)}</p></div>' for i, s in terms)
    return section('<div class="ab-split ab-anchor" id="connect"><div>' + head('connect', 'beIN CONNECT', 'Your subscription,', 'Stream your beIN channels on your phone, tablet or laptop — free with your satellite subscription.', 'on every screen.')
        + '<div class="op-cta" style="margin-top:4px">' + btn('Register for CONNECT', OLD + '/connectsubscribe.aspx', 'red', 'arrow') + '</div></div>'
        + '<figure class="ab-media"><img src="services/connect-devices.webp" alt="A man watching football on a tablet, with a phone and laptop beside him" width="1200" height="900" loading="lazy"></figure></div>'
        + '<h3 class="op-h3"><i>' + ico('info') + '</i>Good to know</h3>'
        + f'<div class="sv-terms" style="margin-top:0">{t}</div>', alt=True)

BO = json.loads((ROOT / 'tools' / 'data' / 'boxoffice.json').read_text(encoding='utf-8'))   # tools/parse_boxoffice.py

def _d(iso): d = datetime.date.fromisoformat(iso); return f'{d.day} {d:%b}'

def schedule(rows=None):
    """beIN's monthly line-up as a timeline with one lane per channel. When CNE receives one, add a 'schedule' list to
    tools/data/boxoffice.json, e.g.
    {"channel": "BOX OFFICE 1", "title": "Movie name", "start": "2027-01-07", "end": "2027-01-13",
     "about": "Action · 2h 10m", "poster": "services/boxoffice/x.webp"}
    (end, about and poster are optional; end defaults to six days after start)."""
    D, day = datetime.date.fromisoformat, datetime.timedelta(days=1)
    rows = [dict(m, end=m.get('end') or (D(m['start']) + 6 * day).isoformat()) for m in (BO.get('schedule') if rows is None else rows) or []]
    if not rows: return ''
    rows.sort(key=lambda m: (m['channel'], m['start']))
    first, last = min(D(m['start']) for m in rows), max(D(m['end']) for m in rows)
    days = (last - first).days + 1
    weeks = ''.join(f'<span style="grid-column:{i + 1}/span {min(7, days - i)}">{_d((first + i * day).isoformat())}</span>' for i in range(0, days, 7))
    lanes = []
    for ch in sorted({m['channel'] for m in rows}):
        n = ch[-1]; films = []
        for k, m in enumerate(x for x in rows if x['channel'] == ch):
            at, span = (D(m['start']) - first).days + 1, (D(m['end']) - D(m['start'])).days + 1
            pic = f'<img src="{m["poster"]}" alt="" width="600" height="886" loading="lazy" decoding="async">' if m.get('poster') else ico('film')
            about = f'<span class="bo-film-about" translate="no" lang="en">{e(m["about"])}</span>' if m.get('about') else ''
            films.append(f'<li class="bo-film t{k % 2}{" short" if span < 10 else ""}" data-start="{m["start"]}" data-end="{m["end"]}" style="--col:{at}/span {span}">'
                         f'<span class="bo-film-pic" translate="no">{pic}</span><span class="bo-film-tx"><b translate="no" lang="en">{e(m["title"])}</b>{about}'
                         f'<span class="bo-film-when">{ico("calendar")}<span>{_d(m["start"])} – {_d(m["end"])}</span></span></span></li>')
        lanes.append(f'<div class="bo-lane"><img class="bo-ch" src="offers/pages/box-office-{n}.webp" alt="beIN {e(ch)}" width="250" height="50" loading="lazy">'
                     f'<ul class="bo-films">{"".join(films)}</ul></div>')
    return (f'<div class="bo-sched" id="schedule" style="--days:{days}"><div class="bo-head"><h3 class="op-h3" style="margin:0"><i>{ico("calendar")}</i>Coming up on BOX OFFICE</h3>'
            f'<span class="bo-upd">{_d(first.isoformat())} – {_d(last.isoformat())}</span></div>'
            f'<div class="bo-board"><div class="bo-weeks" aria-hidden="true">{weeks}</div>{"".join(lanes)}</div></div><!--/bo-sched-->')

def planned(now):
    """Upcoming cards from tools/data/boxoffice-planned.json, kept only while they are later than what CNE's own page lists."""
    f = ROOT / 'tools' / 'data' / 'boxoffice-planned.json'
    last = max(m['start'] for m in now)
    return [dict(m, status='planned') for m in json.loads(f.read_text(encoding='utf-8'))['movies'] if m['start'] > last] if f.exists() else []

def movies():
    now = [m for m in BO['movies'] if m['status'] == 'now']
    if not now: return ''
    coming = planned(now); cards = []
    for m in now + coming:
        start = datetime.date.fromisoformat(m['start']); end = start + datetime.timedelta(days=6)
        meta = ' · '.join(x for x in [', '.join(m.get('genres', [])), m.get('rating', ''), m.get('duration', '')] if x)
        logo = 'offers/pages/box-office-1.webp' if m['channel'].endswith('1') else 'offers/pages/box-office-2.webp'
        wa = 'https://wa.me/' + WA + '?text=' + urllib.parse.quote(f'Hello CNE, I would like to order "{m["title"]}" on beIN {m["channel"]}. My smartcard number is: ')
        by = f'<li><span>Created by</span><bdi translate="no" lang="en">{e(", ".join(m["creators"]))}</bdi></li>' if m.get('creators') else ''
        badge = '<span class="bo-now">Showing now</span>' if m['status'] == 'now' else '<span class="bo-now off">Coming soon</span>'
        credits = by + (f'<li><span>Director</span><bdi translate="no" lang="en">{e(m["director"])}</bdi></li>' if m.get('director') else '') + (f'<li><span>Starring</span><bdi translate="no" lang="en">{e(", ".join(m["stars"]))}</bdi></li>' if m.get('stars') else '')
        cards.append(
            f'<article class="bo-movie" data-start="{m["start"]}" data-end="{end.isoformat()}">'
            f'<figure class="bo-poster" translate="no"><img src="{m["poster"]}" alt="{e(m["title"])} poster" width="600" height="886" loading="lazy" decoding="async"></figure>'
            f'<div class="bo-info"><div class="bo-top"><img class="bo-ch" src="{logo}" alt="beIN {e(m["channel"])}" width="250" height="50" loading="lazy">{badge}</div>'
            f'<h3 translate="no" lang="en">{e(m["title"])}</h3><p class="bo-meta" translate="no" lang="en">{e(meta)}</p><p class="bo-about" translate="no" lang="en">{e(m.get("about", ""))}</p>'
            f'<ul class="bo-credits">{credits}</ul>'
            f'<p class="bo-dates">{ico("calendar")}<span>{_d(m["start"])} – {_d(end.isoformat())} {end.year}</span><span>· 222 EGP</span></p>'
            f'<div class="op-cta">{btn("Order on 16162", "tel:16162", "red", "phone")}{btn("Order on WhatsApp", wa, "line", "chat")}</div></div></article>')
    soon = sorted({m['start'] for m in BO['movies'] if m['status'] == 'soon'})
    nxt = (f'<p class="bo-next">{ico("clock")}<span>New movies start on <b>Thursday {_d(soon[0])}</b> — the titles are announced on the day.</span></p>' if soon else '')
    upd = datetime.date.fromisoformat(BO['updated'])
    nxt = schedule() or nxt
    return (f'<div class="bo-list" id="movies"><div class="bo-head"><h3 class="op-h3" style="margin:0"><i>{ico("film")}</i>{"This month on BOX OFFICE" if coming else "Showing now on BOX OFFICE"}</h3>'
            f'<span class="bo-upd">Movie list as of {upd.day} {upd:%B %Y}</span></div>'
            f'<div class="bo-grid">{"".join(cards)}</div>{nxt}'
            f'<p class="bo-stale" id="boStale" hidden>{ico("info")}<span>This week’s movies may have changed. Call 16162 or message us on WhatsApp for the current titles.</span></p></div>')

BO_TERMS = [('card', 'Pay at CNE branches, distributors, by credit card, or by bank transfer (AAIB · CIB).'),
            ('gift', 'Monthly free movie vouchers expire at the end of your subscription billing month.'),
            ('clock', 'A movie stays available until the end of the next day — except Wednesday orders, which end the same day because the movies change on Thursday.'),
            ('chat', 'You can also activate a movie on WhatsApp at 01050555150 or through CNE’s social media pages.')]

def box_office():
    t = ''.join(f'<div class="sv-term"><span class="op-ico">{ico(i)}</span><p>{e(x)}</p></div>' for i, x in BO_TERMS)
    return section(f'<div class="sv-band ab-anchor" id="box-office"><div><span class="eyebrow">{NUM["box-office"]} · beIN BOX OFFICE</span>'
        '<h2>The latest movies, <span>at home.</span></h2>'
        '<p>Two BOX OFFICE channels with a new movie on each every week. Order a movie through customer service on 16162 or on WhatsApp, and pay at branches, distributors, by card or bank transfer.</p>'
        '<div class="op-cta">' + btn('How it works', 'offer-box-office.html', 'red', 'arrow') + btn('This week’s movies', '#movies', 'line', 'film') + '</div></div>'
        '<div class="sv-band-stats"><div><b>222</b><span>EGP per movie</span></div><div><b>2</b><span>BOX OFFICE channels</span></div><div><b>Thu</b><span>New movies every week</span></div></div></div>'
        + movies()
        + '<h3 class="op-h3"><i>' + ico('info') + '</i>Good to know</h3>'
        + f'<div class="sv-terms" style="margin-top:0">{t}</div>')

BO_JS = """<script>
(function(){ /* set each movie's badge from its dates, and flag the list once every movie is over (Cairo date) */
  var d = new Intl.DateTimeFormat('en-CA', {timeZone:'Africa/Cairo'}).format(new Date());
  var c = [].slice.call(document.querySelectorAll('.bo-movie')), old = c.length && c.every(function(m){ return d > m.dataset.end; });
  c.forEach(function(m){
    var n = m.querySelector('.bo-now'), on = d >= m.dataset.start && d <= m.dataset.end;
    n.textContent = on ? 'Showing now' : d < m.dataset.start ? 'Coming soon' : 'Last shown';
    n.classList.toggle('off', !on);
  });
  var f = [].slice.call(document.querySelectorAll('.bo-film')), sc = document.getElementById('schedule');
  f.forEach(function(u){ if(d > u.dataset.end) u.classList.add('past'); else if(d >= u.dataset.start) u.classList.add('on'); });
  if(sc && f.every(function(u){ return d > u.dataset.end; })) sc.hidden = true;
  if(old) document.getElementById('boStale').hidden = false;
})();
</script>"""

def showrooms():
    rooms = [('Maadi Branch', '3, 262 Street, Gazayer Square, Maadi, Cairo', 'https://maps.app.goo.gl/EHrkRTnviYzFE7o86'),
             ('Mohandessin Branch', '1 Gamet El Dowl El Arabia, Mohandessin, Giza', 'https://maps.app.goo.gl/Nwf6AxfnaMzprsrD6')]
    r = ''.join(f'<article class="sv-room"><span class="lbl">CNE showroom</span><h3>{e(n)}</h3><ul>'
                f'<li>{ico("pin")}<span>{e(a)}</span></li><li>{ico("clock")}<span>Daily from 9:00 AM to 9:00 PM</span></li>'
                f'<li>{ico("mail")}<a href="mailto:info@cne-eg.com">info@cne-eg.com</a></li><li>{ico("phone")}<a href="tel:16162">16162</a></li></ul>'
                f'<div class="acts">{btn("Get directions", m, "red", "pin")}</div></article>' for n, a, m in rooms)
    dealers = ('<div class="sv-dealers"><div><h3>Authorized beIN and OSN dealers</h3>'
               '<p>Subscribe, renew and get your receiver at authorized dealers across 24 governorates — from Cairo and Alexandria to Aswan and the Red Sea.</p></div>'
               '<div class="op-cta">' + btn('beIN dealers', OLD + '/dealers/bein.aspx', 'line', 'list') + btn('OSN dealers', OLD + '/dealers/osn.aspx', 'line', 'list')
               + f'<button class="op-btn red" type="button" data-open-locator>Find the nearest showroom {ico("pin")}</button></div></div>')
    return section('<div class="ab-anchor" id="showrooms">' + head('showrooms', 'Showrooms & dealers', 'Help,', 'Visit a CNE showroom for instant activation, payments, receivers and support.', 'near you.')
        + f'<div class="sv-rooms">{r}</div>{dealers}</div>')

def tuning():
    decs = ''.join(f'<article class="sv-dec"><img src="services/decoder-{s}.webp" alt="{e(n)} receiver" width="480" height="300" loading="lazy">'
                   f'<div class="body"><h3>{e(n)}</h3><details><summary>Tuning steps {ico("arrow")}</summary><ol>{"".join(f"<li><span>{x}</span></li>" for x in steps)}</ol>'
                   f'<p class="note">Choose the satellite your dish points to: Nilesat or Es’hailsat.</p></details>'
                   f'<a class="op-link" href="{e(OLD + m)}" target="_blank" rel="noopener">User manual (PDF) {ico("download")}</a></div></article>'
                   for n, s, m, steps in DECODERS)
    tabs, panels = '', ''
    for k, (sat, rows) in enumerate(FREQ.items()):
        sid = 'freq-' + ('nilesat' if k == 0 else 'eshailsat')
        tabs += f'<button type="button" role="tab" id="t-{sid}" aria-controls="{sid}" aria-selected="{"true" if k == 0 else "false"}">{e(sat)}</button>'
        body = ''.join(f'<tr><td>{f}</td><td>{p}</td><td>27500</td><td>{fec}</td><td>DVB-S2 · 8PSK</td><td class="ch">{e(ch)}</td></tr>' for f, p, fec, ch in rows)
        panels += (f'<div class="sv-freq" id="{sid}" role="tabpanel" aria-labelledby="t-{sid}"{"" if k == 0 else " hidden"}><div class="op-table-wrap"><table class="op-table">'
                   f'<thead><tr><th>Frequency (MHz)</th><th>Polarization</th><th>Symbol rate</th><th>FEC</th><th>Transmission</th><th class="ch">Channels</th></tr></thead>'
                   f'<tbody>{body}</tbody></table></div></div>')
    return section('<div class="ab-anchor" id="tuning">' + head('tuning', 'Decoders & tuning', 'Set up your', 'Find your receiver for step-by-step tuning and its user manual, then use the frequency table if you need to add channels manually.', 'receiver.')
        + f'<div class="sv-decoders">{decs}</div>'
        + '<h3 class="op-h3"><i>' + ico('tv') + '</i>beIN frequencies</h3>'
        + f'<div class="sv-tabs" role="tablist" aria-label="Satellite">{tabs}</div>{panels}'
        + '<div style="margin-top:18px">' + note('Still no signal?', ' Call 16162 or message us on <a href="https://wa.me/' + WA + '" target="_blank" rel="noopener">WhatsApp</a> and our team will walk you through it.', 'phone') + '</div>', alt=True)

def business():
    types = [('briefcase', 'Offices, retail & small business'), ('star', 'Hotels & hospitals'), ('coffee', 'Cafés & restaurants'),
             ('store', 'Central buildings & compounds'), ('users', 'Other businesses')]
    t = ''.join(f'<div><span class="op-ico">{ico(i)}</span>{e(s)}</div>' for i, s in types)
    return section('<div class="ab-split flip ab-anchor" id="business"><div>' + head('business', 'CNE Business', 'TV for your', 'Show beIN and OSN legally at your venue or company. Tell us about your business and we’ll contact you within 48 hours with a quotation.', 'business.')
        + f'<div class="sv-types">{t}</div>'
        + '<div class="op-cta">' + btn('Request a quotation', OLD + '/business/', 'red', 'arrow') + btn('See beIN venues', 'offer-bein-in-cafes.html', 'line', 'coffee') + '</div>'
        + '<div class="op-logos" style="margin-top:22px"><img src="partners/bein-sports.svg" alt="beIN SPORTS" width="140" height="56"><img src="partners/osn.svg" alt="OSN" width="100" height="56"></div></div>'
        + '<figure class="ab-media"><img src="services/business-cafe.webp" alt="Friends cheering at a football match on a big screen in a Cairo café" width="1200" height="900" loading="lazy"></figure></div>')

def help_strip():
    items = [card('info', 'FAQs', 'Quick answers about subscriptions, payments and tuning.', 'faq.html', 'Read FAQs'),
             card('phone', 'beIN hotline', 'Customer service for beIN subscribers.', 'tel:16162', 'Call', big='16162'),
             card('phone', 'OSN hotline', 'Customer service for OSN subscribers.', 'tel:0238276666', 'Call', big='02 3827 6666'),
             card('mobile', 'CNE app', 'Renew and manage your subscription on <a href="https://play.google.com/store/apps/details?id=com.cablenetworkegypt" target="_blank" rel="noopener">Android</a> or <a href="https://apps.apple.com/us/app/cne/id1474524957" target="_blank" rel="noopener">iOS</a>.')]
    return section(sec_head('Need a hand?', 'We’re here', 'Talk to us the way that suits you.', 'to help.') + f'<div class="sv-help">{"".join(items)}</div>', alt=True)

JS = '''<script>
(function(){
  document.querySelectorAll('.sv-tabs').forEach(function(tl){
    var tabs=[].slice.call(tl.querySelectorAll('[role=tab]'));
    tabs.forEach(function(t){t.addEventListener('click',function(){
      tabs.forEach(function(o){var on=o===t;o.setAttribute('aria-selected',on);document.getElementById(o.getAttribute('aria-controls')).hidden=!on;});});});
  });
  document.addEventListener('click',function(ev){
    var b=ev.target.closest('[data-open-locator]'); if(!b) return;
    var f=document.querySelector('.lf-fab'); if(f) f.click(); else location.href='find-us.html';
  });
})();
</script>'''

def build():
    head_html, foot = shell(['offer.css', 'about.css', 'services.css'])
    head_html = set_meta(head_html, 'Services — Cable Network Egypt',
                         'CNE services: subscribe and renew, beIN CONNECT, beIN BOX OFFICE, showrooms and dealers, decoder tuning and frequencies, and CNE Business for venues.')
    body = hero() + subscribe() + connect() + box_office() + showrooms() + tuning() + business() + help_strip()
    foot = foot.replace('</body>', JS + '\n' + BO_JS + '\n</body>', 1)
    return head_html + '<main id="top">\n' + body + '\n</main>' + foot

if __name__ == '__main__':
    (ROOT / 'services.html').write_text(build(), encoding='utf-8')
    print('wrote services.html')
