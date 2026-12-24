#!/usr/bin/env python3
"""Build offers.html — the "Packages & Offers" hub. Lists the current CNE offers from build_offer_pages.py
(same order as https://www.cne-eg.com/offers), with topic filters, links to the package groups, and the
partnership / careers pages. Run from the repo root:  python3 tools/build_offers_index.py"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from build_offer_pages import ROOT, ORDER, BY, ico, e, btn, sec_head, section, card, shell, set_meta, WA

TOPIC = {'valu': 'pay', '6-months': 'sport', 'afcon-2027': 'sport', 'caf-club-football': 'sport', 'bein-subscription': 'sport',
         'box-office': 'movies', 'order-online': 'pay', 'bein-in-cafes': 'business'}
TOPICS = [('', 'All offers'), ('sport', 'Sport'), ('movies', 'Movies'), ('pay', 'Pay & order'), ('business', 'Cafés & venues')]
WORK = ['agent-network', 'careers']
OFFERS = [s for s in ORDER if s in TOPIC]
ARROW = ico('arrow')

def facts(p, n=2):
    f = [x for x in p['facts'] if x[2]][:n] or p['facts'][:1]
    return ''.join(f'<span class="of-fact"><small>{e(k)}</small><b>{e(v)}</b></span>' for k, v, _ in f)

def short_lead(p, k=150):
    t = p['lead']; return t if len(t) <= k else t[:k].rsplit(' ', 1)[0] + '…'

def tile(s):
    p = BY[s]
    return (f'<article class="of-card" data-topic="{TOPIC[s]}"><a class="of-media" href="offer-{s}.html" tabindex="-1" aria-hidden="true">'
            f'<img src="offers/{p["img"]}.webp" alt="" width="1400" height="1050" loading="lazy" decoding="async"><span class="of-tag">{e(p["tag"])}</span></a>'
            f'<div class="of-body"><h3><a href="offer-{s}.html">{e(p["short"])}</a></h3><p>{e(short_lead(p))}</p>'
            f'<div class="of-facts">{facts(p)}</div><span class="of-more">See the offer {ARROW}</span></div></article>')

def hero():
    f = BY[OFFERS[0]]; s = OFFERS[0]
    return (f'<section class="of-hero"><div class="wrap">'
            f'<nav class="op-crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span>/</span><b aria-current="page">Packages &amp; Offers</b></nav>'
            f'<div class="of-head"><div><span class="eyebrow">Packages &amp; Offers</span><h1 class="ab-title">Offers worth <span>switching on.</span></h1>'
            f'<p class="ab-lead">Current CNE offers on beIN sport, movies and ways to pay — plus every beIN, OSN and SAWA package in one place.</p></div>'
            f'<div class="of-jump" aria-label="Browse packages"><span>Looking for a package?</span>'
            f'<a href="packages.html#g-bein"><img src="partners/bein-sports.svg" alt="" width="96" height="30">beIN packages {ARROW}</a>'
            f'<a href="packages.html#g-osn"><img src="partners/osn.svg" alt="" width="60" height="30">OSN packages {ARROW}</a>'
            f'<a href="packages.html#compare">Compare all packages {ARROW}</a></div></div>'
            f'<article class="of-feat"><a class="of-feat-media" href="offer-{s}.html" tabindex="-1" aria-hidden="true"><img src="offers/{f["img"]}.webp" alt="" width="1400" height="1050" loading="eager" decoding="async"></a>'
            f'<div class="of-feat-body"><span class="of-tag">{e(f["tag"])}</span><span class="of-badge">Featured offer</span>'
            f'<h2><a href="offer-{s}.html">{e(f["title"])} <span>{e(f["red"])}</span></a></h2><p>{e(f["lead"])}</p>'
            f'<div class="of-facts big">{facts(f, 3)}</div>{btn("See the offer", f"offer-{s}.html", "red")}</div></article>'
            f'</div></section>')

def grid():
    chips = ''.join(f'<button type="button" class="nw-chip of-chip{" on" if not k else ""}" data-t="{k}" aria-pressed="{"true" if not k else "false"}">{e(l)}'
                    f' <i>{len(OFFERS) - 1 if not k else sum(1 for s in OFFERS[1:] if TOPIC[s] == k)}</i></button>' for k, l in TOPICS)
    return section(f'<div class="nw-tools"><div><span class="eyebrow">Current offers</span><h2 class="op-h2" style="margin-top:12px">All <span>offers.</span></h2></div>'
                   f'<div class="nw-chips" role="group" aria-label="Filter offers">{chips}</div></div>'
                   f'<div class="of-grid" id="ofGrid">{"".join(tile(s) for s in OFFERS[1:])}</div>'
                   f'<p class="nw-empty" id="ofEmpty" hidden>No other offers in this topic right now — see the featured offer above.</p>', sid='offers')

def packages():
    items = [card('trophy', 'beIN packages', 'ULTIMATE, PREMIUM, TOGETHER and BASIC — sport, movies and series, on 12-month contracts.', 'packages.html#g-bein', 'View beIN packages'),
             card('film', 'OSN packages', 'EL-KUL, ALFA and PINOY PLUS EXTRA — series, movies and entertainment.', 'packages.html#g-osn', 'View OSN packages'),
             card('star', 'Tournament packages', 'AFCON 2027 and the AFC Asian Cup 2027 — every match of the tournament.', 'packages.html#g-event', 'View tournament packages'),
             card('list', 'Help me choose', 'Answer two questions and see only the packages that fit, then compare them side by side.', 'packages.html#pick', 'Find my package')]
    return section(sec_head('Packages', 'Every package,', 'Prices exclude VAT. beIN packages come with a 12-month contract.', 'one place.')
                   + f'<div class="op-cards mx-four">{"".join(items)}</div>', alt=True)

def work():
    items = [card('users' if s == 'agent-network' else 'briefcase', BY[s]['short'], e(short_lead(BY[s], 130)), f'offer-{s}.html',
                  'Become an agent' if s == 'agent-network' else 'See the job') for s in WORK]
    return section(sec_head('Work with CNE', 'Grow with', 'Sell CNE services in your area, or join the team.', 'CNE.')
                   + f'<div class="op-cards c2">{"".join(items)}</div>'
                   + f'<div class="of-help"><div><h3>Questions about an offer?</h3><p>Call the beIN hotline or message us on WhatsApp — we’ll help you pick the right deal.</p></div>'
                   + f'<div class="op-cta">{btn("Call 16162", "tel:16162", "red", "phone")}{btn("WhatsApp us", "https://wa.me/" + WA, "line", "chat")}</div></div>')

JS = '''<script>
(function(){
  var chips = document.querySelectorAll('.of-chip'), cards = document.querySelectorAll('#ofGrid .of-card'), empty = document.getElementById('ofEmpty');
  chips.forEach(function(c){ c.addEventListener('click', function(){
    chips.forEach(function(x){ var on = x === c; x.classList.toggle('on', on); x.setAttribute('aria-pressed', on); });
    var n = 0; cards.forEach(function(k){ var ok = !c.dataset.t || k.dataset.topic === c.dataset.t; k.hidden = !ok; if(ok) n++; });
    empty.hidden = n > 0;
  }); });
})();
</script>'''

def build():
    head, foot = shell(['offer.css', 'about.css', 'news.css', 'events.css', 'offers.css'])
    head = set_meta(head, 'Packages & Offers — Cable Network Egypt',
                    'Current CNE offers: beIN through valU installments, 6-month contracts, AFCON 2027, CAF club football, beIN BOX OFFICE, ordering online and more — plus all beIN and OSN packages.')
    return head + '<main id="top">\n' + hero() + grid() + packages() + work() + '\n</main>' + foot.replace('</body>', JS + '\n</body>', 1)

if __name__ == '__main__':
    (ROOT / 'offers.html').write_text(build(), encoding='utf-8')
    print('wrote offers.html')
