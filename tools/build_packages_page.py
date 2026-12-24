#!/usr/bin/env python3
"""Build packages.html: every beIN and OSN package in one place, with an interest/partner picker,
comparison tables, add-ons and equipment notes. Package data from build_package_pages.py.
Run from the repo root:  python3 tools/build_packages_page.py"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from build_offer_pages import ROOT, ico, e, btn, sec_head, section, card, shell, set_meta
from build_package_pages import BY, IMG
from package_art import art, ART

INTERESTS = [('sport', 'trophy', 'Sport'), ('movies', 'film', 'Movies & series'), ('family', 'users', 'Family & kids'),
             ('arabic', 'star', 'Arabic'), ('budget', 'gift', 'Best value'), ('event', 'calendar', 'Big events')]
# key, art, partner, type, file, tags, price, unit, note, features
CARDS = [
 ('ultimate-package', 'bein', 'monthly', 'sport movies family', '830', 'EGP / month', 'Excl. VAT · 12-month contract',
  ['Every beIN SPORTS channel, plus 4K Ultra HD', 'beIN CONNECT on 2 devices', '5 free BOX OFFICE movies every month']),
 ('premium-package', 'bein', 'monthly', 'sport movies family', '445', 'EGP / month', 'Excl. VAT · 12-month contract',
  ['UEFA Champions League and Premier League', 'beIN CONNECT on 1 device', '4 free BOX OFFICE movies every month']),
 ('together-package', 'bein', 'monthly', 'family movies', '215', 'EGP / month', 'Excl. VAT · 12-month contract',
  ['Movies, series, kids and family channels', 'Tennis, the Olympics, cricket and more', 'beIN CONNECT and 2 free BOX OFFICE movies']),
 ('basic-package', 'bein', 'monthly', 'budget family', 'Free', 'for 12 months', 'With a new box or reconnection',
  ['Sports, news and factual channels', 'Jeem TV and Baraem for the kids', 'Upgrade to any beIN package at any time']),
 ('afcon', 'bein', 'event', 'sport event', '1,500', 'EGP / event', 'Active subscribers · excl. VAT',
  ['Every TotalEnergies CAF AFCON 2027 match live', 'beIN SPORTS MAX 1–4', '19 June – 17 July 2027']),
 ('afc-asian-cup-saudi-arabia-2027', 'bein', 'event', 'sport event', '1,500', 'EGP / event', 'Active subscribers · 1,700 EGP for new · excl. VAT',
  ['Every AFC Asian Cup 2027 match, live and exclusive', 'beIN SPORTS MAX 1–4 with expert studios', '7 January – 5 February 2027']),
 ('el-kul-premium', 'osn', 'monthly', 'movies family sport', '840', 'EGP / month', 'VAT included',
  ['Latest cinema releases and OSN Originals', 'Kids, factual, lifestyle and sports channels', 'Watch anywhere with the OSN+ app']),
 ('alfa-package', 'osn', 'monthly', 'arabic budget family', '157.32', 'EGP / month', 'VAT included',
  ['8 premium Arabic channels', 'Drama, cinema and music for the whole family', 'Add it to EL-KUL for just 90 EGP']),
 ('osn-pinoy-plus-extra', 'osn', 'monthly', 'movies family', '451.27', 'EGP / month', 'VAT included',
  ['Up to 12 Filipino channels, including PBA LIVE', 'TFC, GMA, Kapatid TV5 and more', 'Plus movies, kids and entertainment']),
]
LINK = {'afcon': 'offer-afcon-2027.html'}
ARTKEY = dict(IMG, afcon='bein-afcon-2027')
TITLE = {'afcon': 'AFCON PAMOJA 2027', 'afc-asian-cup-saudi-arabia-2027': 'AFC Asian Cup Saudi Arabia 2027',
         'alfa-package': 'Alfa', 'osn-pinoy-plus-extra': 'Pinoy Plus Extra'}

def pcard(c):
    key, partner, typ, tags, price, unit, note, feats = c
    a = ART[ARTKEY[key]]; href = LINK.get(key) or BY[key]['file']
    title = TITLE.get(key, a['name'])
    lis = ''.join(f'<li>{ico("check")}<span>{e(f)}</span></li>' for f in feats)
    return (f'<article class="pp-card" data-partner="{partner}" data-type="{typ}" data-tags="{tags}" style="--pa:{a["color"]}">{art(ARTKEY[key], "md")}'
            f'<div class="body"><h3>{e(title)}</h3><ul>{lis}</ul>'
            f'<div class="pp-price"><b>{e(price)}</b><span>{e(unit)}</span><small>{e(note)}</small></div>'
            f'<div class="pp-acts">{btn("Details", href, "line", "arrow")}{btn("Subscribe", "offer-order-online.html", "red", "cart")}</div></div></article>')

def hero():
    chips_i = ''.join(f'<button type="button" class="pp-chip" data-f="tag" data-v="{v}" aria-pressed="false">{ico(i)}{e(t)}</button>' for v, i, t in INTERESTS)
    chips_p = ''.join(f'<button type="button" class="pp-chip" data-f="partner" data-v="{v}" aria-pressed="{"true" if v == "all" else "false"}">{t}</button>'
                      for v, t in [('all', 'All partners'), ('bein', 'beIN'), ('osn', 'OSN')])
    return (f'<section class="pp-hero"><div class="wrap">'
            f'<nav class="op-crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span>/</span><b aria-current="page">Packages</b></nav>'
            f'<div class="pp-head"><div><span class="eyebrow">CNE packages</span><h1 class="ab-title">Find the package <span>that fits your home.</span></h1></div>'
            f'<div><p class="ab-lead" style="margin-top:0">Every beIN and OSN package in one place — from free channels for the kids to every match in 4K. Pick what you love watching and we’ll show you the packages that fit.</p>'
            f'<div class="pp-stats"><div><b>9</b><span>packages to choose from</span></div><div><b>2</b><span>partners: beIN and OSN</span></div><div><b>Free</b><span>starting price, with BASIC</span></div></div></div></div>'
            f'<div class="pp-pick" id="pick"><h2><i>{ico("search")}</i>Help me choose</h2>'
            f'<div class="pp-row" role="group" aria-label="What do you like watching?"><span>I love</span>{chips_i}</div>'
            f'<div class="pp-row" role="group" aria-label="Partner"><span>Partner</span>{chips_p}</div>'
            f'<div class="pp-result" aria-live="polite"><span>Showing <b id="ppCount">9</b> of 9 packages</span><button type="button" class="pp-reset" id="ppReset">Clear filters</button></div></div>'
            f'</div></section>')

def grid():
    groups = ''
    for gid, logo, label, partner, typ in [('g-bein', 'partners/bein-sports.svg', 'beIN monthly packages', 'bein', 'monthly'),
                                          ('g-event', 'partners/bein-sports.svg', 'beIN event packages', 'bein', 'event'),
                                          ('g-osn', 'partners/osn.svg', 'OSN monthly packages', 'osn', 'monthly')]:
        cs = ''.join(pcard(c) for c in CARDS if c[1] == partner and c[2] == typ)
        groups += f'<div class="pp-group" id="{gid}"><h3><img src="{logo}" alt="" width="80" height="26">{e(label)}</h3><div class="pp-grid{" four" if gid == "g-bein" else ""}">{cs}</div></div>'
    return section('<div id="all">' + groups + '<div class="pp-empty" id="ppEmpty"><b>No package matches all your choices.</b><br>Try removing a filter, or call 16162 and we’ll help you choose.</div></div>', alt=True)

def compare():
    def table(keys, rows):
        head = '<th></th>' + ''.join(f'<th><span style="background:{ART[IMG[k]]["color"]}"></span><a href="{BY[k]["file"]}">{e(ART[IMG[k]]["name"])}</a></th>' for k in keys)
        body = ''
        for label, f in rows:
            cells = ''.join((lambda v: f'<td class="{"y" if v == "✓" else "no" if v == "—" else ""}">{e(v)}</td>')(f(k)) for k in keys)
            body += f'<tr><td class="ch">{e(label)}</td>{cells}</tr>'
        return f'<div class="op-table-wrap"><table class="op-table"><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>'
    b = ['ultimate-package', 'premium-package', 'together-package', 'basic-package']
    bt = table(b, [('Price', lambda k: {'ultimate-package': '830 EGP / mo', 'premium-package': '445 EGP / mo', 'together-package': '215 EGP / mo', 'basic-package': 'Free · 12 months'}[k]),
                   ('Channels', lambda k: str(BY[k]['n'])),
                   ('All beIN SPORTS channels', lambda k: '✓' if k == 'ultimate-package' else '—'),
                   ('Champions League & Premier League', lambda k: '✓' if k in ('ultimate-package', 'premium-package') else '—'),
                   ('4K Ultra HD', lambda k: '✓' if k == 'ultimate-package' else '—'),
                   ('Movies, series & kids', lambda k: '✓' if k != 'basic-package' else 'Kids only'),
                   ('beIN CONNECT', lambda k: {'ultimate-package': '2 devices', 'premium-package': '1 device', 'together-package': '1 device'}.get(k, '—')),
                   ('Free BOX OFFICE movies', lambda k: {'ultimate-package': '5 / month', 'premium-package': '4 / month', 'together-package': '2 / month'}.get(k, '—'))])
    o = ['el-kul-premium', 'alfa-package', 'osn-pinoy-plus-extra']
    ot = table(o, [('Price', lambda k: {'el-kul-premium': '840 EGP / mo', 'alfa-package': '157.32 EGP / mo', 'osn-pinoy-plus-extra': '451.27 EGP / mo'}[k]),
                   ('Channels', lambda k: str(BY[k]['n'])),
                   ('Hollywood movies & series', lambda k: '✓' if k != 'alfa-package' else '—'),
                   ('Premium Arabic channels', lambda k: '✓' if k == 'alfa-package' else 'Add Alfa for 90 EGP' if k == 'el-kul-premium' else '—'),
                   ('Filipino channels', lambda k: '✓' if k == 'osn-pinoy-plus-extra' else '—'),
                   ('OSN+ streaming app', lambda k: '✓' if k == 'el-kul-premium' else '—'),
                   ('6-month contract', lambda k: '—' if k == 'alfa-package' else '✓')])
    tabs = ('<div class="pp-tabs" role="tablist" aria-label="Partner">'
            '<button type="button" role="tab" id="t-cb" aria-controls="cmp-bein" aria-selected="true">beIN</button>'
            '<button type="button" role="tab" id="t-co" aria-controls="cmp-osn" aria-selected="false">OSN</button></div>')
    return section('<div id="compare">' + sec_head('Compare', 'Side by side,', 'See what each monthly package includes before you decide.', 'at a glance.') + tabs
                   + f'<div class="pp-cmp" id="cmp-bein" role="tabpanel" aria-labelledby="t-cb">{bt}</div><div class="pp-cmp" id="cmp-osn" role="tabpanel" aria-labelledby="t-co" hidden>{ot}</div></div>')

def extras():
    items = [card('mobile', 'beIN CONNECT', 'Watch your subscription on your phone, tablet or laptop — included with ULTIMATE, PREMIUM and TOGETHER.', 'services.html#connect', 'How it works'),
             card('film', 'beIN BOX OFFICE', 'New movies at home every week: free monthly movies with your package, then 222 EGP per movie.', 'offer-box-office.html', 'This month’s movies'),
             card('tv', 'OSN Multiroom', 'Watch OSN in another room of your home for 319 EGP, added to your EL-KUL subscription.', 'package-osn-el-kul.html#terms', 'EL-KUL terms'),
             card('star', 'Alfa add-on', 'Add 8 premium Arabic channels to EL-KUL for 90 EGP.', 'package-osn-alfa.html', 'See Alfa')]
    return section(sec_head('Extras', 'Get more from', 'Add-ons and services that come with or add to your package.', 'your package.') + f'<div class="pp-notes four">{"".join(items)}</div>', alt=True)

def notes():
    items = [card('info', 'Prices & contracts', 'beIN prices are monthly, exclude VAT and come with a 12-month contract. OSN prices include VAT, with 6- or 12-month contracts.'),
             card('tv', 'Receivers', 'beIN packages use the beIN 4K Box (5,340 EGP incl. VAT, plus smartcard). OSN packages use the OSN HD or OSN Plus HD box.', 'services.html#tuning', 'Decoders & tuning'),
             card('card', 'Ways to pay', 'Pay online, in the CNE app, at branches and dealers, at Fawry outlets, by bank transfer — or in installments with valU.', 'offer-valu.html', 'Pay with valU')]
    sawa = ('<div class="pp-sawa" style="margin-top:18px"><img src="partners/sawa.svg" alt="SAWA" width="130" height="44"><div><h3>Looking for SAWA?</h3>'
            '<p>CNE is also the distributor for SAWA. Call our SAWA team for the current packages and prices.</p></div>'
            + btn('Call 02 3827 5530', 'tel:0238275530', 'line', 'phone') + '</div>')
    return section(sec_head('Good to know', 'Before you', '', 'subscribe.') + f'<div class="pp-notes">{"".join(items)}</div>{sawa}'
                   + '<div class="op-cta" style="margin-top:24px">' + btn('Order online', 'offer-order-online.html', 'red', 'cart') + btn('Call 16162', 'tel:16162', 'line', 'phone') + btn('Find a showroom', 'services.html#showrooms', 'line', 'pin') + '</div>')

JS = '''<script>
(function(){
  var st={tag:null,partner:'all'}, cards=[].slice.call(document.querySelectorAll('.pp-card'));
  function apply(){
    var n=0;
    cards.forEach(function(c){
      var ok=(st.partner==='all'||c.dataset.partner===st.partner)&&(!st.tag||(' '+c.dataset.tags+' ').indexOf(' '+st.tag+' ')>-1);
      c.hidden=!ok; if(ok) n++;
    });
    document.querySelectorAll('.pp-group').forEach(function(g){g.hidden=!g.querySelector('.pp-card:not([hidden])');});
    document.getElementById('ppCount').textContent=n;
    document.getElementById('ppEmpty').classList.toggle('on',n===0);
    document.querySelectorAll('.pp-chip').forEach(function(b){
      var on=b.dataset.f==='tag'?st.tag===b.dataset.v:st.partner===b.dataset.v; b.setAttribute('aria-pressed',on);});
  }
  document.getElementById('pick').addEventListener('click',function(ev){
    var b=ev.target.closest('.pp-chip'); if(!b) return;
    if(b.dataset.f==='tag') st.tag=st.tag===b.dataset.v?null:b.dataset.v; else st.partner=b.dataset.v;
    apply();
  });
  document.getElementById('ppReset').addEventListener('click',function(){st={tag:null,partner:'all'};apply();});
  var tabs=[].slice.call(document.querySelectorAll('.pp-tabs [role=tab]'));
  tabs.forEach(function(t){t.addEventListener('click',function(){tabs.forEach(function(o){var on=o===t;o.setAttribute('aria-selected',on);
    document.getElementById(o.getAttribute('aria-controls')).hidden=!on;});});});
})();
</script>'''

def build():
    head, foot = shell(['offer.css', 'about.css', 'pkg-art.css', 'packages.css'])
    head = set_meta(head, 'Packages — Cable Network Egypt',
                    'Compare every beIN and OSN package from CNE: ULTIMATE, PREMIUM, TOGETHER, BASIC, event packages, EL-KUL, Alfa and Pinoy — prices, channels and extras.')
    foot = foot.replace('</body>', JS + '\n</body>', 1)
    return head + '<main id="top">\n' + hero() + grid() + compare() + extras() + notes() + '\n</main>' + foot

if __name__ == '__main__':
    (ROOT / 'packages.html').write_text(build(), encoding='utf-8')
    print('wrote packages.html')
