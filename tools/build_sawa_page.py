#!/usr/bin/env python3
"""Build partner-sawa.html — a holding page for SAWA until its partner page is ready.
Run from the repo root:  python3 tools/build_sawa_page.py"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from build_offer_pages import ROOT, WA, ico, btn, shell, set_meta

CSS = '''<style>
.sw-soon{min-height:calc(100vh - 140px);display:grid;place-items:center;padding:calc(136px + 30px) 20px 80px;text-align:center;
  background:radial-gradient(60% 50% at 50% 35%,rgba(143,111,208,.16),transparent 70%)}
.sw-card{max-width:620px}
.sw-logo{display:grid;width:fit-content;margin:0 auto;place-items:center;padding:22px 34px;border-radius:24px;background:#fff;border:1px solid var(--line);box-shadow:var(--shadow)}
.sw-logo img{height:46px;width:auto;display:block}
.sw-tag{display:flex;width:fit-content;margin-inline:auto;align-items:center;gap:8px;margin-top:30px;padding:6px 14px;border-radius:999px;background:rgba(193,22,23,.09);
  color:var(--red);font-size:.72rem;font-weight:800;letter-spacing:.14em;text-transform:uppercase}
.sw-tag i{width:7px;height:7px;border-radius:50%;background:var(--red);animation:swp 1.6s ease-in-out infinite}
@keyframes swp{50%{opacity:.25}}
.sw-card h1{margin-top:18px;font-family:var(--font-head);font-size:clamp(2.2rem,5vw,3.6rem);font-weight:900;line-height:1.02;letter-spacing:-.02em}
.sw-card h1 span{color:var(--red)}
.sw-card p{margin:16px auto 0;max-width:48ch;color:var(--mute);line-height:1.65}
.sw-card .op-cta{justify-content:center;margin-top:28px}
.sw-alt{margin-top:26px;font-size:.88rem;color:var(--mute)}
.sw-alt a{color:var(--text);font-weight:700;text-decoration:underline;text-underline-offset:3px}
@media (prefers-reduced-motion:reduce){.sw-tag i{animation:none}}
@media (max-width:620px){.sw-soon{padding-top:calc(96px + 30px)}.sw-logo img{height:36px}}
</style>'''

def build():
    head, foot = shell(['offer.css'])
    head = set_meta(head, 'SAWA — Coming soon · Cable Network Egypt', 'The SAWA page on the CNE website is coming soon. For SAWA subscriptions call 02 3827 5530.')
    head = head.replace('</head>', CSS + '\n</head>', 1)
    body = ('<section class="sw-soon"><div class="sw-card">'
            '<div class="sw-logo"><img src="partners/sawa.svg" alt="SAWA" width="708" height="242"></div>'
            '<span class="sw-tag"><i></i>Coming soon</span>'
            '<h1>We’re still working <span>on it.</span></h1>'
            '<p>The SAWA page is being prepared — visit soon to see SAWA’s channels and packages. '
            'In the meantime, our SAWA team is happy to help with subscriptions and prices.</p>'
            '<div class="op-cta">' + btn('Call SAWA 02 3827 5530', 'tel:0238275530', 'red', 'phone') + btn('Back to home', 'index.html', 'line', 'arrow') + '</div>'
            '<p class="sw-alt">Looking for something else? See our <a href="partner-bein.html">beIN</a> and <a href="partner-osn.html">OSN</a> pages, or <a href="contact.html">contact us</a>.</p>'
            '</div></section>')
    return head + '<main id="top">\n' + body + '\n</main>' + foot

if __name__ == '__main__':
    (ROOT / 'partner-sawa.html').write_text(build(), encoding='utf-8')
    print('wrote partner-sawa.html')
