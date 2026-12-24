#!/usr/bin/env python3
"""One-off: turn saved copies of https://www.cne-eg.com/news/ (list.html) and its story pages (d<i>.html) into
tools/data/news.json and copy the story images into news/.
Usage: python3 tools/parse_news.py <folder with list.html, d<i>.html, img<i>.*>"""
import sys, re, json, html, shutil, pathlib, datetime
SRC = pathlib.Path(sys.argv[1]); ROOT = pathlib.Path(__file__).resolve().parent.parent
CAT = {'arrest': 'Anti-piracy', 'crackdown': 'Anti-piracy', 'prizes': 'Community', 'موردين': 'Suppliers', 'excellence': 'Company'}
SLUG = {5: 'cne-new-suppliers-2026', 6: 'dakahlia-arrest-unlicensed-broadcasting-equipment'}

def text(x): return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', x))).replace('\u00a0', ' ').strip()

def body(i):
    f = SRC / f'd{i}.html'
    if not f.exists(): return []
    s = f.read_text(encoding='utf-8', errors='ignore')
    sec = re.search(r'(?s)<section class=["\']col-lg-9.*?</section>', s).group(0)
    sec = re.sub(r'(?s)^.*?<h2.*?</h2>', '', sec, count=1)          # drop title
    sec = re.sub(r'(?is)<(br\s*/?|/p|/div|/li|/h\d|p\b[^>]*|li\b[^>]*)>', '\n', sec)
    out, seen = [], set()
    for line in re.sub(r'<[^>]+>', '', sec).split('\n'):
        t = re.sub(r'\s+', ' ', html.unescape(line)).replace('\u00a0', ' ').strip()
        if not t or t in seen or re.match(r'^(Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday) \d', t): continue
        if t in ('.', ':', '،') and out: out[-1] += t; continue
        seen.add(t); out.append(t)
    # join fragments that the old CMS split mid-sentence
    merged = []
    for t in out:
        if merged and (t[0] in '.,:،' or (not merged[-1].endswith(('.', ':', '!', '؟')) and not merged[-1].startswith('-') and not t.startswith('-'))):
            merged[-1] = (merged[-1] + ('' if t[0] in '.,:،' else ' ') + t).strip()
        else: merged.append(t)
    return merged

s = (SRC / 'list.html').read_text(encoding='utf-8', errors='ignore')
items = []
for i, a in enumerate(re.findall(r"(?s)<article class='m_bottom_20 clearfix'>(.*?)</article>", s)):
    href = re.search(r"href='([^']+)'", a).group(1); img = re.search(r"<img src='([^']+)'", a).group(1)
    title = text(re.search(r'(?s)<h4.*?</h4>', a).group(0))
    ps = re.findall(r"(?s)<p class='[^']*'>(.*?)</p>", a)
    date = datetime.datetime.strptime(text(ps[0]).split(', ', 1)[1], '%B %d, %Y').date().isoformat()
    lead = text(ps[1]) if len(ps) > 1 else ''
    slug = SLUG.get(i) or href.strip('/').split('/')[-1]
    ext = pathlib.Path(img).suffix.replace('jpeg', 'jpg')
    shutil.copy(next(SRC.glob(f'img{i}.*')), ROOT / 'news' / f'{slug}{ext}')
    cat = next((v for k, v in CAT.items() if k in title.lower()), 'News')
    b = [p for p in body(i) if p != lead and p != title]
    items.append(dict(slug=slug, title=title, date=date, category=cat, image=f'news/{slug}{ext}', lead=lead, body=b,
                      lang='ar' if re.search('[\u0600-\u06FF]', title) else 'en', source='https://www.cne-eg.com' + href if '?' not in href else ''))
(ROOT / 'tools/data/news.json').write_text(json.dumps(items, ensure_ascii=False, indent=1), encoding='utf-8')
for it in items: print(it['date'], it['category'], it['slug'][:50], len(it['body']), '|', (it['body'] or [''])[0][:80])
