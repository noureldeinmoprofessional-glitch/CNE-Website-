#!/usr/bin/env python3
"""Build the offer detail pages (offer-*.html) for the home-page offer cards.

Header, drawer and footer are copied from faq.html so the pages stay in sync with
the rest of the site; content comes from the matching pages on cne-eg.com.
Run from the repo root:  python3 tools/build_offer_pages.py
"""
import html, re, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
OLD = 'https://www.cne-eg.com'
HOTLINE, WA = '16162', '201050555150'

# ------------------------------------------------------------------ icons
P = {
 'arrow': '<path d="M5 12h14M13 6l6 6-6 6"/>',
 'check': '<path d="M20 6 9 17l-5-5"/>',
 'x': '<path d="M18 6 6 18M6 6l12 12"/>',
 'phone': '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/>',
 'chat': '<path d="M21 11.5a8.4 8.4 0 0 1-12.4 7.4L3 21l2.1-5.4A8.4 8.4 0 1 1 21 11.5z"/>',
 'store': '<path d="M3 9l1.5-5h15L21 9M4 9v11h16V9M3 9h18M9 20v-6h6v6"/>',
 'globe': '<circle cx="12" cy="12" r="10"/><path d="M2 12h20M12 2a15 15 0 0 1 0 20M12 2a15 15 0 0 0 0 20"/>',
 'card': '<rect x="2" y="5" width="20" height="14" rx="2"/><path d="M2 10h20"/>',
 'calendar': '<rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/>',
 'download': '<path d="M12 3v12M7 10l5 5 5-5M5 21h14"/>',
 'file': '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M9 13h6M9 17h6"/>',
 'tv': '<rect x="2" y="7" width="20" height="14" rx="2"/><path d="M17 2l-5 5-5-5"/>',
 'film': '<rect x="2" y="2" width="20" height="20" rx="2"/><path d="M7 2v20M17 2v20M2 12h20M2 7h5M2 17h5M17 17h5M17 7h5"/>',
 'mobile': '<rect x="5" y="2" width="14" height="20" rx="2"/><path d="M12 18h.01"/>',
 'trophy': '<path d="M8 21h8M12 17v4M7 4h10v5a5 5 0 0 1-10 0z"/><path d="M17 5h3v2a3 3 0 0 1-3 3M7 5H4v2a3 3 0 0 0 3 3"/>',
 'users': '<path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 0 0-3-3.9M16 3.1a4 4 0 0 1 0 7.8"/>',
 'bank': '<path d="M3 21h18M3 10h18M5 6l7-3 7 3M4 10v11M20 10v11M8 14v3M12 14v3M16 14v3"/>',
 'zap': '<path d="M13 2 3 14h9l-1 8 10-12h-9z"/>',
 'clock': '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
 'mail': '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 6-10 7L2 6"/>',
 'pin': '<path d="M21 10c0 7-9 13-9 13S3 17 3 10a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/>',
 'info': '<circle cx="12" cy="12" r="10"/><path d="M12 16v-4M12 8h.01"/>',
 'gift': '<rect x="3" y="8" width="18" height="4"/><path d="M12 8v13M19 12v9H5v-9M7.5 8a2.5 2.5 0 0 1 0-5C11 3 12 8 12 8s1-5 4.5-5a2.5 2.5 0 0 1 0 5"/>',
 'shield': '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/>',
 'truck': '<path d="M1 3h15v13H1zM16 8h4l3 3v5h-7"/><circle cx="5.5" cy="18.5" r="2.5"/><circle cx="18.5" cy="18.5" r="2.5"/>',
 'refresh': '<path d="M23 4v6h-6M1 20v-6h6"/><path d="M3.5 9a9 9 0 0 1 14.8-3.4L23 10M1 14l4.7 4.4A9 9 0 0 0 20.5 15"/>',
 'briefcase': '<rect x="2" y="7" width="20" height="14" rx="2"/><path d="M16 21V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16"/>',
 'coffee': '<path d="M18 8h1a4 4 0 0 1 0 8h-1M2 8h16v9a4 4 0 0 1-4 4H6a4 4 0 0 1-4-4z"/><path d="M6 1v3M10 1v3M14 1v3"/>',
 'qr': '<rect x="3" y="3" width="7" height="7"/><rect x="14" y="3" width="7" height="7"/><rect x="3" y="14" width="7" height="7"/><path d="M14 14h3v3h-3zM20 14v.01M14 20h.01M17 20h4v-3"/>',
 'search': '<circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/>',
 'cart': '<circle cx="9" cy="21" r="1"/><circle cx="20" cy="21" r="1"/><path d="M1 1h4l2.7 13.4a2 2 0 0 0 2 1.6h9.7a2 2 0 0 0 2-1.6L23 6H6"/>',
 'list': '<path d="M8 6h13M8 12h13M8 18h13M3 6h.01M3 12h.01M3 18h.01"/>',
 'user': '<path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/>',
 'star': '<path d="m12 2 3.1 6.3 6.9 1-5 4.9 1.2 6.8L12 17.8 5.8 21l1.2-6.8-5-4.9 6.9-1z"/>',
}
def ico(name, cls=''):
    c = f' class="{cls}"' if cls else ''
    return (f'<svg{c} viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{P[name]}</svg>')

e = lambda s: html.escape(s, quote=True)
def ext(href):  # open other sites in a new tab
    return ' target="_blank" rel="noopener"' if href.startswith('http') else ''

# ------------------------------------------------------------------ components
def btn(label, href, kind='red', icon='arrow'):
    return f'<a class="op-btn {kind}" href="{e(href)}"{ext(href)}>{e(label)} {ico(icon)}</a>'

def sec_head(eyebrow, title, sub='', red=''):
    t = e(title) + (f' <span>{e(red)}</span>' if red else '')
    s = f'<p class="op-sub">{e(sub)}</p>' if sub else ''
    return f'<div class="op-sh"><span class="eyebrow">{e(eyebrow)}</span><h2 class="op-h2">{t}</h2>{s}</div>'

def section(inner, alt=False, sid=''):
    i = f' id="{sid}"' if sid else ''
    return f'<section class="op-sec{" alt" if alt else ""}"{i}><div class="wrap">{inner}</div></section>'

def card(icon, title, text='', href='', link='', big='', hot=False, extra=''):
    tag = 'a' if href else 'div'
    h = f' href="{e(href)}"{ext(href)}' if href else ''
    cls = 'op-card' + (' is-hot' if hot else '')
    b = f'<span class="op-big">{e(big)}</span>' if big else ''
    p = f'<p>{text}</p>' if text else ''
    l = f'<span class="op-link">{e(link)} {ico("arrow")}</span>' if link else ''
    return f'<{tag} class="{cls}"{h}><span class="op-ico">{ico(icon)}</span>{extra}<h3>{e(title)}</h3>{b}{p}{l}</{tag}>'

def cards(items, cols=''):
    return f'<div class="op-cards{" " + cols if cols else ""}">{"".join(items)}</div>'

def steps(items):
    return '<div class="op-steps">' + ''.join(
        f'<div class="op-step"><h3>{e(t)}</h3><p>{d}</p></div>' for t, d in items) + '</div>'

def checklist(items, one=False, icon='check'):
    return f'<ul class="op-list{" one" if one else ""}">' + ''.join(
        f'<li>{ico(icon)}<span>{t}</span></li>' for t in items) + '</ul>'

def note(title, text, icon='info'):
    return f'<div class="op-note">{ico(icon)}<div><b>{e(title)}</b>{text}</div></div>'

def downloads(items):
    return '<div class="op-dl">' + ''.join(
        f'<a href="{e(h)}"{ext(h)}><span class="op-ico">{ico(i)}</span><span><b>{e(t)}</b><small>{e(d)}</small></span>'
        f'<span class="go">{e(g)} {ico("download" if g == "Download" else "arrow")}</span></a>'
        for i, t, d, h, g in items) + '</div>'

def stats(items):
    return '<div class="op-stats">' + ''.join(
        f'<div class="op-stat"><b>{e(b)}</b><span>{e(s)}</span>' + (f'<small>{e(sm)}</small>' if sm else '') + '</div>'
        for b, s, sm in items) + '</div>'

def contact(lines=None):
    lines = lines or [('phone', 'Customer service', HOTLINE, f'tel:{HOTLINE}', ''),
                      ('chat', 'WhatsApp', '0105 055 5150', f'https://wa.me/{WA}', 'wa')]
    items = ''.join(f'<a href="{e(h)}"{ext(h)}><i class="{c}">{ico(i)}</i><span><small>{e(s)}</small><b>{e(b)}</b></span></a>'
                    for i, s, b, h, c in lines)
    return section(sec_head('Need a hand?', 'Talk to', 'Our team is here to help with subscriptions, renewals and payments.', 'CNE.')
                   + f'<div class="op-contact">{items}</div>', alt=True)

# ------------------------------------------------------------------ pages
PAGES = []
def page(**kw): PAGES.append(kw)

# 1 ── valU installments
page(slug='valu', img='valu-installments', tag='Installments · valU', short='Subscribe to beIN through valU',
  title='Subscribe to beIN', red='through valU.',
  lead='New Year… unlimited entertainment! A seamless payment experience with valU — split your beIN subscription, receiver or outstanding balance into easy installments.',
  desc='Pay for your beIN subscription in installments with valU: 0% down payment, 0% interest and 0% admin fees, online or at CNE main branches.',
  cta=[('Pay online with valU', OLD + '/pay_offer.aspx'), ('Main branches', OLD + '/cne-showrooms/default.aspx', 'line', 'pin')],
  facts=[('Down payment', '0%', True), ('Interest', '0%', True), ('Admin fees', '0%', True), ('Offer valid until', 'January 17', False)],
  body=lambda: ''.join([
    section(sec_head('Installment plans', 'What you can pay', 'Available for new subscribers and for existing subscriptions, whether active or expired.', 'in installments.')
      + cards([card('tv', 'New subscription', 'Pay for a new subscription in installments — the receiver only, or the receiver together with a beIN package.'),
               card('refresh', 'Existing subscription', 'Active and due for renewal, or expired with an outstanding balance — either way, you can pay it in installments.')], 'c2')
      + '<div class="op-logos" style="margin:30px 0 4px"><img src="assets/cne-logo-dark.svg" alt="CNE" width="100" height="56"><img src="partners/bein-sports.svg" alt="beIN SPORTS" width="140" height="56"><img src="offers/pages/valu-logo.webp" alt="valU" width="56" height="56"></div>'
      + '<h3 class="op-h3"><i>' + ico('star') + '</i>Core benefits</h3>'
      + cards([card('globe', 'Direct online installments', 'Complete your installment plan from the CNE website — no branch visit needed.'),
               card('zap', 'Instant activation at main branches', 'Pay with valU at Maadi or Mohandseen and get activated on the spot.'),
               card('card', 'Subscriptions, devices and balances', 'Use valU for packages, beIN receivers and outstanding balances alike.')])),
    section(sec_head('At a main branch', 'Pay with valU', 'Five quick steps in the valU app while you are at the branch.', 'in store.')
      + steps([('Search for CNE in the app', 'Open the valU app at the branch, go to the “Search Stores” tab and search for CNE.'),
               ('Select the branch', 'Choose the branch you are visiting: <a href="https://maps.app.goo.gl/EHrkRTnviYzFE7o86" target="_blank" rel="noopener">Maadi</a> or <a href="https://maps.app.goo.gl/Nwf6AxfnaMzprsrD6" target="_blank" rel="noopener">Mohandseen</a>.'),
               ('Enter product & value', 'Type the product name and its exact total value, then tap Next.'),
               ('Choose your plan', 'Pick your preferred tenor and installment plan from the options shown.'),
               ('Scan the QR code', 'Scan the QR code shown by the branch agent to confirm and complete your payment.')]), alt=True),
    section(sec_head('Online', 'Pay with valU', 'Six steps from the CNE Pay Offer page.', 'on the website.')
      + steps([('Open the Pay Offer page', 'Go to the <a href="' + OLD + '/pay_offer.aspx" target="_blank" rel="noopener">Pay Offer page</a> on the official CNE website.'),
               ('Enter your card number', 'Enter your viewing card number and press Submit to see your subscription details.'),
               ('Select valU', 'From the payment options, choose “Pay with valU”.'),
               ('Account & plan', 'Enter your valU-registered mobile number, choose an installment plan and press Continue.'),
               ('Verify with OTP', 'Enter the one-time code sent to your phone to complete the transaction.'),
               ('Done', 'A confirmation appears on screen and valU sends you a notification.')])
      + '<div class="op-cta">' + btn('Go to Pay Offer', OLD + '/pay_offer.aspx') + '</div>'),
    section(sec_head('Good to know', 'Terms &', '', 'conditions.')
      + note('Where valU is accepted', ' Installments through valU are available only on the CNE website or at the main showrooms — Maadi and Mohandseen branches.'), alt=True),
  ]))

# 2 ── 6 months packages
page(slug='6-months', img='six-months', tag='6-month contracts', short='6 months of endless excitement',
  title='6 months of', red='endless excitement.',
  lead='New 6-month contracts for every beIN package — TOGETHER, PREMIUM and ULTIMATE — so you get the thrill of football without committing to a full year.',
  desc='New 6-month beIN contracts for TOGETHER, PREMIUM and ULTIMATE packages through CNE, from 1,470 EGP including VAT.',
  cta=[('Download renewal form', OLD + '/uploads/pdf/6M%20Packages.pdf', 'red', 'download'), ('Compare packages', '#compare', 'line', 'list')],
  facts=[('Contract', '6 months', False), ('From', '1,470 EGP', True), ('Prices', 'Include VAT', False), ('Packages', '3', False)],
  body=lambda: ''.join([
    section(sec_head('Compare', 'Pick your', 'All three packages run for 6 months from activation.', 'package.')
      + '<div class="op-table-wrap"><table class="op-table"><thead><tr><th>Features</th>'
      + '<th><b>TOGETHER</b><span class="price">1,470 EGP</span><small>6 months</small></th>'
      + '<th><b>PREMIUM</b><span class="price">3,045 EGP</span><small>6 months</small></th>'
      + '<th class="hl"><b>ULTIMATE</b><span class="price">5,677 EGP</span><small>Most complete</small></th></tr></thead><tbody>'
      + ''.join(f'<tr><td>{a}</td><td>{b}</td><td>{c}</td><td class="hl">{d}</td></tr>' for a, b, c, d in [
          ('Duration', '6 months', '6 months', '6 months'),
          ('Sports channels', '9 channels', '32 channels', '39 channels'),
          ('BOX OFFICE movies', '2 movies', '4 movies', '5 movies'),
          ('beIN CONNECT', '1 device', '1 device', '2 devices'),
          ('MAX exclusive', '<span class="no">✕</span>', '<span class="no">✕</span>', '<span class="yes">✓</span>'),
          ('4K quality', '<span class="no">✕</span>', '<span class="no">✕</span>', '<span class="yes">✓ Included</span>')])
      + '</tbody></table></div>', sid='compare'),
    section(sec_head('Renew for 6 months', 'Renewal', 'Download the form, fill it in and email it with a copy of your national ID.', 'form.')
      + downloads([('file', '6-month package renewal form', 'PDF form for TOGETHER, PREMIUM and ULTIMATE', OLD + '/uploads/pdf/6M%20Packages.pdf', 'Download'),
                   ('mail', 'Send it to beins@cne.com.eg', 'Attach the completed form and your national ID', 'mailto:beins@cne.com.eg', 'Email')])
      + '<h3 class="op-h3"><i>' + ico('gift') + '</i>Included with your package</h3>'
      + cards([card('mobile', 'beIN CONNECT (free)', 'Watch your matches and movies on mobile or tablet.', OLD + '/content/bein-connect/', 'Learn more'),
               card('film', 'BOX OFFICE movies', 'Enjoy the latest global cinema hits every month.', 'offer-box-office.html', 'How it works')], 'c2'), alt=True),
    section(sec_head('New subscribers', 'Before you', '', 'subscribe.')
      + note('Important notice for new subscribers', ' Contracts are available only through branches or authorized distributors. An additional <b style="display:inline">5,340 EGP</b> (including tax) is required for the beIN 4K receiver.')
      + '<div class="op-cards c2" style="margin-top:18px">'
      + '<div class="op-card"><h3>Terms &amp; conditions</h3>' + checklist(['Clear any previous dues before activation.', 'Available via branches, distributors or online payment.', 'Prices include VAT.'], True) + '</div>'
      + '<div class="op-card"><h3>Activation notes</h3>' + checklist(['The 6-month contract starts from activation.', 'Select the (6 / 6) system on the POS.', 'Prices are subject to change.'], True) + '</div></div>'),
  ]))

# 3 ── AFCON 2027
page(slug='afcon-2027', img='afcon-2027', tag='Tournament package', short='Africa Cup of Nations PAMOJA 2027',
  title='Africa Cup of Nations', red='PAMOJA 2027.',
  lead='Watch every match of the CAF TotalEnergies Africa Cup of Nations “Pamoja” 2027, with exceptional sports coverage on beIN SPORTS through CNE.',
  desc='Subscribe to the CAF TotalEnergies Africa Cup of Nations PAMOJA 2027 package on beIN SPORTS MAX through CNE — add-on 1,500 EGP or standalone 1,700 EGP.',
  cta=[('Pay directly', OLD + '/pay_offer.aspx', 'red', 'card'), ('Download form', OLD + '/uploads/pdf/Afcon%202027V%20SO.pdf', 'line', 'download')],
  facts=[('Tournament', 'Jun 19 – Jul 17, 2027', False), ('Add-on', '1,500 EGP', True), ('Standalone', '1,700 EGP', True), ('Channels', 'beIN SPORTS MAX 1–4', False)],
  body=lambda: ''.join([
    section(sec_head('Packages', 'Choose how you', 'Prices exclude VAT. Full payment is made upfront.', 'watch.')
      + '<div class="op-prices">'
      + '<div class="op-price"><span class="lbl">Current subscribers</span><h3>Add-on package</h3><p class="who">For active or expired subscriptions</p>'
      + '<div class="amt">1,500<small>EGP</small></div><p class="vat">Price excludes VAT</p><ul>'
      + ''.join(f'<li>{ico("check")}<span>{t}</span></li>' for t in ['Requires base subscription coverage for the whole tournament.', 'Full package payment upfront.', 'Access to beIN SPORTS MAX 1, 2, 3 and 4.', 'Service starts on June 19, 2027.'])
      + '</ul><div class="acts">' + btn('Pay directly', OLD + '/pay_offer.aspx', 'red', 'card') + btn('Form', OLD + '/uploads/pdf/Afcon%202027V%20SO.pdf', 'line', 'download') + '</div></div>'
      + '<div class="op-price is-hot"><span class="lbl">New subscriptions</span><h3>Standalone package</h3><p class="who">For new subscription sign-ups</p>'
      + '<div class="amt">1,700<small>EGP</small></div><p class="vat">Price excludes VAT</p><ul>'
      + ''.join(f'<li>{ico("check")}<span>{t}</span></li>' for t in ['Full package payment upfront.', 'Access to beIN SPORTS MAX 1, 2, 3 and 4.', 'Service starts on June 19, 2027.', 'Subscription available until July 17, 2027.'])
      + '</ul><div class="acts">' + btn('Pay directly', OLD + '/pay_offer.aspx', 'white', 'card') + '</div></div>'
      + '<div class="op-price"><span class="lbl">Receiver offer</span><h3>beIN 4K receiver</h3><p class="who">Special price for new subscribers with the package</p>'
      + '<div class="amt">5,340<small>EGP</small></div><p class="vat">Includes VAT</p>'
      + '<img src="offers/pages/bein-4k-receiver.webp" alt="beIN 4K receiver" width="300" height="120" loading="lazy"></div>'
      + '</div>'),
    section(sec_head('Live coverage', 'Channels in the', 'Live coverage starts on June 19, 2027.', 'package.')
      + stats([('MAX 1', 'beIN SPORTS', ''), ('MAX 2', 'beIN SPORTS', ''), ('MAX 3', 'beIN SPORTS', ''), ('MAX 4', 'beIN SPORTS', '')]), alt=True),
    section(sec_head('Ways to pay', 'Payment', '', 'methods.')
      + cards([card('store', 'Main branches', 'Cash, credit card, or installments through Souhoola or valU.', OLD + '/cne-showrooms/', 'Find a branch'),
               card('users', 'Authorized dealers', 'Renew or subscribe through CNE’s network of authorized dealers.', OLD + '/dealers/bein.aspx', 'Find a dealer'),
               card('tv', 'beIN branches', 'At all official beIN branches, inside and outside shopping malls.'),
               card('globe', 'CNE website & app', 'Pay online safely through the official CNE website or the CNE app.', OLD + '/pay_offer.aspx', 'Pay online'),
               card('zap', 'InstaPay', 'Transfer to the Commercial International Bank (CIB) account:', big='100015679028'),
               card('mobile', 'Fawry', 'Fast payment at Fawry outlets and in Fawry apps across Egypt.')])),
    section(sec_head('Good to know', 'Terms &', '', 'conditions.')
      + checklist(['Prices exclude Value Added Tax (VAT).', 'The full package amount is paid in advance and cannot be cancelled once the subscription is complete.',
                   'The payment link can be used with a credit or debit card.', 'Subscribe at CNE main branches, beIN outlets in shopping malls, or by submitting the subscription form and paying by credit card.',
                   'Current subscribers paying by credit card can pay either by card or in cash at branches.', 'Prices are subject to change based on offer availability.']), alt=True),
  ]))

# 4 ── CAF club football
page(slug='caf-club-football', img='caf-club-football', tag='CAF club football', short='Africa’s biggest football tournaments',
  title='Africa’s biggest nights,', red='exclusively on CNE.',
  lead='Get ready for the excitement of African football with two of the continent’s most prestigious club competitions — CAF Champions League and CAF Confederation Cup.',
  desc='Watch the CAF Champions League and CAF Confederation Cup exclusively through CNE on beIN SPORTS — from the group stages to the finals.',
  cta=[('Subscribe on CNE eShop', OLD + '/eshop.aspx', 'red', 'cart'), ('Chat on WhatsApp', f'https://wa.me/{WA}', 'line', 'chat')],
  facts=[('Competitions', '2', False), ('Coverage', 'Groups to final', False), ('Exclusively on', 'CNE', True), ('Inquiries', HOTLINE, False)],
  body=lambda: ''.join([
    section(sec_head('The competitions', 'Two titles,', 'Follow Africa’s top clubs as they compete for the titles, from the group stages through the knockout rounds and the finals.', 'one home.')
      + cards([card('trophy', 'CAF Champions League', 'Africa’s premier club competition, with the continent’s biggest clubs chasing the crown.',
                    extra='<img class="logo" src="offers/pages/caf-champions-league.webp" alt="CAF Champions League" width="180" height="54" loading="lazy">'),
               card('trophy', 'CAF Confederation Cup', 'The continent’s second club competition, packed with knockout drama all the way to the final.',
                    extra='<img class="logo" src="offers/pages/caf-confederation-cup.webp" alt="CAF Confederation Cup" width="180" height="54" loading="lazy">')], 'c2')),
    section(sec_head('Don’t miss a moment', 'Subscribe', 'Subscribe now and get ready to enjoy every moment of African football.', 'now.')
      + cards([card('cart', 'CNE eShop', 'Order your subscription online in a few steps.', OLD + '/eshop.aspx', 'Go', hot=True),
               card('phone', 'Call us', 'For inquiries, call customer service.', f'tel:{HOTLINE}', 'Call', big=HOTLINE),
               card('chat', 'WhatsApp', 'Chat with our team on WhatsApp.', f'https://wa.me/{WA}', 'Chat', big='0105 055 5150')]), alt=True),
  ]))

# 5 ── beIN subscription
page(slug='bein-subscription', img='bein-subscription', tag='Subscription & renewal', short='Every tournament. Every moment.',
  title='Every tournament.', red='Every moment.',
  lead='Your guide to CNE services — new subscriptions, every way to renew, featured tournament packages and bank transfer details, all in one place.',
  desc='How to subscribe to or renew beIN through CNE: online, CNE app, smart card renewal, annual, 6-month and quarterly contracts, and bank transfer.',
  cta=[('Renew now', 'https://sbs.cne-eg.com/'), ('Packages & prices', OLD + '/partners/bein/', 'line', 'list')],
  facts=[('Renewal options', '8', False), ('Renew online', '24/7', True), ('Bank transfer', 'CIB · AAIB', False), ('Hotline', HOTLINE, False)],
  body=lambda: ''.join([
    section(sec_head('New subscriptions', 'Get', 'Three ways to start watching.', 'started.')
      + cards([card('cart', 'Order online', 'Buy your receiver and package online with home delivery.', 'offer-order-online.html', 'Order now', hot=True),
               card('store', 'Main showrooms', 'Visit a CNE main showroom for instant activation.', OLD + '/cne-showrooms/', 'Find a showroom'),
               card('users', 'Authorized dealers', 'Subscribe through a CNE authorized dealer near you.', OLD + '/dealers/bein.aspx', 'Find a dealer')])),
    section(sec_head('Featured tournaments', 'Big events,', '', 'in high quality.')
      + downloads([('trophy', '2027 Africa Cup of Nations', 'Enjoy the premier African event in high quality via CNE', OLD + '/uploads/pdf/Afcon%202027V%20SO.pdf', 'Download'),
                   ('trophy', '2027 AFC Asian Cup', 'In high quality and without buffering via CNE', OLD + '/uploads/pdf/AFC%202027%20V%20SO.pdf', 'Download')]), alt=True),
    section(sec_head('Renewal options', 'Renew your', 'Pick the way that suits you best.', 'way.')
      + cards([card('mobile', 'Renew via CNE app', 'Quick, highly secure payments at your fingertips. Available on <a href="https://play.google.com/store/apps/details?id=com.cablenetworkegypt" target="_blank" rel="noopener">Android</a> and <a href="https://apps.apple.com/us/app/cne/id1474524957" target="_blank" rel="noopener">iOS</a>.'),
               card('globe', 'Renew online', 'A seamless renewal directly on our website — fast, secure, no branch visit.', 'https://sbs.cne-eg.com/', 'Renew now', hot=True),
               card('card', 'Direct smart card renewal', 'Enter your smart card number and renew. No login required.', OLD + '/card_renew.aspx', 'Renew card')])
      + '<h3 class="op-h3"><i>' + ico('file') + '</i>Contracts &amp; forms</h3>'
      + downloads([('calendar', 'Annual contract (monthly billing)', 'Annual plan with automatic monthly credit card deduction', OLD + '/uploads/pdf/beIN-SO-2024V%20W%20.pdf', 'Download'),
                   ('star', 'Annual pre-paid renewal', 'Pay the full year in one shot for continuous service', OLD + '/uploads/pdf/beIN-ONE-SHOT2024V%20W.pdf', 'Download'),
                   ('calendar', '6 months renewal', 'Pay 6 months in one shot for guaranteed continuity', OLD + '/uploads/pdf/6M%20Packages.pdf', 'Download'),
                   ('card', 'Quarterly installments (credit card)', 'Annual contract, paid every 3 months by credit card', OLD + '/uploads/pdf/beIN-SO-Quarter-2024V%20W.pdf', 'Download'),
                   ('store', 'Quarterly cash installments (branch visit)', 'Annual contract, quarterly installments paid in cash at a branch', OLD + '/uploads/pdf/Installment-Contract-2024S-VAT%20W.pdf', 'Download'),
                   ('refresh', 'Update credit card details', 'Email the form and an ID copy to mceops@cne.com.eg', OLD + '/uploads/pdf/CC-Attestation-beIN.pdf', 'Download')])),
    section(sec_head('Bank transfer', 'Renew by', '', 'bank transfer.')
      + cards([card('bank', 'CIB', 'Commercial International Bank — account number', big='100015679028'),
               card('bank', 'AAIB', 'Arab African International Bank — account number', big='1024665710020225')], 'c2')
      + '<div style="margin-top:18px">' + note('Finish your renewal', ' Email the transfer receipt and your smart card number to <a href="mailto:beins@cne.com.eg">beins@cne.com.eg</a>.', 'mail') + '</div>', alt=True),
  ]))

# 6 ── BOX OFFICE
page(slug='box-office', img='box-office', banner_first=True, css=['services.css'], js=lambda: __import__('build_services_page').BO_JS, tag='beIN BOX OFFICE', short='The latest movies at home',
  title='Cinema hits,', red='at home.',
  lead='beIN BOX OFFICE brings the latest global movies to your screen on two channels, with a new film on each channel every week.',
  desc='beIN BOX OFFICE through CNE: 222 EGP per movie on BOX OFFICE 1 and 2, new movies every Thursday. How to order, pay and watch.',
  cta=[('See this week’s movies', '#movies', 'red', 'film'), ('Order on WhatsApp', f'https://wa.me/{WA}', 'line', 'chat')],
  facts=[('Price per movie', '222 EGP', True), ('Channels', 'BOX OFFICE 1 & 2', False), ('New movies', 'Every Thursday', False), ('Order', HOTLINE, False)],
  body=lambda: ''.join([
    section(__import__('build_services_page').movies(), sid='showing'),
    section('<div class="op-logos" style="margin-bottom:28px"><img src="offers/pages/box-office-1.webp" alt="beIN BOX OFFICE 1" width="250" height="50" loading="lazy"><img src="offers/pages/box-office-2.webp" alt="beIN BOX OFFICE 2" width="250" height="50" loading="lazy"></div>'
      + stats([('222', 'EGP per movie', 'Request it from customer service'), ('2', 'Channels', 'BOX OFFICE 1 & BOX OFFICE 2'), ('1', 'New movie per channel', 'Every week, starting Thursday')])),
    section(sec_head('How it works', 'Terms &', '', 'conditions.')
      + cards([card('phone', 'How to order', 'Request the service through customer service on 16162.'),
               card('chat', 'WhatsApp & social media', 'Activation is also available on WhatsApp (01050555150) and our social media.'),
               card('card', 'Payment', 'Pay at branches, distributors, by credit card, or by bank transfer to AAIB or CIB.'),
               card('gift', 'Free movie vouchers', 'Your monthly free movie vouchers expire at the end of the subscription billing month.'),
               card('calendar', 'New every Thursday', 'A new movie on each channel every week, changing every Thursday.'),
               card('clock', 'How long you can watch', 'A movie stays available until the end of the next day — except Wednesday requests, which expire the same day for the weekly update.')]), alt=True),
  ]))

# 7 ── Order online
PKG = [('ULTIMATE', '69 channels', ['2,839', '5,677', '11,354'], True),
       ('PREMIUM', '62 channels', ['1,522', '3,045', '6,087'], False),
       ('TOGETHER', '36 channels', ['735', '1,470', '2,940'], False)]
page(slug='order-online', img='order-online', tag='Order online', short='Order your receiver and package online',
  title='Order online,', red='delivered to you.',
  lead='Buy your beIN receiver and package online from the CNE eShop and have it delivered to your door in two to five days.',
  desc='Order a beIN 4K receiver and package online from the CNE eShop: ULTIMATE, PREMIUM or TOGETHER, quarterly to 12 months, delivered in 2–5 days.',
  cta=[('Start your order', OLD + '/eshop.aspx', 'red', 'cart'), ('Compare packages', '#packages', 'line', 'list')],
  facts=[('Delivery', '2–5 days', False), ('beIN 4K receiver', '5,340 EGP', True), ('Packages from', '735 EGP', True), ('Shipping', 'Cash on delivery', False)],
  body=lambda: ''.join([
    section(sec_head('How it works', 'Order in', 'The eShop walks you through each step.', 'a few steps.')
      + steps([('Your details', 'Enter your full name, email, mobile number, governorate, city and address.'),
               ('Verify', 'Confirm your email and mobile number with the 4-digit codes we send you.'),
               ('Choose', 'Pick your package and duration, and add the beIN 4K receiver.'),
               ('Confirm & pay', 'Review your order, choose how to pay and accept the agreements.'),
               ('Delivery', 'Your order arrives in 2 to 5 days. Shipping fees are paid in cash on delivery.')])),
    section(sec_head('Packages', 'Choose your', 'Prices in EGP for each subscription period.', 'package.')
      + '<div class="op-table-wrap"><table class="op-table"><thead><tr><th>Package</th><th><b>Quarterly</b></th><th><b>Bi-annual</b></th><th><b>12 months</b></th></tr></thead><tbody>'
      + ''.join(f'<tr{" class=hl" if hot else ""}><td><b style="color:var(--text);font-family:var(--font-head);font-size:1.15rem">{n}</b><br><small>{c}</small></td>'
                + ''.join(f'<td><b>{p}</b> EGP</td>' for p in prices) + '</tr>' for n, c, prices, hot in PKG)
      + '</tbody></table></div>'
      + '<div class="op-cards c2" style="margin-top:18px">'
      + card('tv', 'beIN 4K receiver', 'Add the receiver to your order.', big='5,340 EGP')
      + card('info', 'Need help choosing?', 'Compare channels, movies and extras in every package.', 'index.html#packages', 'See the packages')
      + '</div>', alt=True, sid='packages'),
    section(sec_head('Payment & delivery', 'How you', '', 'pay.')
      + cards([card('card', 'One-shot payment', 'Pay for the receiver and the package together in one payment.'),
               card('bank', 'NBE credit card installments', 'Spread the cost of the receiver with your National Bank of Egypt credit card.'),
               card('truck', 'Delivery in 2–5 days', 'Shipping fees are paid in cash on delivery.')])
      + '<div style="margin-top:18px">' + note('Please check your details', ' Wrong or incomplete information can stop your order from arriving, and you would bear any extra shipping and handling costs. To correct your details, call 16162, message our Facebook page, or email <a href="mailto:beins@cne.com.eg">beins@cne.com.eg</a> or <a href="mailto:info@cne-eg.com">info@cne-eg.com</a>.') + '</div>'
      + '<div class="op-cta">' + btn('Start your order', OLD + '/eshop.aspx', 'red', 'cart') + '</div>'),
  ]))

# 8 ── beIN in cafés
CAFES = [('COSTA CAFÉ', 'Arabella Plaza, New Cairo', 'Arabella+Plaza', 'costa-arabella'),
         ('COSTA CAFÉ', 'El Rehab City, New Cairo', 'Rehab+City', 'costa-rehab'),
         ('PRINCESS', 'Mohamed Naguib Axis, New Cairo', 'Mohamed+Naguib+Axis', 'princess-naguib'),
         ('PRINCESS', 'El Thawra St, Heliopolis', 'Heliopolis', 'princess-heliopolis'),
         ('TESTTA ROSSA', 'Concorde El Salam Hotel, Heliopolis', 'Concorde+El+Salam', 'testta-rossa'),
         ('VIBES CAFÉ', 'Kempinski Hotel, New Cairo', 'Royal+Maxim+Palace+Kempinski', 'vibes-kempinski'),
         ('TERRACE CAFÉ', 'Dusit Thani Hotel, New Cairo', 'Dusit+Thani+Hotel', 'terrace-dusit'),
         ('SWEVEN CAFÉ', 'Heliopolis, Cairo', 'Heliopolis', 'sweven'),
         ('GOSTO CAFÉ', 'Heliopolis, Cairo', 'Heliopolis', 'gosto'),
         ('SOVRANO CAFÉ', 'Heliopolis, Cairo', 'Heliopolis', 'sovrano')]
page(slug='bein-in-cafes', img='bein-in-cafes', tag='Where to watch', short='Where to find beIN channels',
  title='Where to find', red='beIN channels.',
  lead='Watch beIN SPORTS with friends at official beIN venues across Cairo — cafés and hotel lounges licensed through CNE.',
  desc='Cafés and hotel lounges in Cairo licensed to show beIN SPORTS through CNE, with map links — and how your venue can join the beIN commercial network.',
  cta=[('See the venues', '#venues', 'red', 'pin'), ('Register your venue', OLD + '/business/default.aspx', 'line', 'store')],
  facts=[('Official venues', str(len(CAFES)), True), ('Areas', 'New Cairo · Heliopolis', False), ('Channels', 'beIN SPORTS', False), ('For businesses', 'CNE Business', False)],
  body=lambda: ''.join([
    section(sec_head('Venues', 'Watch beIN', 'Tap a venue to open it on Google Maps.', 'channels at.')
      + '<div class="op-venues">' + ''.join(
          f'<article class="op-venue"><img src="offers/pages/cafe-{s}.webp" alt="{e(n)} — {e(a)}" width="900" height="675" loading="lazy">'
          f'<div><h3>{e(n)}</h3><span>{ico("pin")}{e(a)}</span>'
          f'<a class="op-link" href="http://maps.google.com/?q={q}" target="_blank" rel="noopener">View map {ico("arrow")}</a></div></article>'
          for n, a, q, s in CAFES) + '</div>', sid='venues'),
    section(sec_head('For businesses', 'Join the official beIN', 'Show beIN SPORTS legally at your café, restaurant or hotel and be listed here.', 'commercial network.')
      + '<div class="op-cta">' + btn('Register now', OLD + '/business/default.aspx', 'red', 'store') + '</div>', alt=True),
  ]))

# 9 ── Agent network
page(slug='agent-network', img='agent-network', tag='Partnerships', short='Join the CNE agent network',
  title='A new opportunity to', red='partner with CNE.',
  lead='Cable Network Egypt is welcoming applications to join its network of authorized agents for OSN and beIN services.',
  desc='Join the CNE authorized agent network for OSN and beIN services. Apply by email at cne_sales@cne.com.eg or call 0238555555, Sunday to Thursday.',
  cta=[('Apply by email', 'mailto:cne_sales@cne.com.eg', 'red', 'mail'), ('Call 02 3855 5555', 'tel:0238555555', 'line', 'phone')],
  facts=[('Services', 'OSN · beIN', False), ('Apply by', 'Email or phone', False), ('Phone hours', 'Sun–Thu, 8 AM–3 PM', False), ('Status', 'Now open', True)],
  body=lambda: ''.join([
    section('<div class="op-2col"><div>' + sec_head('Authorized agents', 'Grow with', '', 'CNE.')
      + '<div class="op-prose"><p>If you are interested in partnering with us and becoming part of our growing network, get in touch to learn more about the partnership opportunities and the steps required to join.</p>'
      + '<p>We welcome your applications and inquiries and look forward to building new partnerships with agents joining the CNE authorized agent network.</p></div>'
      + '<div class="op-logos" style="margin-top:28px"><img src="assets/cne-logo-dark.svg" alt="CNE" width="100" height="56"><img src="partners/osn.svg" alt="OSN" width="100" height="56"><img src="partners/bein-sports.svg" alt="beIN SPORTS" width="140" height="56"></div></div>'
      + '<aside class="op-side">'
      + card('mail', 'Email', 'For applications and inquiries.', 'mailto:cne_sales@cne.com.eg', 'Send email', big='cne_sales@cne.com.eg')
      + card('phone', 'Phone', 'Sunday to Thursday, 8:00 AM to 3:00 PM.', 'tel:0238555555', 'Call now', big='02 3855 5555')
      + '</aside></div>'),
  ]), no_contact=True)

# 10 ── Careers
page(slug='careers', img='careers', tag='Careers · We’re hiring', short='Customer Service Representative',
  title='Customer Service', red='Representative.',
  lead='Join the CNE call center team and help our customers with subscriptions, renewals and service questions.',
  desc='CNE is hiring a full-time, entry-level Customer Service Representative (CSR01) at Media Production City, 6th of October. Transportation and insurance included.',
  cta=[('Apply now', OLD + '/ar/career/New-job-app.aspx?JobID=2', 'red', 'briefcase')],
  facts=[('Job code', 'CSR01', False), ('Type', 'Full time', True), ('Level', 'Entry level', False), ('Posted', 'Aug 18, 2026', False)],
  meta=[('pin', 'Media Production City, 6th of October'), ('briefcase', 'Full time'), ('user', 'Entry level'), ('calendar', 'Posted Tue, Aug 18, 2026')],
  body=lambda: ''.join([
    section('<div class="op-2col"><div>'
      + '<h3 class="op-h3" style="margin-top:0"><i>' + ico('list') + '</i>Responsibilities</h3>'
      + checklist(['Handling customer inquiries (voice).', 'Providing customers with excellent service and accurate information.', 'Managing large amounts of inbound and outbound calls in a timely manner.',
                   'Following call center scripts when handling different topics.', 'Identifying customers’ needs, clarifying information, researching every issue and providing solutions.',
                   'Providing courteous and professional phone support to callers.', 'Updating customer account information as needed, and escalating calls when a manager or senior representative is needed.',
                   'Informing clients by explaining procedures, answering questions and providing information.', 'Maintaining communication equipment by reporting problems.',
                   'Maintaining and improving quality by following standards and guidelines and recommending improved procedures.'], True)
      + '<h3 class="op-h3"><i>' + ico('user') + '</i>Requirements</h3>'
      + checklist(['Age: 21–30 years.', 'Bachelor’s degree is a must.', 'Very good English.', 'Good appearance.', 'Excellent communication and problem-solving skills.',
                   'Military service completed or exempted.', 'Ability to work under pressure.', 'Ability to work in shifts.', 'Residence in Greater Cairo is a must.'], True)
      + '</div><aside class="op-side">'
      + '<div class="op-card is-hot"><span class="op-ico">' + ico('gift') + '</span><h3>Benefits</h3>' + checklist(['Transportation', 'Social insurance', 'Medical insurance', 'Annual profit share'], True) + '</div>'
      + '<div class="op-card"><h3>Ready to apply?</h3><p>Submit your application through the CNE careers portal.</p>' + btn('Apply now', OLD + '/ar/career/New-job-app.aspx?JobID=2', 'red', 'briefcase') + '</div>'
      + '</aside></div>'),
    section(sec_head('Open positions', 'Other', '', 'jobs.')
      + downloads([('briefcase', 'IT System Engineer', 'Information technology', OLD + '/ar/career/job-details.aspx?JobID=5', 'View job'),
                   ('briefcase', '.NET Developer', 'Software development', OLD + '/ar/career/job-details.aspx?JobID=8', 'View job'),
                   ('briefcase', 'Oracle DBA', 'Database administration', OLD + '/ar/career/job-details.aspx?JobID=9', 'View job'),
                   ('briefcase', 'Showroom Sales & Customer Service Representative', 'Sales & showrooms', OLD + '/ar/career/job-details.aspx?JobID=13', 'View job')]), alt=True),
  ]))

ORDER = ['valu', '6-months', 'afcon-2027', 'caf-club-football', 'bein-subscription', 'box-office', 'order-online', 'bein-in-cafes', 'agent-network', 'careers']
BY = {p['slug']: p for p in PAGES}

def shell(extra_css):
    faq = (ROOT / 'faq.html').read_text(encoding='utf-8')
    head, rest = faq.split('<main id="top">', 1)
    foot = rest[rest.index('</main>') + len('</main>'):]
    head = head.replace('<button class="nav-dd-btn on"', '<button class="nav-dd-btn"').replace('<a href="faq.html" class="on" aria-current="page">', '<a href="faq.html">')
    links = ''.join(f'<link rel="stylesheet" href="assets/{c}">\n' for c in extra_css)
    head = head.replace('<link rel="stylesheet" href="assets/responsive.css">', links + '<link rel="stylesheet" href="assets/responsive.css">')
    return head, foot

def set_meta(head, title, desc):
    t = re.sub(r'<title>.*?</title>', f'<title>{e(title)}</title>', head, count=1)
    return re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{e(desc)}">', t, count=1)

# ------------------------------------------------------------------ shell from faq.html

def build(p):
    head, foot = shell(['offer.css'] + p.get('css', []))
    if p.get('js'): foot = foot.replace('</body>', p['js']() + '\n</body>', 1)
    t = set_meta(head, p["short"] + ' — Cable Network Egypt', p["desc"])
    cta = ''.join(btn(*c) for c in p['cta'])
    facts = ''.join(f'<div class="op-fact"><small>{e(a)}</small><b{" class=red" if r else ""}>{e(b)}</b></div>' for a, b, r in p['facts'])
    meta = ''
    if p.get('meta'):
        meta = '<div class="op-meta">' + ''.join(f'<span>{ico(i)}{e(s)}</span>' for i, s in p['meta']) + '</div>'
    hero = (f'<section class="op-hero"><div class="wrap">'
            f'<nav class="op-crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span>/</span><a href="index.html#offers">Offers</a><span>/</span><b aria-current="page">{e(p["short"])}</b></nav>'
            f'<div class="op-head"><div><span class="eyebrow">{e(p["tag"])}</span>'
            f'<h1 class="op-title">{e(p["title"])} <span>{e(p["red"])}</span></h1>'
            f'<p class="op-lead">{e(p["lead"])}</p>{meta}<div class="op-cta">{cta}</div></div>'
            f'<aside class="op-facts" aria-label="Key facts">{facts}</aside></div>'
            f'</div></section>')
    banner = f'<figure class="op-banner{" first" if p.get("banner_first") else ""}"><img src="offers/banners/{p["img"]}.webp" alt="{e(p["short"])}" width="1400" height="500" fetchpriority="high"></figure>'
    hero = hero.replace('<div class="op-head">', banner + '<div class="op-head">', 1) if p.get('banner_first') else hero.replace('</div></section>', banner + '</div></section>', 1)
    i = ORDER.index(p['slug'])
    more = [BY[ORDER[(i + k) % len(ORDER)]] for k in (1, 2, 3)]
    more_html = section(sec_head('Keep exploring', 'More', '', 'offers.') + '<div class="op-more">' + ''.join(
        f'<a href="offer-{m["slug"]}.html"><img src="offers/{m["img"]}.webp" alt="" width="1400" height="1050" loading="lazy">'
        f'<div><small>{e(m["tag"])}</small><b>{e(m["short"])}</b></div></a>' for m in more) + '</div>')
    body = hero + p['body']() + ('' if p.get('no_contact') else contact()) + more_html
    return t + '<main id="top">\n' + body + '\n</main>' + foot

if __name__ == '__main__':
  for p in PAGES:
    out = ROOT / f'offer-{p["slug"]}.html'
    out.write_text(build(p), encoding='utf-8')
    print('wrote', out.name)
