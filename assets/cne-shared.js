/* =====================================================================
   CNE — shared behaviour (loaded on every page)
   1. "Ask CNE" dropdown (click / keyboard support for touch)
   2. Modal helper
   3. Floating showroom locator: governorate -> city -> Google Maps directions
   4. Black Friday offer pop-up (only where <body data-bf-popup>)
   ===================================================================== */
(function(){
  'use strict';

  var ICON_X   = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg>';
  var ICON_PIN = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.6"/></svg>';
  var ICON_DIR = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><path d="M3 11 21 3l-8 18-2-8z"/></svg>';
  var ICON_CPY = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><rect x="9" y="9" width="12" height="12" rx="2"/><path d="M5 15V5a2 2 0 0 1 2-2h10"/></svg>';
  var ICON_CHV = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg>';
  var ICON_OK  = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg>';
  var ICON_ARR = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>';

  function esc(s){ return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;'); }

  /* ---------- 1 · Ask CNE dropdown ---------- */
  document.querySelectorAll('.nav-dd').forEach(function(dd){
    var btn = dd.querySelector('.nav-dd-btn');
    if(!btn) return;
    btn.addEventListener('click', function(e){
      e.stopPropagation();
      var open = dd.classList.toggle('open');
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    document.addEventListener('click', function(e){
      if(!dd.contains(e.target)){ dd.classList.remove('open'); btn.setAttribute('aria-expanded','false'); }
    });
    dd.addEventListener('keydown', function(e){
      if(e.key === 'Escape'){ dd.classList.remove('open'); btn.setAttribute('aria-expanded','false'); btn.focus(); }
    });
  });

  /* ---------- Find Us (home): on small screens the map sits above the list, so
     bring it into view when a location is picked ---------- */
  var findList = document.getElementById('findList'), findMap = document.querySelector('.find-map');
  if(findList && findMap){
    findList.addEventListener('click', function(e){
      if(!e.target.closest('.loc-chip') || !window.matchMedia('(max-width:840px)').matches) return;
      setTimeout(function(){ findMap.scrollIntoView({behavior:'smooth', block:'center'}); }, 120);
    });
  }

  /* ---------- 2 · Modal helper ---------- */
  function makeModal(cardClass, label){
    var m = document.createElement('div');
    m.className = 'cne-modal';
    m.setAttribute('role','dialog');
    m.setAttribute('aria-modal','true');
    m.setAttribute('aria-label', label);
    m.innerHTML = '<div class="cne-modal-bg" data-close></div><div class="cne-modal-card ' + cardClass + '"></div>';
    document.body.appendChild(m);
    var card = m.querySelector('.cne-modal-card'), lastFocus = null, onClose = null;

    function focusables(){
      return Array.prototype.filter.call(
        card.querySelectorAll('a[href],button:not([disabled]),select,input,iframe,[tabindex]:not([tabindex="-1"])'),
        function(el){ return el.offsetParent !== null; });
    }
    function open(){
      lastFocus = document.activeElement;
      m.classList.add('is-open');
      document.documentElement.classList.add('cne-modal-open');
      setTimeout(function(){ var x = card.querySelector('.cne-x'); if(x) x.focus(); }, 60);
    }
    function close(){
      if(!m.classList.contains('is-open')) return;
      m.classList.remove('is-open');
      document.documentElement.classList.remove('cne-modal-open');
      if(lastFocus && lastFocus.focus) lastFocus.focus();
      if(onClose) onClose();
    }
    m.addEventListener('click', function(e){ if(e.target.closest('[data-close]')) close(); });
    m.addEventListener('keydown', function(e){
      if(e.key === 'Escape'){ close(); return; }
      if(e.key !== 'Tab') return;
      var f = focusables(); if(!f.length) return;
      var first = f[0], last = f[f.length - 1];
      if(e.shiftKey && document.activeElement === first){ e.preventDefault(); last.focus(); }
      else if(!e.shiftKey && document.activeElement === last){ e.preventDefault(); first.focus(); }
    });
    return { el:m, card:card, open:open, close:close, onClose:function(fn){ onClose = fn; } };
  }

  /* ---------- 3 · Showroom locator ----------
     Showrooms are listed per governorate; each city centres on its area for now.
     Swap `q` for an exact street address or "lat,lng" when the real data is ready. */
  var GOVS = [
    { name:'Cairo',       cities:[ ['Nasr City','Nasr City, Cairo, Egypt'], ['Heliopolis','Heliopolis, Cairo, Egypt'], ['Maadi','Maadi, Cairo, Egypt'], ['Downtown','Downtown, Cairo, Egypt'], ['New Cairo','New Cairo, Cairo, Egypt'] ]},
    { name:'Giza',        cities:[ ['Mohandessin','Mohandessin, Giza, Egypt'], ['Dokki','Dokki, Giza, Egypt'], ['Haram','Haram, Giza, Egypt'], ['Sheikh Zayed','Sheikh Zayed City, Giza, Egypt'], ['6th of October','6th of October City, Giza, Egypt'] ]},
    { name:'Alexandria',  cities:[ ['Smouha','Smouha, Alexandria, Egypt'], ['Sidi Gaber','Sidi Gaber, Alexandria, Egypt'], ['Miami','Miami, Alexandria, Egypt'] ]},
    { name:'Qalyubia',    cities:[ ['Banha','Banha, Qalyubia, Egypt'], ['Shubra El Kheima','Shubra El Kheima, Qalyubia, Egypt'] ]},
    { name:'Gharbia',     cities:[ ['Tanta','Tanta, Gharbia, Egypt'], ['El Mahalla El Kubra','El Mahalla El Kubra, Gharbia, Egypt'] ]},
    { name:'Dakahlia',    cities:[ ['Mansoura','Mansoura, Dakahlia, Egypt'] ]},
    { name:'Sharqia',     cities:[ ['Zagazig','Zagazig, Sharqia, Egypt'] ]},
    { name:'Port Said',   cities:[ ['Port Said','Port Said, Egypt'] ]},
    { name:'Ismailia',    cities:[ ['Ismailia','Ismailia, Egypt'] ]},
    { name:'Suez',        cities:[ ['Suez','Suez, Egypt'] ]},
    { name:'Minya',       cities:[ ['Minya','Minya, Egypt'] ]},
    { name:'Assiut',      cities:[ ['Assiut','Assiut, Egypt'] ]},
    { name:'Sohag',       cities:[ ['Sohag','Sohag, Egypt'] ]},
    { name:'Qena',        cities:[ ['Qena','Qena, Egypt'] ]},
    { name:'Luxor',       cities:[ ['Luxor','Luxor, Egypt'] ]},
    { name:'Aswan',       cities:[ ['Aswan','Aswan, Egypt'] ]},
    { name:'Red Sea',     cities:[ ['Hurghada','Hurghada, Red Sea, Egypt'], ['El Gouna','El Gouna, Red Sea, Egypt'] ]},
    { name:'South Sinai', cities:[ ['Sharm El-Sheikh','Sharm El-Sheikh, South Sinai, Egypt'], ['Dahab','Dahab, South Sinai, Egypt'] ]}
  ];

  function dirUrl(q){ return 'https://www.google.com/maps/dir/?api=1&destination=' + encodeURIComponent(q); }
  function embedUrl(q){ return 'https://maps.google.com/maps?q=' + encodeURIComponent(q) + '&z=13&output=embed'; }

  (function locator(){
    var fab = document.createElement('button');
    fab.type = 'button';
    fab.className = 'lf-fab';
    fab.setAttribute('aria-label','Find a CNE showroom near you');
    fab.innerHTML = ICON_PIN + '<span class="lf-fab-tx">Find a showroom</span>';
    document.body.appendChild(fab);

    var modal = makeModal('lf-card', 'Find a CNE showroom');
    modal.card.innerHTML =
        '<div class="lf-head">'
      +   '<button type="button" class="cne-x" data-close aria-label="Close">' + ICON_X + '</button>'
      +   '<span class="lf-eyebrow">Showroom finder</span>'
      +   '<h3>Find your nearest showroom.</h3>'
      +   '<p>Choose your governorate and area, and we\'ll open turn-by-turn directions in Google Maps.</p>'
      + '</div>'
      + '<form class="lf-body" novalidate>'
      +   '<label class="lf-step" for="locGov"><i>1</i>Governorate</label>'
      +   '<div class="lf-select-wrap"><select class="lf-select" id="locGov" required>'
      +     '<option value="" selected disabled>Select your governorate</option>'
      +     GOVS.map(function(g, i){ return '<option value="' + i + '">' + esc(g.name) + '</option>'; }).join('')
      +   '</select>' + ICON_CHV + '</div>'
      +   '<div class="lf-cities" id="locCities">'
      +     '<div class="lf-step"><i>2</i>City / area</div>'
      +     '<div class="lf-chips" id="locChips" role="group" aria-label="City or area"></div>'
      +   '</div>'
      +   '<div class="lf-result" id="locResult" aria-live="polite">'
      +     '<iframe class="lf-map" id="locMap" title="Showroom location map" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe>'
      +     '<div class="lf-info">'
      +       '<b id="locName"></b><span id="locMeta"></span>'
      +       '<div class="lf-actions">'
      +         '<a class="lf-go" id="locGo" href="#" target="_blank" rel="noopener">' + ICON_DIR + 'Get directions</a>'
      +         '<button type="button" class="lf-copy" id="locCopy">' + ICON_CPY + '<span>Copy link</span></button>'
      +       '</div>'
      +     '</div>'
      +   '</div>'
      + '</form>';

    var card = modal.card;
    var gov = card.querySelector('#locGov'), cities = card.querySelector('#locCities'), chips = card.querySelector('#locChips');
    var result = card.querySelector('#locResult'), map = card.querySelector('#locMap');
    var nameEl = card.querySelector('#locName'), metaEl = card.querySelector('#locMeta');
    var go = card.querySelector('#locGo'), copy = card.querySelector('#locCopy');

    card.querySelector('form').addEventListener('submit', function(e){ e.preventDefault(); });

    function pick(g, c){
      Array.prototype.forEach.call(chips.children, function(b){ b.setAttribute('aria-pressed', b.dataset.city === String(c) ? 'true' : 'false'); });
      var city = GOVS[g].cities[c], q = city[1];
      nameEl.textContent = 'CNE showroom — ' + city[0];
      metaEl.textContent = city[0] + ', ' + GOVS[g].name + ' · Sat – Thu, 10:00 – 22:00';
      go.href = dirUrl(q);
      map.src = embedUrl(q);
      copy.querySelector('span').textContent = 'Copy link';
      result.classList.add('show');
    }

    gov.addEventListener('change', function(){
      var g = +gov.value, list = GOVS[g].cities;
      chips.innerHTML = list.map(function(c, i){
        return '<button type="button" class="lf-chip" data-city="' + i + '" aria-pressed="false">' + esc(c[0]) + '</button>';
      }).join('');
      cities.classList.add('show');
      result.classList.remove('show');
      if(list.length === 1) pick(g, 0);   /* one area only: go straight to directions */
    });
    chips.addEventListener('click', function(e){
      var b = e.target.closest('.lf-chip'); if(!b) return;
      pick(+gov.value, +b.dataset.city);
    });
    copy.addEventListener('click', function(){
      var url = go.href, label = copy.querySelector('span');
      function done(){ label.textContent = 'Copied!'; setTimeout(function(){ label.textContent = 'Copy link'; }, 1800); }
      if(navigator.clipboard && navigator.clipboard.writeText){ navigator.clipboard.writeText(url).then(done, function(){ window.prompt('Copy this link:', url); }); }
      else window.prompt('Copy this link:', url);
    });

    fab.addEventListener('click', modal.open);
    document.querySelectorAll('[data-open-locator]').forEach(function(el){
      el.addEventListener('click', function(e){ e.preventDefault(); modal.open(); });
    });
  })();

  /* ---------- 4 · Black Friday offer pop-up (home page) ---------- */
  (function bfPopup(){
    if(!document.body.hasAttribute('data-bf-popup')) return;
    var force = /[?&]offer\b/.test(location.search);
    try{ if(!force && sessionStorage.getItem('cne-bf-seen')) return; }catch(e){}

    /* offer window: runs until Cyber Monday (Cairo time); if that has passed, keep a rolling 3-day window */
    var end = new Date('2026-11-30T23:59:59+02:00');
    if(end <= new Date()){ end = new Date(); end.setHours(23,59,59,0); end.setDate(end.getDate() + 3); }

    var modal = makeModal('bf-card', 'Black Friday offer');
    modal.card.innerHTML =
        '<div class="bf-media" aria-hidden="true">'
      +   '<img src="offers/offer-04.webp" alt="" width="1100" height="619">'
      +   '<div class="bf-stamp">Black<span>Friday</span></div>'
      + '</div>'
      + '<div class="bf-body">'
      +   '<button type="button" class="cne-x" data-close aria-label="Close offer">' + ICON_X + '</button>'
      +   '<span class="bf-tag"><i></i>Black Friday · Limited time</span>'
      +   '<h2 class="bf-title">Up to <em>40% off</em> your annual subscription.</h2>'
      +   '<p class="bf-copy">Lock in 12 months of beIN, OSN or SAWA at the lowest price of the year — on new lines and renewals alike.</p>'
      +   '<ul class="bf-perks">'
      +     '<li>' + ICON_OK + 'Up to 40% off every 12-month package</li>'
      +     '<li>' + ICON_OK + 'Free installation on new subscriptions</li>'
      +     '<li>' + ICON_OK + 'Extra month free when you renew before it ends</li>'
      +   '</ul>'
      +   '<div class="bf-count-label">Offer ends in</div>'
      +   '<div class="bf-count" role="timer" aria-live="off">'
      +     '<div class="bf-unit"><b data-u="d">00</b><small>Days</small></div>'
      +     '<div class="bf-unit"><b data-u="h">00</b><small>Hours</small></div>'
      +     '<div class="bf-unit"><b data-u="m">00</b><small>Mins</small></div>'
      +     '<div class="bf-unit"><b data-u="s">00</b><small>Secs</small></div>'
      +   '</div>'
      +   '<div class="bf-cta">'
      +     '<a href="#packages" class="bf-claim" data-close>Claim the offer ' + ICON_ARR + '</a>'
      +     '<button type="button" class="bf-later" data-close>Maybe later</button>'
      +   '</div>'
      +   '<p class="bf-fine">Valid at CNE showrooms and authorised dealers until the countdown ends. Terms apply.</p>'
      + '</div>';

    var units = {};
    modal.card.querySelectorAll('[data-u]').forEach(function(el){ units[el.dataset.u] = el; });
    function pad(n){ return (n < 10 ? '0' : '') + n; }
    function tick(){
      var t = Math.max(0, end - new Date()), s = Math.floor(t / 1000);
      units.d.textContent = pad(Math.floor(s / 86400));
      units.h.textContent = pad(Math.floor(s % 86400 / 3600));
      units.m.textContent = pad(Math.floor(s % 3600 / 60));
      units.s.textContent = pad(s % 60);
    }
    tick();
    var timer = setInterval(tick, 1000);
    modal.onClose(function(){ clearInterval(timer); });

    setTimeout(function(){
      modal.open();
      try{ sessionStorage.setItem('cne-bf-seen', '1'); }catch(e){}
    }, 900);
  })();

  /* ---------- Site search (header button) ----------
     Index: assets/search-index.js, built by tools/build_search_index.py, loaded on first open. */
  window.cneMakeModal = makeModal;
  var sBtn = document.getElementById('searchBtn');
  if(sBtn){
    var SUGGEST = ['Packages','ULTIMATE','Champions League','Renew','valU','BOX OFFICE','Showrooms','OSN'];
    var sm = makeModal('srch-card', 'Search CNE');
    sm.el.classList.add('srch-modal');
    sm.card.innerHTML = '<button type="button" class="cne-x" data-close aria-label="Close search"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M18 6 6 18M6 6l12 12"/></svg></button>'
      + '<form class="srch-form" role="search"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.6-3.6"/></svg>'
      + '<label class="sr-only" for="srchIn">Search CNE</label><input id="srchIn" type="search" autocomplete="off" placeholder="Search packages, offers, FAQs…" aria-controls="srchList"></form>'
      + '<p class="srch-hint" id="srchHint">Popular: ' + SUGGEST.map(function(w){ return '<button type="button" class="srch-sug">' + w + '</button>'; }).join('') + '</p>'
      + '<ul class="srch-list" id="srchList" role="listbox" aria-label="Results"></ul>';
    var sIn = sm.card.querySelector('#srchIn'), sList = sm.card.querySelector('#srchList'), sHint = sm.card.querySelector('#srchHint');
    var loaded = false;
    function load(cb){
      if(window.CNE_SEARCH){ cb(); return; }
      if(loaded) return; loaded = true;
      var sc = document.createElement('script'); sc.src = 'assets/search-index.js'; sc.onload = cb; document.head.appendChild(sc);
    }
    function norm(x){ return (x || '').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, ''); }
    function esc(x){ return String(x).replace(/[&<>"]/g, function(c){ return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]; }); }
    function mark(text, terms){
      var out = esc(text);
      terms.forEach(function(t){ if(t.length < 2) return;
        out = out.replace(new RegExp('(' + t.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + ')', 'ig'), '<mark>$1</mark>'); });
      return out;
    }
    function run(){
      var q = norm(sIn.value.trim()), data = window.CNE_SEARCH || [];
      sHint.hidden = !!q;
      if(!q){ sList.innerHTML = ''; return; }
      var terms = q.split(/\s+/).filter(Boolean);
      var res = data.map(function(it){
        var t = norm(it.t), all = t + ' ' + norm(it.d) + ' ' + norm(it.k) + ' ' + norm(it.g), sc = 0;
        for(var i = 0; i < terms.length; i++){
          if(all.indexOf(terms[i]) < 0) return null;
          sc += t.indexOf(terms[i]) === 0 ? 6 : (t.indexOf(terms[i]) > -1 ? 4 : (norm(it.d).indexOf(terms[i]) > -1 ? 3 : 1));
        }
        if(it.u.indexOf('#') < 0) sc += 2;
        return { it:it, sc:sc };
      }).filter(Boolean).sort(function(a, b){ return b.sc - a.sc; }).slice(0, 12);
      sList.innerHTML = res.length ? res.map(function(r, i){
        var it = r.it, d = it.d.length > 120 ? it.d.slice(0, 118) + '…' : it.d;
        return '<li><a role="option" id="sr' + i + '" href="' + esc(it.u) + '"><span class="srch-g">' + esc(it.g) + '</span><b>' + mark(it.t, terms) + '</b>' + (d ? '<span class="srch-d">' + mark(d, terms) + '</span>' : '') + '</a></li>';
      }).join('') : '<li class="srch-none">No results for “' + esc(sIn.value.trim()) + '”. Try another word, or call <a href="tel:16162">16162</a>.</li>';
    }
    sIn.addEventListener('input', function(){ load(run); run(); });
    sm.card.querySelector('.srch-form').addEventListener('submit', function(e){
      e.preventDefault(); var a = sList.querySelector('a'); if(a) location.href = a.getAttribute('href');
    });
    sm.card.addEventListener('click', function(e){
      var b = e.target.closest('.srch-sug'); if(b){ sIn.value = b.textContent; load(run); run(); sIn.focus(); return; }
      if(e.target.closest('.srch-list a')) sm.close();
    });
    sIn.addEventListener('keydown', function(e){
      if(e.key === 'ArrowDown'){ var a = sList.querySelector('a'); if(a){ e.preventDefault(); a.focus(); } }
    });
    sList.addEventListener('keydown', function(e){
      var links = [].slice.call(sList.querySelectorAll('a')), i = links.indexOf(document.activeElement);
      if(e.key === 'ArrowDown' && i < links.length - 1){ e.preventDefault(); links[i + 1].focus(); }
      if(e.key === 'ArrowUp'){ e.preventDefault(); (i > 0 ? links[i - 1] : sIn).focus(); }
    });
    function openSearch(){ load(run); sm.open(); setTimeout(function(){ sIn.focus(); sIn.select(); }, 80); sBtn.setAttribute('aria-expanded', 'true'); }
    sm.onClose(function(){ sBtn.setAttribute('aria-expanded', 'false'); });
    sBtn.addEventListener('click', openSearch);
    document.addEventListener('keydown', function(e){
      var tag = (e.target.tagName || '').toLowerCase();
      if((e.key === '/' && tag !== 'input' && tag !== 'textarea') || ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k')){
        if(sm.el.classList.contains('is-open')) return; e.preventDefault(); openSearch();
      }
    });
  }
})();
