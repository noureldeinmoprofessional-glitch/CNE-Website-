#!/usr/bin/env python3
"""Build about.html. Content from https://www.cne-eg.com/about-us/ ;
shell (header/footer) and components shared with tools/build_offer_pages.py.
Run from the repo root:  python3 tools/build_about_page.py
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from build_offer_pages import ROOT, OLD, ico, e, btn, sec_head, section, shell, set_meta

def H(s):  # escape helper for long copy
    return e(s)

# ---------------------------------------------------------------- content (faithful to the old page)
INTRO = ('CNE is a shareholding company established in 1991 by the Egyptian Radio & Television Union (ERTU) in cooperation with '
         'private sector shareholders. CNE Head Quarter based in Media Public Free Zone, Media Production City, 6th of October City, Giza, Egypt.')
MISSION_FULL = [
 'CABLE NETWORK EGYPT (CNE) distributes encrypted television and radio content represented by specialized television and radio channels of all kinds using various modern means of broadcasting and conditional access in accordance with the Egyptian legislation and media policies.',
 'Add to these, the required integrated services of supplying, installing, selling and maintaining decoding devices or any other devices and supplies, as well as providing the necessary sale, subscribing and supporting services to the subscriber residents inside the Arab Republic of Egypt to ensure the quality of dealing and the continuous and stable reception of distributed contents.',
 'These integrated services are provided through the company’s branches, distributors, authorized agents, other direct sales channels or through the direct commercial sale for groups in clubs, hotels, cafés, private residential communities, restaurants, companies, institutions, shops to ensure that the requirements of stakeholders / interested parties are fulfilled.']
VISION = ('We aspire to be the preferred partner for the owners of contents and specialized channels in distributing their content and channels '
          'using the latest technology and through our digital broadcasting platform, and also to be the preferred partner for viewers looking '
          'to watch these channels and contents, in order to continue to be the pioneer in our field at the local and regional level.')
VALUES = [
 ('zap', 'Innovation & excellence', 'Innovation and excellence are our continual targets.'),
 ('user', 'Our people’s knowledge', 'Knowledge and creativity of human resources are the guarantee that they will continue to participate with us.'),
 ('star', 'Clients come first', 'The clients and the stakeholders are the focus of our attention.'),
 ('shield', 'Quality & accountability', 'Quality and accountability are the pillars of performance.'),
 ('users', 'Team & family spirit', 'Working in a team and family spirit.'),
 ('check', 'Integrity & respect', 'Transparency, justice, integrity and respect for others are the foundation of dealing.'),
 ('briefcase', 'People & infrastructure', 'Maintaining good human resources and developed infrastructure are our concerns.')]
PARTNERS = [
 ('partners/bein-sports.svg', 'beIN', 'Sports, movies, series and kids — from the world’s biggest leagues and tournaments to the latest cinema.',
  [('ULTIMATE package', OLD + '/partners/bein/ultimate-package/'), ('PREMIUM package', OLD + '/partners/bein/premium-package/'),
   ('TOGETHER package', OLD + '/partners/bein/together-package/'), ('BASIC package', OLD + '/partners/bein/basic-package/'),
   ('Africa Cup of Nations PAMOJA 2027', 'offer-afcon-2027.html'), ('AFC Asian Cup Saudi Arabia 2027', OLD + '/partners/bein/afc-asian-cup-saudi-arabia-2027/')]),
 ('partners/osn.svg', 'OSN', 'Premium entertainment — the latest series, movies and Arabic and international channels.',
  [('EL-KUL', OLD + '/partners/osn/el-kul-premium/'), ('Alfa package', OLD + '/partners/osn/alfa-package/'), ('OSN Pinoy Plus Extra', OLD + '/partners/osn/osn-pinoy-plus-extra/')]),
 ('partners/sawa.svg', 'SAWA', 'Entertainment channels for the whole family, distributed in Egypt through CNE.', [])]
NEWS = [
 ('news-1', 'Anti-piracy', 'Two individuals arrested in Port Said for operating an unlicensed wireless TV broadcasting network', '/news/two-individuals-arrested-in-port-said-for-operating-an-unlicensed-wireless-tv-broadcasting-network/'),
 ('news-2', 'Anti-piracy', 'Continued crackdown on broadcast infringements and intellectual property violations', '/news/campaigns-to-combat-intellectual-property-rights-infringements/'),
 ('news-3', 'Community', 'CNE celebrates awarding prizes to the first 10 winners in its competition', '/news/cne-celebrates-awarding-prizes-to-the-first-10-winners-in-its-competition/'),
 ('news-4', 'Company', 'A step towards excellence', '/news/a-step-towards-excellence/')]

# ---------------------------------------------------------------- sections
def hero():
    strip = ''.join(f'<div><small>{e(a)}</small><b{" class=red" if r else ""}>{e(b)}</b><span>{e(c)}</span></div>' for a, b, c, r in [
        ('Established', '1991', 'More than three decades in Egypt', True),
        ('Founded by', 'ERTU', 'With private-sector shareholders', False),
        ('Content partners', '3 networks', 'beIN, OSN and SAWA', False),
        ('Headquarters', 'Media Production City', '6th of October City, Giza', False)])
    jump = ''.join(f'<a href="#{i}">{e(t)}</a>' for i, t in [('who', 'Who we are'), ('mission', 'Mission'), ('vision', 'Vision'), ('values', 'Values'), ('partners', 'Partners'), ('news', 'News')])
    return (f'<section class="ab-hero"><div class="wrap">'
            f'<nav class="op-crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span>/</span><b aria-current="page">About CNE</b></nav>'
            f'<div class="ab-hero-grid"><div><span class="eyebrow">About CNE</span>'
            f'<h1 class="ab-title">Bringing great TV to <span>every home in Egypt.</span></h1>'
            f'<p class="ab-lead">Cable Network Egypt distributes the region’s leading pay-TV channels — beIN, OSN and SAWA — and takes care of everything around them: receivers, installation, subscriptions and support.</p>'
            f'<div class="op-cta">{btn("Our mission", "#mission", "red", "arrow")}{btn("Contact us", "index.html#contact", "line", "phone")}</div></div>'
            f'<figure class="ab-visual"><img src="about/hero-family.webp" alt="A family cheering at a football match on TV in their Cairo living room" width="1800" height="1018" fetchpriority="high">'
            f'<div class="ab-badge"><i>{ico("calendar")}</i><span><b>Since 1991</b><small>Egypt’s pay-TV distributor</small></span></div>'
            f'<div class="ab-badge r"><i>{ico("tv")}</i><span><b style="font-size:1.1rem">beIN · OSN · SAWA</b><small>Distributed by CNE</small></span></div>'
            f'</figure></div>'
            f'<div class="ab-strip">{strip}</div>'
            f'<div class="ab-jump"><nav aria-label="On this page">{jump}</nav></div>'
            f'</div></section>')

def who():
    facts = ''.join(f'<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>' for a, b in [
        ('Company type', 'Shareholding company'), ('Established', '1991'),
        ('Founded by', 'Egyptian Radio & Television Union (ERTU), in cooperation with private-sector shareholders'),
        ('Headquarters', 'Media Public Free Zone, Media Production City, 6th of October City, Giza, Egypt')])
    return section('<div class="ab-split ab-anchor" id="who"><div>' + sec_head('Who we are', 'About Cable Network', '', 'Egypt.')
                   + f'<p class="op-sub" style="font-size:1.05rem;line-height:1.75">{H(INTRO)}</p><dl class="ab-facts">{facts}</dl></div>'
                   + f'<figure class="ab-media"><img src="about/cne-headquarters.webp" alt="CNE headquarters building" width="1280" height="960" loading="lazy">'
                   + f'<figcaption>{ico("pin")}CNE headquarters · Media Production City</figcaption></figure></div>')

def mission():
    pillars = [
        ('01', 'We distribute', 'Encrypted TV and radio content — specialized channels of all kinds — using modern broadcasting and conditional access, in line with Egyptian legislation and media policies.',
         ['Specialized TV channels', 'Radio channels', 'Conditional access']),
        ('02', 'We serve', 'Integrated services around every subscription: supplying, installing, selling and maintaining receivers, plus sales, subscription and support for subscribers living in Egypt.',
         ['Receivers', 'Installation', 'Maintenance', 'Subscriber support']),
        ('03', 'We reach', 'Through our branches, distributors, authorized agents and direct sales — and direct commercial sales for groups and businesses.',
         ['Clubs', 'Hotels', 'Cafés', 'Residential communities', 'Restaurants', 'Companies', 'Shops'])]
    ph = ''.join(f'<article class="ab-pillar"><span class="n">{n}</span><h3>{e(t)}</h3><p>{e(d)}</p>'
                 f'<div class="ab-tags">{"".join(f"<span>{e(x)}</span>" for x in tags)}</div></article>' for n, t, d, tags in pillars)
    full = ''.join(f'<p>{H(p)}</p>' for p in MISSION_FULL)
    head = ('<div class="ab-split flip"><div>' + sec_head('Our mission', 'What we do,', 'Our goal: quality service and continuous, stable reception of every channel we distribute.', 'every day.')
            + '</div><figure class="ab-media"><img src="about/mission-technician.webp" alt="A technician installing a satellite dish on a Cairo rooftop" width="1200" height="900" loading="lazy"></figure></div>')
    return section(f'<div class="ab-anchor" id="mission">{head}<div class="ab-pillars">{ph}</div>'
                   f'<details class="ab-more"><summary>Read the full mission statement {ico("arrow")}</summary><div>{full}</div></details></div>', alt=True)

def vision():
    goals = ''.join(f'<div>{ico(i)}<b>{e(t)}</b><span>{e(d)}</span></div>' for i, t, d in [
        ('tv', 'For channel owners', 'The preferred partner to distribute their content and channels.'),
        ('users', 'For viewers', 'The preferred partner for everyone who wants to watch these channels.'),
        ('trophy', 'For the region', 'Continuing to pioneer our field, locally and regionally.')])
    return (f'<section class="ab-vision ab-anchor" id="vision"><img src="about/vision-control-room.webp" alt="" width="1800" height="1350" loading="lazy"><div class="wrap">'
            f'<span class="eyebrow">Our vision</span>'
            f'<p class="ab-quote">To be the <em>preferred partner</em> — for the channels, and for the people who watch them.</p>'
            f'<p class="full">{H(VISION)}</p><div class="ab-vgoals">{goals}</div></div></section>')

def values():
    cards = [f'<article class="ab-value"><div class="top"><span class="op-ico">{ico(i)}</span><small>{n:02d}</small></div><h3>{e(t)}</h3><p>{e(d)}</p></article>'
             for n, (i, t, d) in enumerate(VALUES, 1)]
    cards.append('<div class="ab-value photo"><img src="about/values-team.webp" alt="CNE team members working together" width="1200" height="900" loading="lazy"></div>')
    return section('<div class="ab-anchor" id="values">' + sec_head('Core values', 'What we', 'Seven values that guide how we work with our customers, partners and each other.', 'stand for.')
                   + f'<div class="ab-values">{"".join(cards)}</div></div>')

def partners():
    out = []
    for logo, name, desc, links in PARTNERS:
        lis = ''.join(f'<li><a href="{e(h)}"{" target=_blank rel=noopener" if h.startswith("http") else ""}>{e(t)} {ico("arrow")}</a></li>' for t, h in links)
        out.append(f'<article class="ab-partner"><div class="logo"><img src="{logo}" alt="{e(name)}" width="180" height="52" loading="lazy"></div>'
                   f'<p>{e(desc)}</p>' + (f'<ul>{lis}</ul>' if lis else '')
                   + f'<a class="op-link" href="index.html#packages">Compare {e(name)} packages {ico("arrow")}</a></article>')
    policy = (f'<div class="ab-policy" style="margin-top:22px"><i>{ico("shield")}</i><div><h3>Quality &amp; information security</h3>'
              f'<p>Read Cable Network Egypt’s Quality &amp; Information Security Policy.</p></div>'
              f'{btn("Read the policy", OLD + "/content/cne-quality-information-security-policy/", "white", "arrow")}</div>')
    return section('<div class="ab-anchor" id="partners">' + sec_head('Our partners', 'The channels we', 'CNE is the distributor in Egypt for three of the region’s leading pay-TV networks.', 'bring home.')
                   + f'<div class="ab-partners">{"".join(out)}</div>{policy}</div>', alt=True)

def news():
    items = ''.join(f'<a href="{OLD}{h}" target="_blank" rel="noopener"><img src="about/{i}.webp" alt="" width="350" height="260" loading="lazy">'
                    f'<div><small>{e(c)}</small><b>{e(t)}</b><span class="op-link">Read more {ico("arrow")}</span></div></a>' for i, c, t, h in NEWS)
    return section('<div class="ab-anchor" id="news">' + sec_head('Latest news', 'News from', '', 'CNE.')
                   + f'<div class="ab-news">{items}</div></div>')

def cta():
    return section(f'<div class="ab-cta"><img src="about/hero-family.webp" alt="" width="1800" height="1018" loading="lazy">'
                   f'<div><h2>Ready to <span>switch on?</span></h2><p>Subscribe online, visit a showroom, or talk to our team on 16162.</p></div>'
                   f'<div class="op-cta">{btn("Subscribe", "offer-order-online.html", "red", "cart")}{btn("Find a showroom", "index.html#find", "line", "pin")}</div></div>')

JS = '''<script>
(function(){
  var links=[].slice.call(document.querySelectorAll('.ab-jump a'));
  var secs=links.map(function(a){return document.querySelector(a.getAttribute('href'));});
  function on(){var y=window.scrollY+window.innerHeight*0.35,cur=-1;
    secs.forEach(function(s,i){if(s&&s.getBoundingClientRect().top+window.scrollY<=y)cur=i;});
    links.forEach(function(a,i){a.classList.toggle('on',i===cur);});
    if(cur>=0){var a=links[cur],n=a.parentNode;var l=a.offsetLeft-n.clientWidth/2+a.clientWidth/2;if(Math.abs(n.scrollLeft-l)>40)n.scrollTo({left:l,behavior:'smooth'});}}
  window.addEventListener('scroll',on,{passive:true});on();
})();
</script>'''

def build():
    head, foot = shell(['offer.css', 'about.css'])
    head = set_meta(head, 'About CNE — Cable Network Egypt',
                    'Cable Network Egypt (CNE): a shareholding company founded in 1991 by ERTU, distributing beIN, OSN and SAWA in Egypt. Our mission, vision and core values.')
    body = hero() + who() + mission() + vision() + values() + partners() + news() + cta()
    foot = foot.replace('</body>', JS + '\n</body>', 1)
    return head + '<main id="top">\n' + body + '\n</main>' + foot

if __name__ == '__main__':
    (ROOT / 'about.html').write_text(build(), encoding='utf-8')
    print('wrote about.html')
