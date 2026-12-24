#!/usr/bin/env python3
"""Build the beIN / OSN package detail pages (package-*.html).
Content from cne-eg.com/partners/<bein|osn>/<package>/; channel line-ups in tools/data/package_channels.json.
Run from the repo root:  python3 tools/build_package_pages.py"""
import sys, json, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from build_offer_pages import ROOT, OLD, WA, ico, e, btn, sec_head, section, card, shell, set_meta

CH = json.loads((ROOT / 'tools/data/package_channels.json').read_text(encoding='utf-8'))
PLUS = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><path d="M12 5v14M5 12h14"/></svg>'

BEIN_TERMS = ['beIN has the right to change or modify its channels at any point during the subscription period.',
              'The beIN decoder, smartcard and subscription are for use in Egypt only.',
              'Package prices don’t include the decoder: the <b>beIN 4K Box costs 5,340 EGP</b> plus the smartcard.',
              'Credit card standing orders accept credit cards only, not debit cards. Send credit card forms to <a href="mailto:mceops@cne.com.eg">mceops@cne.com.eg</a>.',
              'The customer ID and credit card must be in the same name; otherwise the card holder signs the <a href="' + OLD + '/uploads/pdf/Multi-Credit-Card-Attestation.jpg" target="_blank" rel="noopener">Multi Credit Card Attestation form</a>.',
              'All listed package prices exclude Value Added Tax (VAT).']
OSN_TERMS = ['All credit card contracts auto-renew for the same contract period.',
             'Cancellation of the EL-KUL package is possible after 6 months.',
             'Monthly credit card contracts can’t be cancelled within the first year.',
             'A fee of <b>870 EGP</b> applies if you request cancellation within the first year.']

BEIN_FAQ = [
 ('How do I contact beIN customer support?', 'You can reach us through:<ul><li>Our call center <b>16162</b>, open 24/7.</li><li>Website and Facebook messages, every day from 8 AM to 12 AM.</li><li>Email <a href="mailto:beins@cne.com.eg">beins@cne.com.eg</a> — include your smartcard number.</li></ul>'),
 ('How do I subscribe to beIN?', 'Order online <a href="offer-order-online.html">here</a>, or visit a <a href="services.html#showrooms">CNE showroom</a> or an <a href="' + OLD + '/dealers/bein.aspx" target="_blank" rel="noopener">authorized dealer</a>. Each customer can buy up to 3 subscriptions.'),
 ('Which payment methods are available?', 'You can renew:<ul><li>On the <a href="https://sbs.cne-eg.com/login.aspx" target="_blank" rel="noopener">CNE website</a>.</li><li>In the CNE app for <a href="https://play.google.com/store/apps/details?id=com.cablenetworkegypt" target="_blank" rel="noopener">Android</a> or <a href="https://apps.apple.com/us/app/cne/id1474524957" target="_blank" rel="noopener">iPhone</a>.</li><li>At our main branches (cash or credit card).</li><li>At Fawry, Aman, Bee or Momken outlets (cash).</li><li>At dealer branches (cash).</li><li>By transfer to CIB account <b>100015679028</b> or AAIB account <b>1024665710020225</b>.</li></ul>'),
 ('Where can I find CNE showrooms and authorized dealers?', 'See our <a href="services.html#showrooms">showrooms</a> and the list of <a href="' + OLD + '/dealers/bein.aspx" target="_blank" rel="noopener">authorized dealers</a>.'),
 ('Why should I register my smartcard on the website?', 'Registering lets you manage your subscription, send reauthorization signals, order BOX OFFICE movies and subscribe to special events. <a href="https://sbs.cne-eg.com/register.aspx" target="_blank" rel="noopener">Register your smartcard</a>.'),
 ('Can I use a beIN decoder bought outside Egypt?', 'No. The decoder and the subscription must both be bought in Egypt.'),
 ('How do I find the CSSN in the decoder menu?', 'It depends on your decoder. Find your receiver and its user manual in <a href="services.html#tuning">Decoders &amp; tuning</a>.'),
 ('Which sports events are broadcast?', 'See the <a href="https://www.bein.net/en/tv-guide/" target="_blank" rel="noopener">beIN TV guide</a>.'),
 ('Is beIN CONNECT available with my package?', 'beIN CONNECT is available with the ULTIMATE, PREMIUM and TOGETHER packages. <a href="services.html#connect">Learn more and register</a>.'),
 ('What do I get with beIN CONNECT?', 'Live sport and entertainment channels, plus on-demand movies and series — all according to your satellite subscription.'),
 ('What is beIN BOX OFFICE?', 'Pay-per-view rental channels: each premium movie is shown for 7 days. Order by calling 16162, through website chat, Facebook messages or the CNE app. <a href="offer-box-office.html">How BOX OFFICE works</a>.'),
 ('How much is a BOX OFFICE movie?', 'After you use your free monthly vouchers, each BOX OFFICE movie costs <b>222 EGP</b>.')]
OSN_FAQ = [
 ('How do I subscribe to OSN?', 'Call customer service on <b>02 3827 6666</b>, visit a <a href="services.html#showrooms">CNE showroom</a> or an <a href="' + OLD + '/dealers/osn.aspx" target="_blank" rel="noopener">authorized dealer</a>, or <a href="' + OLD + '/contact-us/Default.aspx" target="_blank" rel="noopener">send us your name and number</a> and we’ll call you.'),
 ('Which payment methods are available?', '<ul><li><b>Credit card, monthly:</b> with a 1-year contract, charged monthly; it auto-renews and can’t be cancelled in the first year.</li><li><b>Credit card, one payment:</b> a 1-year or 6-month contract charged at once.</li><li><b>Cash:</b> a 1-year or 6-month contract paid in cash.</li></ul>The 6-month contract is available for all packages except Alfa.'),
 ('Where can I find CNE showrooms and authorized dealers?', 'See our <a href="services.html#showrooms">showrooms</a> and the list of <a href="' + OLD + '/dealers/osn.aspx" target="_blank" rel="noopener">authorized dealers</a>.'),
 ('Why did the channel line-up change?', 'To make the content more relevant to customers, move towards a fully digital experience, and refresh the OSN brand with its new vision and look.'),
 ('Where is OSN Movies Disney?', 'OSN Movies Disney has become <b>OSN Family</b>: all your Disney favourites plus more movies, series and animation from Paramount, DreamWorks and other big studios.'),
 ('Am I losing any content?', 'No. The change to OSN Family doesn’t affect any other channel or content you subscribe to, and there’s no extra cost.'),
 ('Why should I connect my OSN box to the internet?', 'It unlocks OSN OnDemand: thousands of movies, series, box sets, documentaries, kids’ and Arabic shows to watch in your own time, plus the latest cinema releases.'),
 ('Why do I pay the same when there are fewer channels?', 'Fewer channels doesn’t mean less content. Titles move to other channels or to the OSN OnDemand library, so your favourites stay available.')]

# name, slug(old), file, partner, kicker, color, arabic, price, unit, vat note, channels, desc, chips, included(kv), terms, extra
PKGS = [
 dict(key='ultimate-package', file='package-bein-ultimate.html', p='bein', name='ULTIMATE', ar='باقة قمّة', color='#0d3b78', price='830', unit='EGP / month', vat='Excl. VAT · 12-month contract', n=82,
      desc='The ultimate beIN experience of outstanding and exclusive content in 4K Ultra HD. Every sport you could imagine, from the EURO to the World Cup, combined with all the entertainment you and your family need.',
      chips=[('tv', '4K Ultra HD'), ('mobile', 'beIN CONNECT · 2 devices'), ('film', '5 BOX OFFICE movies / month'), ('trophy', 'Every beIN SPORTS channel')],
      terms=['Subscription prices are monthly and exclude VAT.', 'The contract is annual: <b>12 consecutive months</b>.', 'Available box: <b>beIN 4K Box</b> for 5,340 EGP (VAT inclusive).',
             'Includes <b>free beIN CONNECT for 2 devices</b>.', 'Includes <b>5 free BOX OFFICE movies</b> every month.', 'This package can’t be downgraded during the annual contract.']),
 dict(key='premium-package', file='package-bein-premium.html', p='bein', name='PREMIUM', ar='باقة تميُّز', color='#c4553a', price='445', unit='EGP / month', vat='Excl. VAT · 12-month contract', n=75,
      desc='Be among the best: the biggest sports, leagues and competitions, including the UEFA Champions League and English Premier League, plus the latest entertainment — at home and on the go.',
      chips=[('trophy', 'Champions League & Premier League'), ('mobile', 'beIN CONNECT · 1 device'), ('film', '4 BOX OFFICE movies / month')],
      terms=['Subscription prices are monthly and exclude VAT.', 'The contract is annual: <b>12 consecutive months</b>.', 'Available box: <b>beIN 4K Box</b> for 5,340 EGP (VAT inclusive).',
             'Includes <b>free beIN CONNECT for 1 device</b>.', 'Includes <b>4 free BOX OFFICE movies</b> every month.', 'This package can’t be downgraded during the annual contract.']),
 dict(key='together-package', file='package-bein-together.html', p='bein', name='TOGETHER', ar='باقة سوا', color='#b98104', price='215', unit='EGP / month', vat='Excl. VAT · 12-month contract', n=52,
      desc='Take care of your family’s entertainment and your own: movies, series, family content and diverse sport like tennis, the Olympics, cricket and much more.',
      chips=[('users', 'Made for families'), ('mobile', 'beIN CONNECT · 1 device'), ('film', '2 BOX OFFICE movies / month')],
      terms=['Subscription prices are monthly and exclude VAT.', 'The contract is annual: <b>12 consecutive months</b>.', 'Available box: <b>beIN 4K Box</b> for 5,340 EGP (VAT inclusive).',
             'Includes <b>free beIN CONNECT for 1 device</b>.', 'Includes <b>2 free BOX OFFICE movies</b> every month.', 'Can be upgraded to the <a href="package-bein-premium.html">PREMIUM package</a>.']),
 dict(key='basic-package', file='package-bein-basic.html', p='bein', name='BASIC', ar='باقة بداية', color='#c9634f', price='Free', unit='for 12 months', vat='With a new box or reconnection', n=23,
      desc='Channels packed with sports, family shows and factual content — plus exclusive access to Jeem TV and Baraem for endless fun for the kids.',
      chips=[('gift', 'Free for 12 months'), ('users', 'Jeem & Baraem for kids'), ('refresh', 'Upgrade any time')],
      terms=['The BASIC package is <b>free of charge</b> and valid for <b>12 months</b>.', 'Available only with a new box activation, or for disconnected subscriptions with no amounts due.',
             'Can be upgraded at any time to <a href="package-bein-together.html">TOGETHER</a>, <a href="package-bein-premium.html">PREMIUM</a> or <a href="package-bein-ultimate.html">ULTIMATE</a>.', 'Available box: <b>beIN 4K Box</b>.']),
 dict(key='afc-asian-cup-saudi-arabia-2027', file='package-bein-afc-asian-cup-2027.html', p='bein', kicker='Event package', name='AFC Asian Cup', name2='Saudi Arabia 2027', color='#0f4f47', price='1,500', unit='EGP / event', vat='Active subscribers · excl. 14% VAT', price2=('1,700', 'EGP', 'New or disconnected (no debts)'), n=4,
      desc='The Asian summit lights up the Kingdom. Be the first to watch every match of the AFC Asian Cup 2027 in Saudi Arabia, exclusive and live in superior quality, with full coverage and expert analysis studios.',
      chips=[('calendar', '7 Jan – 5 Feb 2027'), ('tv', 'beIN SPORTS MAX 1–4'), ('trophy', 'Every match live')],
      terms=['The package runs from <b>7 January to 5 February 2027</b> and gives access to beIN SPORTS MAX 1, 2, 3 and 4 during the event.', 'Active subscribers pay <b>1,500 EGP</b>; new or disconnected subscribers with no previous debts pay <b>1,700 EGP</b>.',
             'All payments are in advance. Prices exclude 14% VAT.', 'New standalone subscriptions need the <b>beIN 4K Box</b>: 5,340 EGP including VAT.',
             'Pay by CIB bank transfer to account <b>100015679028</b> and send the receipt with your card number to <a href="mailto:beins@cne.com.eg">beins@cne.com.eg</a>.']),
 dict(key='el-kul-premium', file='package-osn-el-kul.html', p='osn', name='EL-KUL', color='#23264d', price='840', unit='EGP / month', vat='VAT included', n=46,
      desc='From action to factual, immerse yourself in new worlds: the latest cinema releases, exclusive Hollywood blockbusters, series and OSN Originals — and watch anything, anywhere with the OSN+ streaming app.',
      chips=[('film', 'Latest cinema releases'), ('mobile', 'OSN+ streaming app'), ('trophy', 'Sports channels included')],
      terms=['All prices include VAT.', 'Add-on: <b>Alfa package</b> for 90 EGP.', 'Add-on: <b>Multiroom</b> for 319 EGP.'], addons=[('Alfa package add-on', '90 EGP'), ('Multiroom', '319 EGP')]),
 dict(key='alfa-package', file='package-osn-alfa.html', p='osn', name='Alfa', color='#a3123a', price='157.32', unit='EGP / month', vat='VAT included', n=8,
      desc='Alfa brings 8 premium Arabic channels that entertain the varying tastes of every member of the Arabic family.',
      chips=[('tv', '8 premium Arabic channels'), ('users', 'For the whole family')],
      terms=['All prices include VAT.', 'Available box: <b>OSN HD Box</b>.', 'The 6-month contract isn’t available for Alfa.', 'Can be added to EL-KUL for 90 EGP.']),
 dict(key='osn-pinoy-plus-extra', file='package-osn-pinoy.html', p='osn', name='Pinoy Plus Extra', color='#1f5fbf', price='451.27', unit='EGP / month', vat='VAT included', n=45,
      desc='Up to 12 Filipino channels: the heart-pumping adrenaline of PBA LIVE, plus content from TFC, GMA, Kapatid TV5 and much more — alongside movies, kids and entertainment channels.',
      chips=[('tv', 'Filipino channels'), ('trophy', 'PBA LIVE'), ('users', 'Movies, kids & more')],
      terms=['All prices include VAT.', 'Available box: <b>OSN HD Box</b>.']),
]
IMG = {'ultimate-package': 'bein-ultimate', 'premium-package': 'bein-premium', 'together-package': 'bein-together', 'basic-package': 'bein-basic', 'afc-asian-cup-saudi-arabia-2027': 'bein-afc-asian-cup-2027', 'el-kul-premium': 'osn-el-kul', 'alfa-package': 'osn-alfa', 'osn-pinoy-plus-extra': 'osn-pinoy'}
ALT = {'ultimate-package':'Friends watching a football match on a big 4K TV at home','premium-package':'Friends celebrating a goal at home, with the match also on a tablet','together-package':'A multi-generation family laughing together in front of the TV','basic-package':'Two children watching cartoons while their mother smiles behind them','afc-asian-cup-saudi-arabia-2027':'Friends in green scarves watching a tense Asian Cup match at home','el-kul-premium':'A couple under a blanket watching an action blockbuster','alfa-package':'A family absorbed in an Arabic drama series, with tea on the table','osn-pinoy-plus-extra':'Friends high-fiving while watching a basketball game'}
for _p in PKGS: _p['img'] = 'partners/packages/' + IMG[_p['key']] + '.webp'
BY = {p['key']: p for p in PKGS}
PARTNER = {'bein': dict(label='beIN', page='partner-bein.html', logo='partners/bein-sports.svg', phone='16162', tel='16162', mail='beINs@cne.com.eg', faq=BEIN_FAQ, terms=BEIN_TERMS),
           'osn': dict(label='OSN', page='partner-osn.html', logo='partners/osn.svg', phone='02 3827 6666', tel='0238276666', mail='info@cne-eg.com', faq=OSN_FAQ, terms=OSN_TERMS)}

def channels_of(p):
    return CH[p['key']]

def hero(p):
    P = PARTNER[p["p"]]; cats = channels_of(p)
    kicker = p.get('kicker', P['label'] + ' monthly package')
    title = e(p['name']) + (f' <span>{e(p["name2"])}</span>' if p.get('name2') else ' <span>package.</span>')
    ar = f'<span class="pk-ar" lang="ar">{p["ar"]}</span>' if p.get('ar') else ''
    price = f'<div><b>{e(p["price"])}<small>{e(p["unit"])}</small></b><span>{e(p["vat"])}</span></div>'
    if p.get('price2'):
        a, u, s = p['price2']; price += f'<i class="sep"></i><div><b>{e(a)}<small>{e(u)}</small></b><span>{e(s)}</span></div>'
    chips = ''.join(f'<span>{ico(i)}{e(t)}</span>' for i, t in [('tv', f'{p["n"]} channels')] + p['chips'])
    sample = ''.join(f'<img src="partners/channels/{f}.webp" alt="{e(a)}" width="64" height="40" loading="lazy">' for a, f in [c for n, ch in cats for c in ch][:5])
    return (f'<section class="pk-hero"><div class="wrap">'
            f'<nav class="op-crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span>/</span><a href="{P["page"]}">{P["label"]}</a><span>/</span><b aria-current="page">{e(p["name"])}</b></nav>'
            f'<div class="pk-grid"><div><img class="pk-logo" src="{P["logo"]}" alt="{P["label"]}" width="140" height="40"><span class="eyebrow">{e(kicker)}</span>'
            f'<h1 class="pk-title">{title}</h1>{ar}<p class="pk-lead">{e(p["desc"])}</p>'
            f'<div class="pk-price">{price}</div><div class="pk-chips">{chips}</div>'
            f'<div class="op-cta">{btn("Subscribe now", "offer-order-online.html", "red", "cart")}{btn("Call " + P["phone"], "tel:" + P["tel"], "line", "phone")}</div></div>'
            f'<figure class="pk-visual"><img src="{p["img"]}" alt="{e(ALT[p["key"]])}" width="1400" height="1050" fetchpriority="high">'
            f'<figcaption class="pk-card"><small>{e(P["label"])} · {e(p["name"])}</small><div class="n"><b>{p["n"]}</b><span>channels</span></div>'
            f'<div class="logos">{sample}</div></figcaption></figure></div></div></section>')

def jump(p):
    items = [('channels', 'Channels'), ('compare', 'Compare'), ('terms', 'Terms'), ('faq', 'FAQ'), ('more', 'Other packages')]
    if p.get('kicker'): items = [i for i in items if i[0] != 'compare']
    return '<nav class="pk-jump" aria-label="On this page"><div class="wrap">' + ''.join(f'<a href="#{i}">{t}</a>' for i, t in items) + '</div></nav>'

def channels(p):
    cats = channels_of(p)
    filt = (f'<button type="button" aria-pressed="true" data-cat="all">All</button>'
            + ''.join(f'<button type="button" aria-pressed="false" data-cat="c{i}">{e(n)}<b>{len(ch)}</b></button>' for i, (n, ch) in enumerate(cats))) if len(cats) > 1 else ''
    groups = ''.join(f'<div class="pk-cat" data-cat="c{i}"><h3>{e(n)} <span>{len(ch)}</span></h3><div class="pk-chs">'
                     + ''.join(f'<div class="pk-ch"><img src="partners/channels/{f}.webp" alt="" width="88" height="52" loading="lazy"><span>{e(a)}</span></div>' for a, f in ch)
                     + '</div></div>' for i, (n, ch) in enumerate(cats))
    return section(f'<div class="pk-anchor" id="channels">' + sec_head('Package includes', 'Channels in', 'Browse the full line-up, or filter by category.', p['name'] + '.')
                   + f'<div class="pk-filter" role="group" aria-label="Filter channels">{filt}</div>{groups}</div>')

def compare(p):
    if p.get('kicker'): return ''
    if p['p'] == 'bein':
        keys = ['ultimate-package', 'premium-package', 'together-package', 'basic-package']
        rows = [('Price', lambda x: f'{x["price"]} {"EGP / mo" if x["price"] != "Free" else "· 12 months"}'),
                ('Channels', lambda x: str(x['n'])),
                ('4K Ultra HD', lambda x: '✓' if x['key'] == 'ultimate-package' else '—'),
                ('beIN CONNECT', lambda x: {'ultimate-package': '2 devices', 'premium-package': '1 device', 'together-package': '1 device'}.get(x['key'], '—')),
                ('Free BOX OFFICE movies', lambda x: {'ultimate-package': '5 / month', 'premium-package': '4 / month', 'together-package': '2 / month'}.get(x['key'], '—')),
                ('Champions League & Premier League', lambda x: '✓' if x['key'] in ('ultimate-package', 'premium-package') else '—'),
                ('Contract', lambda x: '12 months' if x['key'] != 'basic-package' else 'Free for 12 months')]
    else:
        keys = ['el-kul-premium', 'alfa-package', 'osn-pinoy-plus-extra']
        rows = [('Price', lambda x: f'{x["price"]} EGP / mo'), ('Channels', lambda x: str(x['n'])),
                ('Highlights', lambda x: {'el-kul-premium': 'Movies, series, sports, kids', 'alfa-package': 'Premium Arabic', 'osn-pinoy-plus-extra': 'Filipino channels & PBA'}[x['key']]),
                ('OSN+ streaming app', lambda x: '✓' if x['key'] == 'el-kul-premium' else '—'),
                ('6-month contract', lambda x: '—' if x['key'] == 'alfa-package' else '✓')]
    head = '<th></th>' + ''.join(f'<th class="{"is-cur" if k == p["key"] else ""}">' + (e(BY[k]['name']) if k == p['key'] else f'<a href="{BY[k]["file"]}">{e(BY[k]["name"])}</a>') + '</th>' for k in keys)
    body = ''
    for label, f in rows:
        cells = ''
        for k in keys:
            v = f(BY[k]); cls = ('is-cur ' if k == p['key'] else '') + ('y' if v == '✓' else 'no' if v == '—' else '')
            cells += f'<td class="{cls.strip()}">{e(v)}</td>'
        body += f'<tr><td class="ch">{e(label)}</td>{cells}</tr>'
    return section('<div class="pk-anchor pk-compare" id="compare">' + sec_head('Compare', 'Find the right', f'How {p["name"]} compares with the other {PARTNER[p["p"]]["label"]} packages.', 'package.')
                   + f'<div class="op-table-wrap"><table class="op-table"><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div></div>', alt=True)

def terms(p):
    P = PARTNER[p['p']]
    lst = lambda items: '<ul>' + ''.join(f'<li>{t}</li>' for t in items) + '</ul>'
    box1 = f'<div class="pk-box"><h3><i>{ico("list")}</i>Package terms</h3>{lst(p["terms"])}</div>'
    box2 = f'<div class="pk-box"><h3><i>{ico("shield")}</i>{P["label"]} terms &amp; conditions</h3>{lst(P["terms"])}</div>'
    if p['p'] == 'bein':
        dec = card('tv', 'beIN 4K Box', 'The receiver for beIN packages: 5,340 EGP including VAT, plus the smartcard. Find tuning steps, frequencies and the user manual.', 'services.html#tuning', 'Decoders & tuning')
    else:
        dec = ('<div class="pk-box"><h3><i>' + ico('tv') + '</i>OSN decoders</h3><div class="pk-kv">'
               '<div><span><b>OSN Plus HD</b><br><small>1TB storage · pause, rewind &amp; record live TV · HD · parental control · OSN On Demand · favourites</small></span></div>'
               '<div><span><b>OSN HD</b><br><small>HD · parental control · favourite channel list</small></span></div></div></div>')
    return section('<div class="pk-anchor" id="terms">' + sec_head('Terms', 'Good to know', 'Everything about prices, contracts and equipment.', 'before you subscribe.')
                   + f'<div class="pk-terms">{box1}{box2}</div><div class="pk-terms" style="margin-top:18px">{dec}'
                   + card('phone', 'Questions?', f'Our {P["label"]} team is here to help — call, email or message us on WhatsApp.', 'tel:' + P['tel'], 'Call ' + P['phone'], big=P['phone'])
                   + '</div></div>', alt=bool(p.get('kicker')))

def faq(p):
    P = PARTNER[p['p']]
    items = ''.join(f'<details><summary>{e(q)}{PLUS}</summary><div class="a">{a}</div></details>' for q, a in P['faq'])
    return section('<div class="pk-anchor" id="faq">' + sec_head(P['label'] + ' FAQs', 'Frequently asked', '', 'questions.') + f'<div class="pk-faq">{items}</div></div>', alt=not p.get('kicker'))

def more(p):
    P = PARTNER[p['p']]
    sib = [x for x in PKGS if x['p'] == p['p'] and x['key'] != p['key']]
    if p['p'] == 'bein':
        sib.append(dict(file='offer-afcon-2027.html', name='AFCON 2027', price='1,500', unit='EGP / event', color='#2d7d32', kicker='Event package', img='partners/packages/bein-afcon-2027.webp'))
    cards_ = ''.join(f'<a href="{x["file"]}" style="--c:{x["color"]}"><img src="{x["img"]}" alt="" width="1400" height="1050" loading="lazy"><small>{e(x.get("kicker", "Monthly package"))}</small><b>{e(x["name"])}{" " + e(x["name2"]) if x.get("name2") else ""}</b><span>{e(x["price"])} {e(x["unit"])}</span></a>' for x in sib)
    return section('<div class="pk-anchor" id="more">' + sec_head('More from ' + P['label'], 'Other', '', 'packages.') + f'<div class="pk-more">{cards_}</div>'
                   + '<div class="op-cta" style="margin-top:22px">' + btn('All about ' + P['label'], P['page'], 'line', 'arrow') + btn('Subscribe now', 'offer-order-online.html', 'red', 'cart') + '</div></div>')

JS = '''<script>
(function(){
  var f=document.querySelector('.pk-filter');
  if(f) f.addEventListener('click',function(ev){
    var b=ev.target.closest('button'); if(!b) return; var c=b.dataset.cat;
    f.querySelectorAll('button').forEach(function(x){x.setAttribute('aria-pressed',x===b);});
    document.querySelectorAll('.pk-cat').forEach(function(g){g.hidden=!(c==='all'||g.dataset.cat===c);});
  });
  var links=[].slice.call(document.querySelectorAll('.pk-jump a'));
  if('IntersectionObserver' in window && links.length){
    var io=new IntersectionObserver(function(es){es.forEach(function(en){ if(en.isIntersecting){
      links.forEach(function(a){a.classList.toggle('on',a.getAttribute('href')==='#'+en.target.id);}); }});},{rootMargin:'-45% 0px -50% 0px'});
    links.forEach(function(a){var t=document.querySelector(a.getAttribute('href')); if(t) io.observe(t);});
  }
})();
</script>'''

def build(p):
    head, foot = shell(['offer.css', 'package.css'])
    P = PARTNER[p['p']]; full = p['name'] + (' ' + p['name2'] if p.get('name2') else '')
    head = set_meta(head, f'{P["label"]} {full} package — Cable Network Egypt',
                    f'{P["label"]} {full}: {p["n"]} channels, {p["price"]} {p["unit"]}. Channel line-up, package terms, FAQs and how to subscribe with CNE.')
    body = hero(p) + jump(p) + channels(p) + compare(p) + terms(p) + faq(p) + more(p)
    foot = foot.replace('</body>', JS + '\n</body>', 1)
    (ROOT / p['file']).write_text(head + f'<main id="top" style="--pk:{p["color"]}">\n' + body + '\n</main>' + foot, encoding='utf-8')
    print('wrote', p['file'])

if __name__ == '__main__':
    for p in PKGS: build(p)
