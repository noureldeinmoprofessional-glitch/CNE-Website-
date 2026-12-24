#!/usr/bin/env python3
"""Build news.html + one page per story (news-<slug>.html) from tools/data/news.json (CNE's news from
https://www.cne-eg.com/news/, parsed by tools/parse_news.py), and the "News" section of index.html
(between <!-- NEWS:START --> and <!-- NEWS:END -->), with the YouTube block from tools/data/youtube.json.
Run from the repo root:  python3 tools/build_news_pages.py"""
import sys, re, json, pathlib, datetime, urllib.parse
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from build_offer_pages import ROOT, ico, e, ext, btn, sec_head, section, shell, set_meta

NEWS = json.loads((ROOT / 'tools/data/news.json').read_text(encoding='utf-8'))
YT = json.loads((ROOT / 'tools/data/youtube.json').read_text(encoding='utf-8'))
AR = re.compile('[\u0600-\u06FF]')
ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
PLAY = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M8 5.5v13a1 1 0 0 0 1.5.86l10.6-6.5a1 1 0 0 0 0-1.72L9.5 4.64A1 1 0 0 0 8 5.5z"/></svg>'
YTLOGO = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M23 7.2a3 3 0 0 0-2.1-2.1C19 4.6 12 4.6 12 4.6s-7 0-8.9.5A3 3 0 0 0 1 7.2 31 31 0 0 0 .5 12a31 31 0 0 0 .5 4.8 3 3 0 0 0 2.1 2.1c1.9.5 8.9.5 8.9.5s7 0 8.9-.5a3 3 0 0 0 2.1-2.1 31 31 0 0 0 .5-4.8 31 31 0 0 0-.5-4.8zM9.7 15.1V8.9L15.5 12z"/></svg>'

def page(n): return f'news-{n["slug"]}.html'
def d_long(iso): d = datetime.date.fromisoformat(iso); return f'{d.day} {d:%B %Y}'
def d_short(iso): d = datetime.date.fromisoformat(iso); return f'{d.day} {d:%b %Y}'
def lang(t): return ' lang="ar" dir="rtl"' if AR.search(t) else ''
def summary(n, k=170):
    t = n['lead'] or (n['body'] or [''])[0]
    return t if len(t) <= k else t[:k].rsplit(' ', 1)[0] + '…'

def card(n, cls='nw-card', home=False):
    """Home cards reuse the existing .art markup so they keep the home page look."""
    if home:
        return (f'<article class="art rv-up"><a class="art-media" href="{page(n)}" tabindex="-1" aria-hidden="true"><img src="{n["image"]}" alt="" width="350" height="260" loading="lazy" decoding="async"><span class="art-cat">{e(n["category"])}</span></a>'
                f'<div class="art-body"><div class="art-meta"><time datetime="{n["date"]}">{d_short(n["date"])}</time></div>'
                f'<h3{lang(n["title"])}><a href="{page(n)}">{e(n["title"])}</a></h3><p{lang(summary(n))}>{e(summary(n, 150))}</p>'
                f'<a href="{page(n)}" class="art-more">Read the story {ARROW}</a></div></article>')
    return (f'<article class="{cls}" data-cat="{e(n["category"])}"><a class="nw-media" href="{page(n)}" tabindex="-1" aria-hidden="true"><img src="{n["image"]}" alt="" width="350" height="260" loading="lazy" decoding="async"></a>'
            f'<div class="nw-body"><div class="nw-meta"><span class="nw-cat">{e(n["category"])}</span><time datetime="{n["date"]}">{d_long(n["date"])}</time></div>'
            f'<h3{lang(n["title"])}><a href="{page(n)}">{e(n["title"])}</a></h3><p{lang(summary(n))}>{e(summary(n))}</p>'
            f'<span class="nw-more">Read the story {ARROW}</span></div></article>')

def yt_block(title_tag='h3'):
    v = YT['videos']; f = v[0]
    thumb = lambda x: f'https://i.ytimg.com/vi/{x["id"]}/hqdefault.jpg'
    side = ''.join(f'<button type="button" class="yt-item" data-yt="{x["id"]}" data-title="{e(x["title"])}"><span class="yt-thumb"><img src="{thumb(x)}" alt="" width="480" height="360" loading="lazy" decoding="async"><i>{PLAY}</i></span>'
                   f'<span class="yt-it"{lang(x["title"])}>{e(x["title"])}</span></button>' for x in v[1:])
    return (f'<div class="yt">'
            f'<div class="yt-head"><span class="yt-logo">{YTLOGO}</span><div><{title_tag} class="yt-h">Watch on our YouTube channel</{title_tag}><p>Tuning walkthroughs, offers and what’s on — straight from CNE.</p></div>'
            f'<a class="yt-sub" href="{YT["channel"]}?sub_confirmation=1"{ext("https://")}>{YTLOGO}<span>Subscribe</span></a></div>'
            f'<div class="yt-grid"><div class="yt-main"><div class="yt-frame" id="ytFrame"><button type="button" class="yt-play" data-yt="{f["id"]}" data-title="{e(f["title"])}" aria-label="Play: {e(f["title"])}">'
            f'<img src="https://i.ytimg.com/vi/{f["id"]}/hqdefault.jpg" alt="" width="480" height="360" loading="lazy" decoding="async"><i>{PLAY}</i></button></div>'
            f'<p class="yt-now" id="ytNow"{lang(f["title"])}>{e(f["title"])}</p></div>'
            f'<div class="yt-side">{side}<a class="yt-all" href="{YT["channel"]}/videos"{ext("https://")}>All videos on YouTube {ARROW}</a></div></div></div>')

# ---------------- news.html ----------------
def news_index():
    feat, rest = NEWS[0], NEWS[1:]
    cats = []
    for n in NEWS:
        if n['category'] not in cats: cats.append(n['category'])
    chips = '<button type="button" class="nw-chip on" data-c="" aria-pressed="true">All news</button>' + ''.join(
        f'<button type="button" class="nw-chip" data-c="{e(c)}" aria-pressed="false">{e(c)}</button>' for c in cats)
    hero = (f'<section class="nw-hero"><div class="wrap">'
            f'<nav class="op-crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span>/</span><b aria-current="page">News</b></nav>'
            f'<span class="eyebrow">Latest news</span><h1 class="ab-title">News from <span>CNE.</span></h1>'
            f'<p class="ab-lead">Company announcements, campaigns against TV piracy and what’s happening at Cable Network Egypt.</p>'
            f'<article class="nw-feat"><a class="nw-feat-media" href="{page(feat)}" tabindex="-1" aria-hidden="true"><img src="{feat["image"]}" alt="" width="350" height="260" loading="eager" decoding="async"></a>'
            f'<div class="nw-feat-body"><div class="nw-meta"><span class="nw-cat">{e(feat["category"])}</span><time datetime="{feat["date"]}">{d_long(feat["date"])}</time><span class="nw-new">Latest</span></div>'
            f'<h2{lang(feat["title"])}><a href="{page(feat)}">{e(feat["title"])}</a></h2><p{lang(feat["lead"])}>{e(summary(feat, 320))}</p>'
            f'{btn("Read the story", page(feat), "red")}</div></article></div></section>')
    grid = section(f'<div class="nw-tools"><h2 class="op-h2">All <span>stories.</span></h2><div class="nw-chips" role="group" aria-label="Filter by topic">{chips}</div></div>'
                   f'<div class="nw-grid" id="nwGrid">{"".join(card(n) for n in rest)}</div>'
                   f'<p class="nw-empty" id="nwEmpty" hidden>No other stories in this topic yet.</p>', sid='stories')
    yt = section(yt_block('h2'), alt=True, sid='youtube')
    js = '''<script>
(function(){
  var chips = document.querySelectorAll('.nw-chip'), cards = document.querySelectorAll('#nwGrid .nw-card'), empty = document.getElementById('nwEmpty');
  chips.forEach(function(c){ c.addEventListener('click', function(){
    chips.forEach(function(x){ var on = x === c; x.classList.toggle('on', on); x.setAttribute('aria-pressed', on); });
    var n = 0; cards.forEach(function(k){ var ok = !c.dataset.c || k.dataset.cat === c.dataset.c; k.hidden = !ok; if(ok) n++; });
    empty.hidden = n > 0;
  }); });
})();
</script>'''
    head, foot = shell(['offer.css', 'about.css', 'news.css'])
    head = set_meta(head, 'News — Cable Network Egypt', 'The latest news from Cable Network Egypt (CNE): company announcements, anti-piracy campaigns and more, plus videos from the CNE YouTube channel.')
    return head + '<main id="top">\n' + hero + grid + yt + '\n</main>' + foot.replace('</body>', js + '\n</body>', 1)

# ---------------- story pages ----------------
def story_body(n):
    out, ul = [], []
    lines = []
    for p in n['body']:
        lines += [x.strip() for x in re.split(r'\s(?=\*\s)', p) if x.strip()]
    def flush():
        if ul: out.append('<ul>' + ''.join(f'<li>{e(x)}</li>' for x in ul) + '</ul>'); ul.clear()
    for t in lines:
        if t.startswith('- '): ul.append(t[2:].strip()); continue
        flush()
        if t.startswith('*'):
            h = t.strip('* ').rstrip('*').strip()
            head, _, tail = h.partition(':')
            out.append(f'<h3>{e(head.strip())}</h3>' + (f'<p>{e(tail.strip())}</p>' if tail.strip() else ''))
        else: out.append(f'<p>{e(t)}</p>')
    flush()
    return ''.join(out)

def story(i, n):
    more = [x for x in NEWS if x is not n][:3]
    rtl = lang(n['title'])
    art = (f'<section class="nw-story"><div class="wrap nw-story-wrap">'
           f'<nav class="op-crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span>/</span><a href="news.html">News</a><span>/</span><b aria-current="page">{e(n["category"])}</b></nav>'
           f'<article class="nw-art"{rtl}><div class="nw-meta"><span class="nw-cat">{e(n["category"])}</span><time datetime="{n["date"]}">{d_long(n["date"])}</time></div>'
           f'<h1 class="nw-title">{e(n["title"])}</h1>'
           f'<figure class="nw-fig"><img src="{n["image"]}" alt="" width="350" height="260" loading="eager" decoding="async"></figure>'
           + (f'<p class="nw-lead">{e(n["lead"])}</p>' if n['lead'] else '') + story_body(n) +
           f'</article>'
           f'<div class="nw-share"><span>Share</span><a class="nw-sh" href="https://wa.me/?text={urllib.parse.quote(n["title"])}%20" data-share="wa"{ext("https://")}>{ico("chat")}WhatsApp</a>'
           f'<a class="nw-sh" href="https://www.facebook.com/sharer/sharer.php?u=" data-share="fb"{ext("https://")}>Facebook</a>'
           f'<button type="button" class="nw-sh" data-share="copy">{ico("file")}<span>Copy link</span></button></div>'
           f'<div class="op-cta">{btn("All news", "news.html", "line", "arrow")}</div></div></section>')
    more_sec = section(sec_head('More news', 'Keep', '', 'reading.') + f'<div class="nw-grid">{"".join(card(x) for x in more)}</div>', alt=True)
    js = '''<script>
(function(){
  var u = location.href.split('#')[0];
  document.querySelectorAll('[data-share]').forEach(function(a){
    if(a.dataset.share === 'wa') a.href += encodeURIComponent(u);
    if(a.dataset.share === 'fb') a.href += encodeURIComponent(u);
    if(a.dataset.share === 'copy') a.addEventListener('click', function(){
      var l = a.querySelector('span'); function ok(){ l.textContent = 'Copied!'; setTimeout(function(){ l.textContent = 'Copy link'; }, 1800); }
      if(navigator.clipboard) navigator.clipboard.writeText(u).then(ok, function(){ prompt('Copy this link:', u); }); else prompt('Copy this link:', u);
    });
  });
})();
</script>'''
    head, foot = shell(['offer.css', 'about.css', 'news.css'])
    head = set_meta(head, f'{n["title"]} — CNE News', summary(n, 155))
    return head + '<main id="top">\n' + art + more_sec + '\n</main>' + foot.replace('</body>', js + '\n</body>', 1)

# ---------------- home section ----------------
def home_section():
    return ('<!-- NEWS:START -->\n<section class="sec art-sec" id="articles">\n  <div class="wrap">\n    <div class="art-top">\n'
            '      <div class="sec-head" style="margin-bottom:0">\n        <span class="eyebrow rv">News &amp; videos</span>\n'
            '        <h2 class="h2"><span class="ln" data-split>Latest from</span><span class="ln" data-split data-red>CNE.</span></h2>\n'
            '        <p class="lead rv" style="margin-top:22px">Company news, our campaigns against TV piracy, and videos from the CNE YouTube channel.</p>\n      </div>\n'
            f'      <a href="news.html" class="art-all rv">All news\n        {ARROW}</a>\n    </div>\n'
            f'    <div class="art-grid">{"".join(card(n, home=True) for n in NEWS[:3])}</div>\n'
            f'    <div class="home-yt rv-up">{yt_block()}</div>\n  </div>\n</section>\n<!-- NEWS:END -->')

def splice_home():
    p = ROOT / 'index.html'; s = p.read_text(encoding='utf-8')
    if '<!-- NEWS:START -->' in s:
        s = re.sub(r'(?s)<!-- NEWS:START -->.*?<!-- NEWS:END -->', lambda m: home_section(), s, count=1)
    else:
        a = s.index('<!-- ============ ARTICLES ============ -->'); a = s.index('\n', a) + 1
        b = s.index('<!-- ============ SELF SERVICE ============ -->')
        s = s[:a] + home_section() + '\n\n' + s[b:]
    p.write_text(s, encoding='utf-8')

if __name__ == '__main__':
    (ROOT / 'news.html').write_text(news_index(), encoding='utf-8')
    for i, n in enumerate(NEWS): (ROOT / page(n)).write_text(story(i, n), encoding='utf-8')
    splice_home()
    print(f'wrote news.html, {len(NEWS)} story pages, home news section')
