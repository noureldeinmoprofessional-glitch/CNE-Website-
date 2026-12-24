#!/usr/bin/env python3
"""Build find-us.html from tools/data/locations.json (CNE showrooms + beIN/OSN dealers from cne-eg.com).
Run from the repo root:  python3 tools/build_findus_page.py"""
import sys, re, json, pathlib, urllib.parse as up
AR = ' lang="ar" dir="rtl"'
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from build_offer_pages import ROOT, WA, ico, e, ext, btn, sec_head, section, card, shell, set_meta

DATA = json.loads((ROOT / 'tools' / 'data' / 'locations.json').read_text(encoding='utf-8'))
NAMES = {"King's light": "King's Light", 'Bab el louk': 'Bab El Louk', 'Maadi': 'Maadi'}
SHOW, DEAL = DATA['showrooms'], DATA['dealers']
for d in DEAL: d['name'] = NAMES.get(d['name'], d['name'])
AREAS = sorted({d['area'] for d in DEAL})

def q(s): return up.quote(s, safe='')
def embed(d):
    where = f'{d["ll"][0]},{d["ll"][1]}' if d.get('ll') else f'{d["address"]}، {d["area"]}، القاهرة'
    return f'https://maps.google.com/maps?q={q(where)}&z={16 if d.get("ll") else 14}&output=embed'
def directions(d):
    if d.get('ll'): return f'https://www.google.com/maps/dir/?api=1&destination={d["ll"][0]},{d["ll"][1]}'
    if d.get('map'): return d['map']
    return f'https://www.google.com/maps/search/?api=1&query={q(d["address"] + "، " + d["area"] + "، القاهرة")}'
def tel(p): return f'+2{p}'
def fmt(p): return f'{p[:3]} {p[3:7]} {p[7:]}' if p.startswith('01') else f'{p[:2]} {p[2:6]} {p[6:]}'

def hero():
    return (f'<section class="fu-hero"><div class="wrap">'
            f'<nav class="op-crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span>/</span><b aria-current="page">Find Us</b></nav>'
            f'<div class="fu-head"><div><span class="eyebrow">Find us</span><h1 class="ab-title">A CNE counter <span>near you.</span></h1></div>'
            f'<div><p class="ab-lead" style="margin-top:0">Visit a CNE showroom or one of our authorised beIN and OSN dealers to subscribe, renew, upgrade or get your receiver checked — face to face.</p>'
            f'<div class="fu-stats"><div><b>{len(SHOW)}</b><span>CNE showrooms, open daily</span></div><div><b>{len(DEAL)}</b><span>authorised dealers</span></div><div><b>{len(AREAS)}</b><span>areas across Greater Cairo</span></div></div>'
            f'<div class="op-cta">{btn("Find the nearest to me", "#dealers", "red", "pin").replace("<a ", "<a data-near-link ", 1)}{btn("Call 16162", "tel:16162", "line", "phone")}</div></div></div></div></section>')

def showrooms():
    cards = ''
    for s in SHOW:
        cards += (f'<article class="fu-show"><div class="fu-show-map"><iframe title="Map: CNE {e(s["name"])}" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="{e(embed(s))}"></iframe></div>'
                  f'<div class="fu-show-body"><span class="fu-tag">CNE showroom</span><h3>{e(s["name"])}</h3>'
                  f'<ul><li>{ico("pin")}<span>{e(s["address"])}</span></li><li>{ico("clock")}<span>{e(s["hours"])}</span></li>'
                  f'<li>{ico("mail")}<a href="mailto:{s["email"]}">{s["email"]}</a></li></ul>'
                  f'<div class="fu-acts">{btn("Directions", directions(s), "red", "arrow")}{btn("beIN 16162", "tel:16162", "line", "phone")}</div></div></article>')
    return section(sec_head('CNE showrooms', 'Our own', 'Full service at the counter: new subscriptions, renewals, upgrades, receivers and technical support.', 'showrooms.')
                   + f'<div class="fu-shows">{cards}</div>', sid='showrooms')

def item(d):
    br = ''.join(f'<span class="fu-br {b.lower()}">{b}</span>' for b in d['brands'])
    ph = ''.join(f'<a href="tel:{tel(p)}">{fmt(p)}</a>' for p in d['phones'][:3])
    more = f'<span class="fu-more">+{len(d["phones"]) - 3}</span>' if len(d['phones']) > 3 else ''
    phones = f'<div class="fu-ph">{ico("phone")}<div>{ph}{more}</div></div>' if d['phones'] else '<div class="fu-ph none">Call the beIN hotline 16162 for details</div>'
    ll = f' data-lat="{d["ll"][0]}" data-lng="{d["ll"][1]}"' if d.get('ll') else ''
    hay = ' '.join([d['name'], d['area'], d['address'], ' '.join(d['phones'])]).lower()
    return (f'<li class="fu-item" id="{d["id"]}" data-area="{e(d["area"])}" data-brands="{" ".join(d["brands"])}" data-q="{e(hay)}" data-map="{e(embed(d))}"{ll}>'
            f'<div class="fu-top"><div><span class="fu-area">{e(d["area"])}</span><h3>{e(d["name"])}</h3></div><div class="fu-brs">{br}</div></div>'
            f'<p class="fu-addr"{AR if re.search("[\u0600-\u06FF]", d["address"]) else ""}>{e(d["address"])}</p>{phones}'
            f'<div class="fu-row"><button type="button" class="fu-show-btn" aria-controls="fuMap">{ico("pin")}Show on map</button>'
            f'<a class="fu-dir" href="{e(directions(d))}" target="_blank" rel="noopener">Directions {ico("arrow")}</a><span class="fu-km" hidden></span></div></li>')

def dealers():
    opts = ''.join(f'<option>{e(a)}</option>' for a in AREAS)
    tools = (f'<div class="fu-tools"><label class="fu-search">{ico("search")}<span class="sr-only">Search dealers</span>'
             f'<input id="fuQ" type="search" placeholder="Search by area, name or street" autocomplete="off"></label>'
             f'<div class="fu-seg" role="group" aria-label="Platform"><button type="button" data-b="all" aria-pressed="true">All</button><button type="button" data-b="beIN" aria-pressed="false">beIN</button><button type="button" data-b="OSN" aria-pressed="false">OSN</button></div>'
             f'<label class="fu-sel"><span class="sr-only">Area</span><select id="fuArea"><option value="">All areas</option>{opts}</select></label>'
             f'<button type="button" class="op-btn line fu-near" id="fuNear">{ico("pin")}<span>Near me</span></button></div>'
             f'<div class="fu-bar"><span id="fuCount" aria-live="polite">{len(DEAL)} / {len(DEAL)}</span><span id="fuGeo" class="fu-geo" role="status"></span><button type="button" class="fu-reset" id="fuReset" hidden>Clear filters</button></div>')
    first = next(d for d in DEAL if d.get('ll'))
    lst = ''.join(item(d) for d in DEAL)
    body = (f'<div class="fu-layout"><ul class="fu-list" id="fuList">{lst}<li class="fu-more-li" id="fuMoreLi" hidden><button type="button" class="op-btn line" id="fuMore">Show all dealers</button></li><li class="fu-empty" id="fuEmpty" hidden>No dealer matches your search. Try another area, or call <a href="tel:16162">16162</a>.</li></ul>'
            f'<div class="fu-map"><iframe id="fuMap" title="Dealer location map" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="{e(embed(first))}"></iframe>'
            f'<p class="fu-map-cap" id="fuCap"><b>{e(first["name"])}</b> · {e(first["area"])}</p></div></div>')
    return section(sec_head('Authorised dealers', 'beIN and OSN', 'Subscribe, renew and buy receivers at authorised dealers across Greater Cairo. Search by area, filter by platform, or find the closest to you.', 'dealers.')
                   + tools + body + '<p class="fu-src">Dealer details as listed by CNE. Services can vary by dealer — call ahead to check.</p>', alt=True, sid='dealers')

def visit():
    items = [card('user', 'New subscription', 'Bring your <b>national ID</b>. We set up your package and book installation.'),
             card('card', 'Renewal or upgrade', 'Bring your <b>smartcard number</b> — it’s on the card inside your receiver.'),
             card('tv', 'Receiver problems', 'Bring the receiver and smartcard, or try re-tuning first with our <a href="services.html#tuning">tuning guide</a>.'),
             card('chat', 'Can’t come in?', 'Order online, message us on WhatsApp, or call — most requests don’t need a visit.', 'contact.html', 'Contact options')]
    return section(sec_head('Before you visit', 'Bring the', 'A few things make your visit quicker.', 'right things.') + f'<div class="op-cards fu-four">{"".join(items)}</div>')

JS = '''<script>
(function(){
  var items = [].slice.call(document.querySelectorAll('.fu-item')), map = document.getElementById('fuMap'), cap = document.getElementById('fuCap');
  var q = document.getElementById('fuQ'), area = document.getElementById('fuArea'), count = document.getElementById('fuCount'), geo = document.getElementById('fuGeo');
  var empty = document.getElementById('fuEmpty'), reset = document.getElementById('fuReset'), list = document.getElementById('fuList');
  var st = {b:'all'}, me = null, TOTAL = items.length, open = false, mq = window.matchMedia('(max-width:980px)');
  var moreLi = document.getElementById('fuMoreLi'), LIMIT = 8;
  function norm(s){ return (s || '').toLowerCase().trim(); }
  function apply(){
    var t = norm(q.value), a = area.value, n = 0;
    var cap = (mq.matches && !open) ? LIMIT : 1e9, shown = 0;
    items.forEach(function(li){
      var ok = (!t || li.dataset.q.indexOf(t) > -1 || norm(li.textContent).indexOf(t) > -1) && (!a || li.querySelector('.fu-area').textContent === a) && (st.b === 'all' || li.dataset.brands.indexOf(st.b) > -1);
      if(ok) n++;
      li.hidden = !ok || shown >= cap; if(!li.hidden) shown++;
    });
    moreLi.hidden = shown >= n;
    if(!moreLi.hidden) document.getElementById('fuMore').textContent = 'Show all {n} dealers'.replace('{n}', n);
    count.textContent = (me ? 'Showing {n} of {total} dealers, nearest first' : 'Showing {n} of {total} dealers').replace('{n}', n).replace('{total}', TOTAL);
    empty.hidden = n > 0; reset.hidden = !(t || a || st.b !== 'all'); list.scrollTop = 0;
  }
  function show(li, scroll){
    items.forEach(function(x){ x.classList.toggle('on', x === li); });
    map.src = li.dataset.map;
    cap.innerHTML = '<b>' + li.querySelector('h3').textContent + '</b> · ' + li.querySelector('.fu-area').textContent;
    if(scroll && window.matchMedia('(max-width:980px)').matches) map.scrollIntoView({behavior:'smooth', block:'center'});
  }
  list.addEventListener('click', function(e){ var b = e.target.closest('.fu-show-btn'); if(b) show(b.closest('.fu-item'), true); });
  document.getElementById('fuMore').addEventListener('click', function(){ open = true; apply(); });
  mq.addEventListener && mq.addEventListener('change', apply);
  q.addEventListener('input', apply); area.addEventListener('change', apply);
  document.querySelector('.fu-seg').addEventListener('click', function(e){
    var b = e.target.closest('button'); if(!b) return; st.b = b.dataset.b;
    this.querySelectorAll('button').forEach(function(x){ x.setAttribute('aria-pressed', x === b); }); apply();
  });
  reset.addEventListener('click', function(){ q.value = ''; area.value = ''; st.b = 'all';
    document.querySelectorAll('.fu-seg button').forEach(function(x){ x.setAttribute('aria-pressed', x.dataset.b === 'all'); }); apply(); });
  function km(a, b, c, d){ var R = 6371, r = Math.PI / 180, x = (c - a) * r, y = (d - b) * r;
    var h = Math.sin(x/2) * Math.sin(x/2) + Math.cos(a*r) * Math.cos(c*r) * Math.sin(y/2) * Math.sin(y/2); return 2 * R * Math.asin(Math.sqrt(h)); }
  function near(){
    if(!navigator.geolocation){ geo.textContent = 'Your browser can’t share your location — pick your area instead.'; return; }
    geo.textContent = 'Finding your location…';
    navigator.geolocation.getCurrentPosition(function(p){
      me = [p.coords.latitude, p.coords.longitude];
      items.forEach(function(li){
        var s = li.querySelector('.fu-km');
        if(li.dataset.lat){ li._d = km(me[0], me[1], +li.dataset.lat, +li.dataset.lng); s.textContent = li._d < 1 ? '{n} m away'.replace('{n}', Math.round(li._d * 1000)) : '{n} km away'.replace('{n}', li._d.toFixed(1)); s.hidden = false; }
        else { li._d = 1e9; s.hidden = true; }
      });
      items.sort(function(a, b){ return a._d - b._d; }).forEach(function(li){ list.insertBefore(li, empty); });
      geo.textContent = ''; apply();
      var firstVis = items.filter(function(li){ return !li.hidden; })[0]; if(firstVis) show(firstVis, false);
      document.getElementById('dealers').scrollIntoView({behavior:'smooth'});
    }, function(){ geo.textContent = 'We couldn’t get your location. Allow location access, or choose your area from the list.'; }, {enableHighAccuracy:false, timeout:10000, maximumAge:600000});
  }
  document.getElementById('fuNear').addEventListener('click', near);
  document.querySelectorAll('[data-near-link]').forEach(function(a){ a.addEventListener('click', function(){ near(); }); });
  apply();
  if(items[0]) items.filter(function(li){ return li.dataset.lat; })[0].classList.add('on');
})();
</script>'''

def build():
    head, foot = shell(['offer.css', 'about.css', 'findus.css'])
    head = set_meta(head, 'Find Us — Cable Network Egypt',
                    f'Find a CNE showroom or one of {len(DEAL)} authorised beIN and OSN dealers across Greater Cairo: addresses, phone numbers, maps and directions.')
    foot = foot.replace('</body>', JS + '\n</body>', 1)
    return head + '<main id="top">\n' + hero() + showrooms() + dealers() + visit() + '\n</main>' + foot

REGIONS = [('East Cairo & Heliopolis', ['Heliopolis', 'Nasr City', 'Almazza', 'Ain Shams', 'El Salam City', 'Qebaa', 'Hadayek El Qobbah', 'Abbassia']),
           ('Central Cairo', ['Downtown', 'Attaba', 'El Sayeda Zainb', 'Zamalek', 'Shubra']),
           ('Maadi, Mokattam & Helwan', ['Maadi', 'Zahraa Al Maadi', 'Mokattam', 'Helwan']),
           ('New Cairo & new cities', ['New Cairo', 'El Rehab', 'Madinty', 'El Shorouk', 'Golf City Obour'])]

def loc_js():
    """assets/locations.js: shared by the home "Find us" section and the floating showroom finder."""
    missing = set(AREAS) - {a for _, al in REGIONS for a in al}
    assert not missing, f'areas without a region: {missing}'
    def pt(d, kind):
        return dict(id=d['id'], kind=kind, name=d['name'], area=d['area'], address=d['address'], phones=d.get('phones', [])[:3],
                    brands=d.get('brands', ['beIN', 'OSN']), ll=d.get('ll'), hours=d.get('hours', ''), q=(f'{d["ll"][0]},{d["ll"][1]}' if d.get('ll') else f'{d["address"]}, {d["area"]}, Cairo, Egypt'),
                    dir=directions(d))
    regions = [dict(name='CNE showrooms', points=[pt(x, 'showroom') for x in SHOW])]
    for name, areas in REGIONS:
        regions.append(dict(name=name, points=[pt(d, 'dealer') for a in areas for d in DEAL if d['area'] == a]))
    (ROOT / 'assets' / 'locations.js').write_text('/* generated by tools/build_findus_page.py from tools/data/locations.json */\nwindow.CNE_LOC=' +
        json.dumps(dict(regions=regions), ensure_ascii=False, separators=(',', ':')) + ';\n', encoding='utf-8')

if __name__ == '__main__':
    loc_js()
    (ROOT / 'find-us.html').write_text(build(), encoding='utf-8')
    print('wrote find-us.html')
