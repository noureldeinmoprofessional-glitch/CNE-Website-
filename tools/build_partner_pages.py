#!/usr/bin/env python3
"""Build partner-bein.html and partner-osn.html (nav: Our Partners).
Content from cne-eg.com/partners/bein/ and /partners/osn/. Run from the repo root."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from build_offer_pages import ROOT, OLD, WA, ico, e, btn, sec_head, section, card, shell, set_meta

def hero(crumb, eyebrow, title, red, lead, img, alt, badge_ico, badge_b, badge_s, logo, logo_alt, cta):
    return (f'<section class="ab-hero"><div class="wrap">'
            f'<nav class="op-crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span>/</span><span>Our Partners</span><span>/</span><b aria-current="page">{e(crumb)}</b></nav>'
            f'<div class="ab-hero-grid"><div><img class="pt-logo" src="{logo}" alt="{e(logo_alt)}" width="160" height="46"><span class="eyebrow">{e(eyebrow)}</span>'
            f'<h1 class="ab-title">{e(title)} <span>{e(red)}</span></h1><p class="ab-lead">{e(lead)}</p>'
            f'<div class="op-cta">{cta}</div></div>'
            f'<figure class="ab-visual"><img src="{img}" alt="{e(alt)}" width="1800" height="1012" fetchpriority="high">'
            f'<div class="ab-badge"><i>{ico(badge_ico)}</i><span><b>{e(badge_b)}</b><small>{e(badge_s)}</small></span></div></figure></div></div></section>')

def pkg(name, desc, price, unit, details, color='', ar='', img='', tag='', subscribe='offer-order-online.html', kicker='Monthly package'):
    style = f' style="--pk:{color}"' if color else ''
    t = f'<span class="tag">{e(tag)}</span>' if tag else ''
    head = f'<img src="{img}" alt="" width="1400" height="1050" loading="lazy">' + (f'<div class="top"><small>{e(kicker)}</small><h3>{e(name)}</h3>{f"<span class=ar lang=ar>{ar}</span>" if ar else ""}</div>' if color else '')
    title = '' if color else f'<h3>{e(name)}</h3>'
    pr = f'<b>{e(price)}</b><span>{e(unit)}</span>' if price != 'FREE' else f'<b>Free</b><span>with your subscription</span>'
    return (f'<article class="pt-pkg"{style}>{t}{head}<div class="body">{title}<p>{e(desc)}</p>'
            f'<div class="price">{pr}</div><div class="acts">{btn("Subscribe", subscribe, "red", "cart")}{btn("Details", details, "line", "arrow")}</div></div></article>')

def contact(phone, phone_tel, mail, label):
    return section(sec_head(label + ' contact center', 'We’re here', 'Questions about your subscription, packages or channels? Talk to us.', 'to help.')
        + '<div class="pt-contact">'
        + card('phone', 'Phone', 'Call our customer service team.', 'tel:' + phone_tel, 'Call', big=phone)
        + card('mail', 'Email', 'Write to us any time.', 'mailto:' + mail, 'Send an email', big=mail)
        + card('chat', 'WhatsApp', 'Message us on WhatsApp.', 'https://wa.me/' + WA, 'Open WhatsApp', big='+20 105 055 5150')
        + '</div>', alt=True)

def other(logo, alt, title, text, href):
    return section(f'<div class="pt-other"><img src="{logo}" alt="{e(alt)}" width="140" height="48"><div><span class="eyebrow">Our other partner</span><h3>{e(title)}</h3><p>{e(text)}</p></div>'
                   + btn('Explore', href, 'line', 'arrow') + '</div>')

def page(fname, title, desc, body):
    head, foot = shell(['offer.css', 'about.css', 'partners.css'])
    head = set_meta(head, title, desc)
    (ROOT / fname).write_text(head + '<main id="top">\n' + body + '\n</main>' + foot, encoding='utf-8')
    print('wrote', fname)

# ---------------- beIN ----------------
B = OLD + '/partners/bein/'
SPORTS = ['FIFA World Cup', 'UEFA Champions League', 'La Liga', 'Premier League', 'Ligue 1', 'Africa Cup of Nations', 'AFC Champions League', 'AFC Asian Cup',
          'French Open', 'US Open', 'NBA', 'MotoGP', 'Dakar Rally', 'NASCAR', 'Tour de France', 'Six Nations', 'Handball', 'Gymnastics']
def bein():
    body = hero('beIN', 'beIN MEDIA GROUP', 'The biggest sport,', 'live at home.',
                'beIN MEDIA GROUP is a leading global network, broadcasting in 24 countries across the Middle East and North Africa, and in France, the USA, Canada, Indonesia, the Philippines, Hong Kong, Taiwan and Australia. CNE is its exclusive distributor in Egypt.',
                'partners/pages/bein-hero.webp', 'Friends cheering at a football match on a big TV at home', 'globe', '24 countries', 'beIN across the Middle East & North Africa',
                'partners/bein-sports.svg', 'beIN SPORTS', btn('Subscribe to beIN', 'offer-order-online.html', 'red', 'cart') + btn('See packages', '#packages', 'line', 'list'))
    body += section(sec_head('About beIN', 'Sport, movies and', 'One platform for every kind of viewer, delivered with state-of-the-art technology.', 'entertainment.')
        + '<div class="pt-points">'
        + card('trophy', 'Exclusive sport', 'Exclusive access to the biggest competitions — from the FIFA World Cup and UEFA Champions League to Europe’s top football leagues.')
        + card('film', 'Complete entertainment', 'Blockbuster movies from around the world, plus local and global entertainment for the whole family.')
        + card('tv', 'Best-in-class delivery', 'Every event delivered through state-of-the-art technology, including 4K Ultra HD on the ULTIMATE package.')
        + '</div><h3 class="op-h3"><i>' + ico('star') + '</i>On beIN</h3>'
        + '<div class="pt-sports">' + ''.join(f'<span>{e(s)}</span>' for s in SPORTS) + '<span>and many more</span></div>')
    pk = ''.join([
        pkg('ULTIMATE', 'The ultimate beIN experience: outstanding, exclusive content in 4K Ultra HD — every sport you could imagine, from the EURO to the World Cup, combined with entertainment for the whole family.', '830', 'EGP / month', 'package-bein-ultimate.html', '#0d3b78', 'باقة قمّة', img='partners/packages/bein-ultimate.webp', tag='4K'),
        pkg('PREMIUM', 'The biggest sports, leagues and competitions, including the UEFA Champions League and English Premier League, plus the latest entertainment for the family.', '445', 'EGP / month', 'package-bein-premium.html', '#c4553a', 'باقة تميُّز', img='partners/packages/bein-premium.webp'),
        pkg('TOGETHER', 'Movies, series and family content, plus diverse sport like tennis, the Olympics, cricket and much more — everything the family needs, together.', '215', 'EGP / month', 'package-bein-together.html', '#c98d06', 'باقة سوا', img='partners/packages/bein-together.webp'),
        pkg('BASIC', '20 channels packed with sports, family shows and factual content, plus exclusive access to Jeem TV and Baraem for the kids.', 'FREE', '', 'package-bein-basic.html', '#d9786a', 'باقة بداية', img='partners/packages/bein-basic.webp')])
    ev = ''.join([
        pkg('TotalEnergies CAF Africa Cup of Nations PAMOJA 2027', 'Comprehensive coverage of every tournament match, live on beIN SPORTS from June 19 to July 17, 2027.', '1,500', 'EGP / event', 'offer-afcon-2027.html', img='partners/packages/bein-afcon-2027.webp', tag='Event'),
        pkg('AFC Asian Cup Saudi Arabia 2027', 'Be the first to watch every match of the AFC Asian Cup 2027 in Saudi Arabia, live and exclusive in superior quality, with full coverage and expert analysis studios.', '1,500', 'EGP / event', 'package-bein-afc-asian-cup-2027.html', img='partners/packages/bein-afc-asian-cup-2027.webp', tag='Event')])
    body += section('<div id="packages" class="ab-anchor">' + sec_head('beIN packages', 'Choose your', 'Monthly packages for every home. Prices are per month.', 'package.')
        + f'<div class="pt-pkgs">{pk}</div>'
        + '<h3 class="op-h3"><i>' + ico('calendar') + '</i>Event packages</h3>'
        + f'<div class="pt-pkgs three">{ev}</div>'
        + '<div class="op-cta" style="margin-top:22px">' + btn('Pay in installments with valU', 'offer-valu.html', 'line', 'card') + btn('Renewal options', 'offer-bein-subscription.html', 'line', 'refresh') + '</div></div>', alt=True)
    body += contact('16162', '16162', 'beINs@cne.com.eg', 'beIN')
    body += other('partners/osn.svg', 'OSN', 'OSN', 'The widest choice of English and Arabic TV entertainment, with over 150 channels.', 'partner-osn.html')
    page('partner-bein.html', 'beIN — Our Partners — Cable Network Egypt',
         'beIN MEDIA GROUP with CNE: exclusive sport and entertainment, beIN ULTIMATE, PREMIUM, TOGETHER and BASIC packages, event packages and the beIN contact center.', body)

# ---------------- OSN ----------------
O = OLD + '/partners/osn/'
def osn():
    body = hero('OSN', 'OSN', 'TV the way it was', 'meant to be watched.',
                'Watching TV is an amazing experience: a window to imagination, dreams and adventure — tears and joy, frights and surprises, love and laughter. At OSN, we believe you deserve to enjoy it in all its glory.',
                'partners/pages/osn-hero.webp', 'A family watching a movie together on a big TV at home', 'tv', '150+ channels', 'English & Arabic entertainment',
                'partners/osn.svg', 'OSN', btn('Subscribe to OSN', 'offer-order-online.html', 'red', 'cart') + btn('See packages', '#packages', 'line', 'list'))
    body += section(sec_head('Why OSN', 'The best TV', 'There isn’t a single thing about TV that OSN isn’t the best at — through constant innovation and a deep understanding of what you want from your TV time.', 'experience.')
        + '<div class="pt-points two">'
        + card('tv', 'The widest choice', 'The best English and Arabic TV entertainment from the biggest names in the business — if you want to watch it, it’s on one of our 150+ channels.')
        + card('star', 'First and exclusive', 'The latest movies and series first, before any other platform — and most of them are exclusive to OSN, available nowhere else.')
        + card('users', 'Made for families', 'Something for everyone at home: movies and series, kids’ programmes, factual shows and much more.')
        + card('clock', 'You’re in control', 'Your series wait for you and your movies are there when you want them, with OSN On Demand, OSN Play and Series Link.')
        + '</div>')
    pk = ''.join([
        pkg('EL-KUL', 'From action to factual: the latest cinema releases, exclusive Hollywood blockbusters, series and OSN Originals — and watch anything, anywhere with the OSN+ streaming app.', '840', 'EGP / month', 'package-osn-el-kul.html', img='partners/packages/osn-el-kul.webp', tag='Premium'),
        pkg('Alfa Package', '8 premium Arabic channels that entertain the varying tastes of every member of the Arabic family.', '157.32', 'EGP / month', 'package-osn-alfa.html', img='partners/packages/osn-alfa.webp'),
        pkg('OSN Pinoy Plus Extra', 'Up to 12 Filipino channels: the heart-pumping adrenaline of PBA LIVE, plus content from TFC, GMA, Kapatid TV5 and much more.', '451.27', 'EGP / month', 'package-osn-pinoy.html', img='partners/packages/osn-pinoy.webp')])
    body += section('<div id="packages" class="ab-anchor">' + sec_head('OSN packages', 'Bring home', 'Try the ultimate TV experience for yourself — you and your family deserve nothing less. Prices are per month.', 'OSN.')
        + f'<div class="pt-pkgs three">{pk}</div></div>', alt=True)
    body += contact('02 3827 6666', '0238276666', 'info@cne-eg.com', 'OSN')
    body += other('partners/bein-sports.svg', 'beIN SPORTS', 'beIN', 'Exclusive sport and entertainment, from the FIFA World Cup to the Premier League.', 'partner-bein.html')
    page('partner-osn.html', 'OSN — Our Partners — Cable Network Egypt',
         'OSN with CNE: 150+ English and Arabic channels, the latest movies and series first, EL-KUL, Alfa and Pinoy packages, and the OSN contact center.', body)

if __name__ == '__main__':
    bein(); osn()
