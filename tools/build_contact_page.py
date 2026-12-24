#!/usr/bin/env python3
"""Build contact.html. Contact details from https://www.cne-eg.com/contact-us/ (beIN 16162, OSN 02 3827 6666,
WhatsApp) plus the site footer (SAWA 02 3827 5530) and partner pages (emails). The form has no backend yet:
it composes the message and sends it through WhatsApp or the visitor's email app.
Run from the repo root:  python3 tools/build_contact_page.py"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from build_offer_pages import ROOT, OLD, WA, ico, e, ext, btn, sec_head, section, card, shell, set_meta

LINES = [  # brand, logo, label, number shown, tel, note
    ('bein', 'partners/bein-sports.svg', 'beIN hotline', '16162', '16162', 'Subscriptions, renewals, tuning and beIN CONNECT'),
    ('osn', 'partners/osn.svg', 'OSN contact centre', '02 3827 6666', '0238276666', 'OSN packages, add-ons and OSN+'),
    ('sawa', 'partners/sawa.svg', 'SAWA', '02 3827 5530', '0238275530', 'SAWA packages and prices'),
]
TOPICS = ['beIN subscription', 'OSN subscription', 'SAWA', 'Renewal & billing', 'Technical support & tuning', 'Business & cafés', 'Other']

def hero():
    lines = ''.join(
        f'<a class="ct-line" href="tel:{t}"><img src="{logo}" alt="" width="96" height="30" loading="eager">'
        f'<span><small>{e(label)}</small><b>{e(num)}</b><em>{e(note)}</em></span><i class="ct-call">{ico("phone")}</i></a>'
        for k, logo, label, num, t, note in LINES)
    wa = (f'<a class="ct-line ct-wa" href="https://wa.me/{WA}"{ext("https://wa.me/")}><i class="ct-wa-ico">{ico("chat")}</i>'
          f'<span><small>WhatsApp</small><b>+20 105 055 5150</b><em>Message us for help with billing, tuning and offers</em></span><i class="ct-call">{ico("arrow")}</i></a>')
    return (f'<section class="ct-hero"><div class="wrap">'
            f'<nav class="op-crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span>/</span><b aria-current="page">Contact</b></nav>'
            f'<div class="ct-head"><div><span class="eyebrow">Contact CNE</span><h1 class="ab-title">We’re here <span>to help.</span></h1>'
            f'<p class="ab-lead">Call the contact centre for your platform, message us on WhatsApp, or send us a note below. '
            f'Have your <b>smartcard number</b> ready — it helps us find your subscription quickly.</p>'
            f'<div class="op-cta">{btn("Send a message", "#form", "red", "mail")}{btn("Find a showroom", "find-us.html", "line", "pin")}</div></div>'
            f'<div class="ct-lines" aria-label="Our contact centres">{lines}{wa}</div></div></div></section>')

def topics():
    items = [card('cart', 'New subscription', 'Pick a package and order online — we call you back to book installation.', 'offer-order-online.html', 'Order online'),
             card('refresh', 'Renew or manage', 'Renew, upgrade or check your subscription in the CNE self-service portal.', 'https://sbs.cne-eg.com/login.aspx', 'Manage subscription'),
             card('tv', 'No signal or tuning', 'Re-tune your receiver after a frequency change and get your channels back.', 'services.html#tuning', 'Tuning help'),
             card('card', 'Payments & installments', 'All the ways to pay, including installments with valU.', 'offer-valu.html', 'Ways to pay'),
             card('coffee', 'Cafés & businesses', 'Public-viewing licences for cafés, hotels and venues.', 'offer-bein-in-cafes.html', 'Business plans'),
             card('briefcase', 'Careers', 'Join the CNE team — see open roles and how to apply.', 'offer-careers.html', 'Careers at CNE')]
    return section(sec_head('Quick answers', 'Most questions are', 'Start here — many requests take a couple of minutes online.', 'one click away.')
                   + f'<div class="op-cards ct-topics">{"".join(items)}</div>'
                   + '<p class="ct-faq">Still looking? Browse the <a href="faq.html">FAQs</a> or use the search button at the top of the page.</p>', alt=True)

def form():
    opts = ''.join(f'<option>{e(t)}</option>' for t in TOPICS)
    f = (f'<form class="ct-form" id="ctForm" novalidate>'
         f'<div class="ct-row"><label class="ct-f"><span>Your name <i>*</i></span><input name="name" autocomplete="name" required></label>'
         f'<label class="ct-f"><span>Mobile <i>*</i></span><input name="mobile" type="tel" inputmode="tel" autocomplete="tel" placeholder="01x xxxx xxxx" required></label></div>'
         f'<div class="ct-row"><label class="ct-f"><span>Email <i>*</i></span><input name="email" type="email" autocomplete="email" required></label>'
         f'<label class="ct-f"><span>Smartcard number <small>(optional)</small></span><input name="card" inputmode="numeric" autocomplete="off"></label></div>'
         f'<label class="ct-f"><span>Topic</span><select name="topic">{opts}</select></label>'
         f'<label class="ct-f"><span>Message <i>*</i></span><textarea name="message" rows="5" required placeholder="How can we help?"></textarea></label>'
         f'<p class="ct-req">Fields marked <i>*</i> are required.</p>'
         f'<div class="ct-send"><button type="submit" class="op-btn red" data-via="wa">{ico("chat")}<span>Send on WhatsApp</span></button>'
         f'<button type="submit" class="op-btn line" data-via="mail">{ico("mail")}<span>Send by email</span></button></div>'
         f'<p class="ct-status" id="ctStatus" role="status" aria-live="polite"></p></form>')
    side = (f'<aside class="ct-side">'
            f'<div class="ct-box"><h3>{ico("card")}Where’s my smartcard number?</h3><p>It’s the number printed on the smartcard inside your receiver. Adding it lets us find your account straight away.</p></div>'
            f'<div class="ct-box"><h3>{ico("mail")}Email us</h3><ul><li><span>beIN</span><a href="mailto:beINs@cne.com.eg">beINs@cne.com.eg</a></li><li><span>General & OSN</span><a href="mailto:info@cne-eg.com">info@cne-eg.com</a></li></ul></div>'
            f'<div class="ct-box"><h3>{ico("mobile")}CNE app</h3><p>Renew, pay and manage your subscription from your phone.</p>'
            f'<div class="ct-apps"><a href="https://play.google.com/store/apps/details?id=com.cablenetworkegypt"{ext("https://p")}>Google Play</a><a href="https://apps.apple.com/us/app/cne/id1474524957"{ext("https://a")}>App Store</a></div></div>'
            f'</aside>')
    return section(sec_head('Send a message', 'Write to', 'Fill in the form and send it the way you prefer — on WhatsApp or by email. We reply as soon as we can.', 'the team.')
                   + f'<div class="ct-grid">{f}{side}</div>', sid='form')

def visit():
    items = [card('store', 'Company showrooms', 'Subscriptions, upgrades, receivers and technical support, face to face.', 'find-us.html#showrooms', 'Showrooms'),
             card('users', 'Authorised dealers', 'The same service through our dealer network in every governorate.', 'find-us.html#dealers', 'Find a dealer')]
    loc = (f'<div class="ct-visit"><div><span class="op-ico">{ico("pin")}</span><h3>Find your nearest showroom</h3>'
           f'<p>Choose your governorate and city to see the closest CNE showroom on the map.</p></div>'
           f'<button type="button" class="op-btn red" data-open-locator>{ico("pin")}<span>Open the showroom finder</span></button></div>')
    return section(sec_head('Visit us', 'Prefer to talk', 'Bring your national ID for a new subscription, and your smartcard for anything else.', 'in person?')
                   + loc + f'<div class="op-cards c2" style="margin-top:16px">{"".join(items)}</div>', sid='visit')

def social():
    S = [('Facebook', 'https://www.facebook.com/cablenetworkegypt'), ('Instagram', 'https://www.instagram.com/cneegypt/'),
         ('YouTube', 'https://www.youtube.com/channel/UCxiLWJyhQtCEXRKW3FoJdPg'), ('LinkedIn', 'https://www.linkedin.com/company/cable-network-egypt/'),
         ('X (Twitter)', 'https://twitter.com/CneEgypt')]
    links = ''.join(f'<a href="{h}"{ext(h)}>{e(n)} {ico("arrow")}</a>' for n, h in S)
    return section(f'<div class="ct-social"><div><span class="eyebrow">Follow CNE</span><h2 class="op-h2">News, offers and <span>match-day updates.</span></h2></div><div class="ct-soc">{links}</div></div>', alt=True)

JS = '''<script>
(function(){
  var f = document.getElementById('ctForm'), st = document.getElementById('ctStatus'), via = 'wa';
  var MAIL = {'beIN subscription':'beINs@cne.com.eg'};
  f.querySelectorAll('[data-via]').forEach(function(b){ b.addEventListener('click', function(){ via = b.dataset.via; }); });
  function err(el, msg){ var w = el.closest('.ct-f'); w.classList.toggle('bad', !!msg); var m = w.querySelector('.ct-err');
    if(!m){ m = document.createElement('small'); m.className = 'ct-err'; m.id = el.name + 'Err'; w.appendChild(m); el.setAttribute('aria-describedby', m.id); }
    m.textContent = msg || ''; el.setAttribute('aria-invalid', msg ? 'true' : 'false'); return !msg; }
  function check(el){
    var v = el.value.trim();
    if(el.required && !v) return err(el, 'Please fill this in.');
    if(el.name === 'email' && v && !/^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$/.test(v)) return err(el, 'Please enter a valid email address.');
    if(el.name === 'mobile' && v && !/^(\\+?20|0)?1[0125]\\d{8}$/.test(v.replace(/[\\s-]/g,''))) return err(el, 'Please enter an Egyptian mobile number, e.g. 010 1234 5678.');
    if(el.name === 'card' && v && !/^\\d{6,20}$/.test(v.replace(/\\s/g,''))) return err(el, 'Smartcard numbers contain digits only.');
    return err(el, '');
  }
  f.querySelectorAll('input,textarea').forEach(function(el){ el.addEventListener('blur', function(){ if(el.value) check(el); });
    el.addEventListener('input', function(){ if(el.getAttribute('aria-invalid') === 'true') check(el); }); });
  f.addEventListener('submit', function(ev){
    ev.preventDefault();
    var bad = [].filter.call(f.querySelectorAll('input,textarea'), function(el){ return !check(el); });
    if(bad.length){ bad[0].focus(); st.textContent = 'Please check the highlighted fields.'; st.className = 'ct-status bad'; return; }
    var d = {}; new FormData(f).forEach(function(v, k){ d[k] = String(v).trim(); });
    var body = 'Topic: ' + d.topic + '\\nName: ' + d.name + '\\nMobile: ' + d.mobile + '\\nEmail: ' + d.email + (d.card ? '\\nSmartcard: ' + d.card : '') + '\\n\\n' + d.message;
    if(via === 'wa'){ window.open('https://wa.me/201050555150?text=' + encodeURIComponent(body), '_blank', 'noopener'); st.textContent = 'WhatsApp is opening with your message — just press send.'; }
    else { location.href = 'mailto:' + (MAIL[d.topic] || 'info@cne-eg.com') + '?subject=' + encodeURIComponent('Website enquiry: ' + d.topic) + '&body=' + encodeURIComponent(body); st.textContent = 'Your email app is opening with your message — just press send.'; }
    st.className = 'ct-status ok';
  });
  document.querySelectorAll('[data-open-locator]').forEach(function(b){ b.addEventListener('click', function(){ var fab = document.querySelector('.lf-fab'); if(fab) fab.click(); }); });
})();
</script>'''

def build():
    head, foot = shell(['offer.css', 'about.css', 'contact.css'])
    head = set_meta(head, 'Contact — Cable Network Egypt',
                    'Contact CNE: beIN hotline 16162, OSN 02 3827 6666, SAWA 02 3827 5530 and WhatsApp. Send us a message or find your nearest showroom.')
    foot = foot.replace('</body>', JS + '\n</body>', 1)
    return head + '<main id="top">\n' + hero() + form() + topics() + visit() + social() + '\n</main>' + foot

if __name__ == '__main__':
    (ROOT / 'contact.html').write_text(build(), encoding='utf-8')
    print('wrote contact.html')
