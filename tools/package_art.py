"""Code-drawn package graphics (no photos): one art direction for every beIN / OSN package.
Gradient in the package colour, rings + dot grid, a line-art motif per package, name and channel count.
Used by build_partner_pages.py and build_package_pages.py; styles in assets/pkg-art.css."""
from build_offer_pages import e

S = 'fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"'
MOTIF = {
 'tv4k': f'<svg viewBox="0 0 120 120" {S}><rect x="12" y="22" width="96" height="62" rx="7"/><path d="M44 100h32M60 84v16"/><path d="M30 34l8 8M90 34l-8 8" opacity=".5"/>'
         '<text x="60" y="63" text-anchor="middle" font-size="26" font-weight="900" fill="currentColor" stroke="none" font-family="inherit">4K</text></svg>',
 'ball': f'<svg viewBox="0 0 120 120" {S}><circle cx="60" cy="60" r="44"/><path d="M60 40l17 12-6 20H49l-6-20z"/><path d="M60 40V18M77 52l20-8M71 72l12 18M49 72L37 90M43 52l-20-8"/></svg>',
 'family': f'<svg viewBox="0 0 120 120" {S}><circle cx="38" cy="38" r="12"/><circle cx="82" cy="38" r="12"/><circle cx="60" cy="62" r="9"/>'
           '<path d="M16 96c0-14 10-24 22-24s22 10 22 24M60 96c0-14 10-24 22-24s22 10 22 24"/><path d="M46 100c0-9 6-16 14-16s14 7 14 16"/></svg>',
 'stars': f'<svg viewBox="0 0 120 120" {S}><path d="M60 22l10 21 23 3-17 16 4 23-20-11-20 11 4-23-17-16 23-3z"/><path d="M98 20l3 6 6 1-4 4 1 6-6-3-6 3 1-6-4-4 6-1zM22 84l2 5 5 1-4 3 1 5-4-2-5 2 1-5-4-3 5-1z" opacity=".6"/></svg>',
 'trophy': f'<svg viewBox="0 0 120 120" {S}><path d="M38 18h44v28a22 22 0 0 1-44 0z"/><path d="M82 26h16v8a16 16 0 0 1-16 16M38 26H22v8a16 16 0 0 0 16 16"/><path d="M60 68v16M44 102h32M48 84h24v18H48z"/></svg>',
 'cup-ball': f'<svg viewBox="0 0 120 120" {S}><path d="M30 16h40v26a20 20 0 0 1-40 0z"/><path d="M70 24h12v6a12 12 0 0 1-12 12M30 24H18v6a12 12 0 0 0 12 12"/><path d="M50 62v14M36 98h28M40 76h20v22H40z"/>'
             '<circle cx="90" cy="86" r="18"/><path d="M90 76l8 6-3 9h-10l-3-9z"/></svg>',
 'clapper': f'<svg viewBox="0 0 120 120" {S}><rect x="16" y="46" width="88" height="56" rx="6"/><path d="M16 46l84-22 4 14-84 22z"/><path d="M36 41l10 12M58 35l10 12M80 29l10 12"/><path d="M52 64v24l20-12z"/></svg>',
 'pattern': f'<svg viewBox="0 0 120 120" {S}><path d="M60 14l13 18 22-3-3 22 18 13-18 13 3 22-22-3-13 18-13-18-22 3 3-22-18-13 18-13-3-22 22 3z"/>'
            '<path d="M60 38l7 9 11-1-1 11 9 7-9 7 1 11-11-1-7 9-7-9-11 1 1-11-9-7 9-7-1-11 11 1z" opacity=".7"/><circle cx="60" cy="64" r="6"/></svg>',
 'basket': f'<svg viewBox="0 0 120 120" {S}><circle cx="60" cy="60" r="44"/><path d="M16 60h88M60 16v88"/><path d="M29 29c14 14 14 48 0 62M91 29c-14 14-14 48 0 62"/></svg>',
}
ART = {
 'bein-ultimate':   dict(p='beIN', kind='Monthly package', name='ULTIMATE', ar='باقة قمّة', color='#0d3b78', n=82, motif='tv4k', tag='4K Ultra HD'),
 'bein-premium':    dict(p='beIN', kind='Monthly package', name='PREMIUM', ar='باقة تميُّز', color='#c4553a', n=75, motif='ball', tag='Top leagues'),
 'bein-together':   dict(p='beIN', kind='Monthly package', name='TOGETHER', ar='باقة سوا', color='#b98104', n=52, motif='family', tag='For families'),
 'bein-basic':      dict(p='beIN', kind='Monthly package', name='BASIC', ar='باقة بداية', color='#c9634f', n=23, motif='stars', tag='Free · 12 months'),
 'bein-afc-asian-cup-2027': dict(p='beIN', kind='Event package', name='AFC Asian Cup', sub='Saudi Arabia 2027', color='#0f4f47', n=4, motif='trophy', tag='7 Jan – 5 Feb 2027'),
 'bein-afcon-2027': dict(p='beIN', kind='Event package', name='AFCON', sub='PAMOJA 2027', color='#2d6a2f', n=4, motif='cup-ball', tag='19 Jun – 17 Jul 2027'),
 'osn-el-kul':      dict(p='OSN', kind='Monthly package', name='EL-KUL', color='#23264d', n=46, motif='clapper', tag='Movies & series'),
 'osn-alfa':        dict(p='OSN', kind='Monthly package', name='Alfa', color='#a3123a', n=8, motif='pattern', tag='Premium Arabic'),
 'osn-pinoy':       dict(p='OSN', kind='Monthly package', name='Pinoy Plus Extra', color='#1f5fbf', n=45, motif='basket', tag='Filipino channels'),
}

def art(key, size='md', logos=''):
    a = ART[key]
    sub = f'<span class="pa-sub">{e(a["sub"])}</span>' if a.get('sub') else ''
    ar = f'<span class="pa-ar" lang="ar">{a["ar"]}</span>' if a.get('ar') else ''
    lg = f'<div class="pa-logos">{logos}</div>' if logos else ''
    return (f'<div class="pa pa-{size}" style="--pa:{a["color"]}" role="img" aria-label="{e(a["p"] + " " + a["name"] + " " + a.get("sub", ""))} package graphic">'
            f'<i class="pa-rings"></i><i class="pa-dots"></i><span class="pa-motif" aria-hidden="true">{MOTIF[a["motif"]]}</span>'
            f'<span class="pa-top"><b>{e(a["p"])}</b>{e(a["kind"])}</span>'
            f'<span class="pa-body"><span class="pa-name">{e(a["name"])}</span>{sub}{ar}'
            f'<span class="pa-meta"><em>{a["n"]} channels</em><em>{e(a["tag"])}</em></span>{lg}</span></div>')
