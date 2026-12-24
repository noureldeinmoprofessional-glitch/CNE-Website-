#!/usr/bin/env python3
"""One-off: turn saved cne-eg.com dealer pages into tools/data/locations.json.
Usage: python3 tools/parse_locations.py <dir>   (dir holds dealers_bein_aspx.html, dealers_osn_aspx.html
and d<ID>.html = /dealers/dealer-details.aspx?id=<ID>). Needs bs4. Showrooms are written by hand below
(from /cne-showrooms/, coordinates from its Google Maps embeds)."""
import sys, re, json, html, pathlib
from bs4 import BeautifulSoup
D = pathlib.Path(sys.argv[1]); OUT = pathlib.Path(__file__).resolve().parent / 'data' / 'locations.json'

def dms(s):
    m = re.findall(r'(\d+)°(\d+)\'([\d.]+)"?([NSEW])', s)
    if len(m) != 2: return None
    v = [int(a) + int(b) / 60 + float(c) / 3600 for a, b, c, _ in m]
    return round(v[0], 6), round(v[1], 6)

def coords(f):
    s = (D / f).read_text(encoding='utf-8', errors='ignore')
    vals = [html.unescape(re.search(rf'id="HiddenField{i}" value="([^"]*)"', s).group(1)).strip() for i in (1, 2)]
    a, b = vals; link = next((v for v in vals if v.startswith('http')), '')
    ll = None
    try: ll = (float(a), float(b))
    except ValueError:
        m = re.search(r'@?(-?\d+\.\d+),\s*(-?\d+\.\d+)', a)
        if m: ll = (float(m.group(1)), float(m.group(2)))
        else: ll = dms(a)
    if ll and not (29.5 < ll[0] < 31.5 and 30.5 < ll[1] < 32.5): ll = None
    return ([round(ll[0], 6), round(ll[1], 6)] if ll else None), link

def rows(f, brand):
    s = BeautifulSoup((D / f).read_text(encoding='utf-8', errors='ignore'), 'html.parser')
    for tr in s.select('table tr'):
        td = [re.sub(r'\s+', ' ', x.get_text(' ', strip=True)) for x in tr.find_all('td')]
        a = tr.find('a', href=re.compile('dealer-details'))
        if len(td) < 5 or not a: continue
        did = re.search(r'id=(\d+)', a['href']).group(1)
        ll, link = coords(f'd{did}.html')
        phones = re.findall(r'\b0\d{8,10}\b', td[4])
        yield dict(city=td[0], area=td[1].strip().replace('zamalek', 'Zamalek').replace('Down Town', 'Downtown'), name=td[2].strip(), address=td[3], phones=phones, ll=ll, map=link, brand=brand)

merged = {}
for f, brand in [('dealers_bein_aspx.html', 'beIN'), ('dealers_osn_aspx.html', 'OSN')]:
    for r in rows(f, brand):
        k = (r['name'].lower(), r['area'].lower(), (r['phones'] or [r['address']])[0])
        if k in merged:
            m = merged[k]
            if brand not in m['brands']: m['brands'].append(brand)
            m['ll'] = m['ll'] or r['ll']; m['map'] = m['map'] or r['map']
            m['phones'] = m['phones'] or r['phones']
        else:
            r['brands'] = [brand]; del r['brand']; merged[k] = r
dealers = sorted(merged.values(), key=lambda r: (r['area'], r['name']))
for i, r in enumerate(dealers, 1): r['id'] = f'd{i}'
showrooms = [
    dict(id='s1', name='Maadi Branch', area='Maadi', city='Cairo', address='3, 262 Street, Gazayer Square, Maadi, Cairo',
         hours='Daily, 9:00 am – 9:00 pm', email='info@cne-eg.com', ll=[29.973783, 31.277316]),
    dict(id='s2', name='Mohandessin Branch', area='Mohandessin', city='Giza', address='1 Gamet El Dowal El Arabia St., Mohandessin',
         hours='Daily, 9:00 am – 9:00 pm', email='info@cne-eg.com', ll=[30.0593177, 31.2072225]),
]
OUT.write_text(json.dumps(dict(source='https://www.cne-eg.com/cne-showrooms/ , /dealers/bein.aspx , /dealers/osn.aspx',
                               showrooms=showrooms, dealers=dealers), ensure_ascii=False, indent=1), encoding='utf-8')
print(len(dealers), 'dealers;', sum(1 for d in dealers if d['ll']), 'with coordinates;',
      sum(1 for d in dealers if len(d['brands']) == 2), 'both brands;', len({d['area'] for d in dealers}), 'areas')
