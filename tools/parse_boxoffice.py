#!/usr/bin/env python3
"""Refresh the beIN BOX OFFICE movie list shown on services.html (#box-office).
Reads CNE's Pay Per View page (https://www.cne-eg.com/payperview.aspx, updated by CNE every Thursday),
writes tools/data/boxoffice.json and downloads the posters into services/boxoffice/.
Usage (from the repo root):
  python3 tools/parse_boxoffice.py              # fetch the live page
  python3 tools/parse_boxoffice.py saved.html   # or use a saved copy
then:  python3 tools/build_services_page.py
To edit the list by hand instead, change tools/data/boxoffice.json (same fields) and rebuild."""
import sys, re, json, html, pathlib, datetime, urllib.request
ROOT = pathlib.Path(__file__).resolve().parent.parent
URL = 'https://www.cne-eg.com/payperview.aspx'
UA = {'User-Agent': 'Mozilla/5.0'}

def get(u): return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=30).read()
def text(x): return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', x))).strip()
def iso(d): return datetime.datetime.strptime(d.strip(), '%d-%m-%Y').date().isoformat()

def poster(url, name):
    """Download a poster and save it as a WebP up to 900px wide (falls back to the original file without Pillow)."""
    raw = get(url)
    try:
        import io
        from PIL import Image
        im = Image.open(io.BytesIO(raw)).convert('RGB')
        im.thumbnail((900, 1350))
        out = ROOT / 'services' / 'boxoffice' / (name + '.webp'); im.save(out, 'WEBP', quality=80)
    except ImportError:
        out = ROOT / 'services' / 'boxoffice' / (name + (pathlib.Path(url).suffix or '.jpg')); out.write_bytes(raw)
    return out.relative_to(ROOT).as_posix()

def main():
    s = pathlib.Path(sys.argv[1]).read_text(encoding='utf-8', errors='ignore') if len(sys.argv) > 1 else get(URL).decode('utf-8', 'ignore')
    s = s[:s.find('id="showLink"')] if 'id="showLink"' in s else s
    panels = re.split(r'<img src="uploads/BO_(\d)-2\.png"', s)[1:]
    for old in (ROOT / 'services' / 'boxoffice').glob('bo[0-9]*'): old.unlink()
    out = []
    for ch, body in zip(panels[::2], panels[1::2]):
        main_ = re.search(r"(?s)main-movie-header\" style=\"background: url\('([^']+)'\).*?class=\"movie-title\">(.*?)</h3>(.*?)(?=ComingSoonBox|$)", body)
        if main_:
            img, title, rest = main_.groups(); title = text(title)
            about = text(re.search(r'(?s)<legend class="the-legend"><span class="labelpanel">About</span></legend>\s*<div class="row">(.*?)</div>', rest).group(1))
            info = {text(k).lower(): text(v) for k, v in re.findall(r'(?s)<label>(.*?)</label>\s*<span>(.*?)</span>', rest)}
            parts = dict(re.findall(r'(About|Director|Writers|Stars)\s*:\s*(.*?)(?=\s*(?:Director|Writers|Stars)\s*:|$)', about))
            slug = re.sub(r'[^a-z0-9]+', '-', title.lower()).strip('-')
            out.append(dict(status='now', channel=f'BOX OFFICE {ch}', title=title, start=iso(info['start date']),
                            about=parts.get('About', about).strip(), director=parts.get('Director', '').strip(),
                            stars=[x.strip() for x in parts.get('Stars', '').split(' - ') if x.strip()],
                            genres=[g.strip() for g in info.get('genres', '').split(',') if g.strip()],
                            rating=info.get('category', ''), duration=info.get('duration', ''), released=info.get('released', ''),
                            poster=poster(img, f'bo{ch}-{slug}')))
        soon = body[body.find('ComingSoonBox'):] if 'ComingSoonBox' in body else ''
        for img, d in (re.findall(r"(?s)class=\"movie-header\" style=\"background: url\('([^']+)'\).*?<label>Start date</label>\s*<span>(.*?)</span>", soon)):
            out.append(dict(status='soon', channel=f'BOX OFFICE {ch}', title='', start=iso(d)))   # poster on cne-eg.com is a placeholder
    data = dict(source=URL, updated=datetime.date.today().isoformat(), movies=out)
    prev = ROOT / 'tools' / 'data' / 'boxoffice.json'
    if prev.exists(): data['schedule'] = json.loads(prev.read_text(encoding='utf-8')).get('schedule', [])
    (ROOT / 'tools' / 'data' / 'boxoffice.json').write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding='utf-8')
    for m in out: print(m['status'], m['channel'], m['start'], m['title'], m.get('poster', ''))

if __name__ == '__main__':
    main()
