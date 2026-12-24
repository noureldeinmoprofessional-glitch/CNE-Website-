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

  /* ---------- 3 · Showroom finder (floating button) ----------
     Real CNE showrooms and authorised dealers from assets/locations.js
     (built by tools/build_findus_page.py), loaded the first time the finder opens. */
  function embedUrl(q){ return 'https://maps.google.com/maps?q=' + encodeURIComponent(q) + '&z=15&output=embed'; }
  function fmtPhone(p){ return p.indexOf('01') === 0 ? p.slice(0,3) + ' ' + p.slice(3,7) + ' ' + p.slice(7) : p.slice(0,2) + ' ' + p.slice(2,6) + ' ' + p.slice(6); }

  (function locator(){
    var fab = document.createElement('button');
    fab.type = 'button';
    fab.className = 'lf-fab';
    fab.setAttribute('aria-label','Find a CNE showroom or dealer near you');
    fab.innerHTML = ICON_PIN + '<span class="lf-fab-tx">Find a showroom</span>';
    document.body.appendChild(fab);

    var modal = makeModal('lf-card', 'Find a CNE showroom');
    modal.card.innerHTML =
        '<div class="lf-head">'
      +   '<button type="button" class="cne-x" data-close aria-label="Close">' + ICON_X + '</button>'
      +   '<span class="lf-eyebrow">Showroom finder</span>'
      +   '<h3>Find your nearest CNE counter.</h3>'
      +   '<p>Pick an area to see CNE showrooms and authorised beIN and OSN dealers, or let us find the closest one to you.</p>'
      + '</div>'
      + '<form class="lf-body" novalidate>'
      +   '<button type="button" class="lf-near" id="locNear">' + ICON_PIN + '<span>Use my location</span></button>'
      +   '<p class="lf-geo" id="locGeo" role="status"></p>'
      +   '<label class="lf-step" for="locGov"><i>1</i>Area</label>'
      +   '<div class="lf-select-wrap"><select class="lf-select" id="locGov" required><option value="" selected disabled>Loading locations…</option></select>' + ICON_CHV + '</div>'
      +   '<div class="lf-cities" id="locCities">'
      +     '<div class="lf-step"><i>2</i>Showroom or dealer</div>'
      +     '<div class="lf-chips" id="locChips" role="group" aria-label="Showroom or dealer"></div>'
      +   '</div>'
      +   '<div class="lf-result" id="locResult" aria-live="polite">'
      +     '<iframe class="lf-map" id="locMap" title="Location map" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe>'
      +     '<div class="lf-info">'
      +       '<b id="locName"></b><span id="locMeta"></span>'
      +       '<div class="lf-actions">'
      +         '<a class="lf-go" id="locGo" href="#" target="_blank" rel="noopener">' + ICON_DIR + 'Get directions</a>'
      +         '<a class="lf-copy" id="locCall" href="tel:16162"></a>'
      +         '<button type="button" class="lf-copy" id="locCopy">' + ICON_CPY + '<span>Copy link</span></button>'
      +       '</div>'
      +     '</div>'
      +   '</div>'
      +   '<a class="lf-all" href="find-us.html">See all showrooms and dealers →</a>'
      + '</form>';

    var card = modal.card;
    var gov = card.querySelector('#locGov'), cities = card.querySelector('#locCities'), chips = card.querySelector('#locChips');
    var result = card.querySelector('#locResult'), map = card.querySelector('#locMap');
    var nameEl = card.querySelector('#locName'), metaEl = card.querySelector('#locMeta');
    var go = card.querySelector('#locGo'), copy = card.querySelector('#locCopy'), call = card.querySelector('#locCall');
    var geo = card.querySelector('#locGeo');
    var GROUPS = [], ALL = [], requested = false;

    card.querySelector('form').addEventListener('submit', function(e){ e.preventDefault(); });

    function build(){
      if(GROUPS.length || !window.CNE_LOC) return;
      /* option per showroom set + per dealer area, grouped by region */
      window.CNE_LOC.regions.forEach(function(r, ri){
        r.points.forEach(function(p){ ALL.push(p); });
        if(ri === 0){ GROUPS.push({ label:'CNE showrooms', region:r.name, points:r.points }); return; }
        var areas = [];
        r.points.forEach(function(p){ if(areas.indexOf(p.area) < 0) areas.push(p.area); });
        areas.forEach(function(a){ GROUPS.push({ label:a, region:r.name, points:r.points.filter(function(p){ return p.area === a; }) }); });
      });
      var html = '<option value="" selected disabled>Select an area</option>', cur = null;
      GROUPS.forEach(function(g, i){
        if(g.region !== cur){ if(cur !== null) html += '</optgroup>'; html += '<optgroup label="' + esc(g.region) + '">'; cur = g.region; }
        html += '<option value="' + i + '">' + esc(g.label) + ' (' + g.points.length + ')</option>';
      });
      gov.innerHTML = html + '</optgroup>';
    }
    function load(){
      if(window.CNE_LOC){ build(); return; }
      if(requested) return; requested = true;
      var sc = document.createElement('script'); sc.src = 'assets/locations.js'; sc.onload = build;
      sc.onerror = function(){ gov.innerHTML = '<option value="" disabled selected>Couldn’t load locations</option>'; };
      document.head.appendChild(sc);
    }

    function show(p, extra){
      Array.prototype.forEach.call(chips.children, function(b){ b.setAttribute('aria-pressed', b.dataset.id === p.id ? 'true' : 'false'); });
      nameEl.textContent = (p.kind === 'showroom' ? 'CNE ' : '') + p.name;
      metaEl.textContent = (extra ? extra + ' · ' : '') + p.address + (p.hours ? ' · ' + p.hours : '') + (p.kind === 'dealer' ? ' · ' + '{brands} dealer'.replace('{brands}', p.brands.join(' & ')) : '');
      go.href = p.dir;
      map.src = embedUrl(p.q);
      var ph = p.phones && p.phones[0];
      call.href = 'tel:' + (ph ? '+2' + ph : '16162');
      call.textContent = 'Call ' + (ph ? fmtPhone(ph) : '16162');
      copy.querySelector('span').textContent = 'Copy link';
      result.classList.add('show');
    }
    function listGroup(i, selectId){
      var pts = GROUPS[i].points;
      chips.innerHTML = pts.map(function(p){
        return '<button type="button" class="lf-chip" data-id="' + p.id + '" aria-pressed="false">' + esc(p.name) + '</button>';
      }).join('');
      cities.classList.add('show');
      var pick = selectId ? pts.filter(function(p){ return p.id === selectId; })[0] : (pts.length === 1 ? pts[0] : null);
      if(pick) return pick;
      result.classList.remove('show');
      return null;
    }

    gov.addEventListener('change', function(){ geo.textContent = ''; var p = listGroup(+gov.value); if(p) show(p); });
    chips.addEventListener('click', function(e){
      var b = e.target.closest('.lf-chip'); if(!b) return;
      var p = ALL.filter(function(x){ return x.id === b.dataset.id; })[0]; if(p) show(p);
    });
    copy.addEventListener('click', function(){
      var url = go.href, label = copy.querySelector('span');
      function done(){ label.textContent = 'Copied!'; setTimeout(function(){ label.textContent = 'Copy link'; }, 1800); }
      if(navigator.clipboard && navigator.clipboard.writeText){ navigator.clipboard.writeText(url).then(done, function(){ window.prompt('Copy this link:', url); }); }
      else window.prompt('Copy this link:', url);
    });
    function km(a, b, c, d){ var r = Math.PI / 180, x = (c - a) * r, y = (d - b) * r;
      var h = Math.sin(x/2) * Math.sin(x/2) + Math.cos(a*r) * Math.cos(c*r) * Math.sin(y/2) * Math.sin(y/2); return 12742 * Math.asin(Math.sqrt(h)); }
    card.querySelector('#locNear').addEventListener('click', function(){
      if(!navigator.geolocation){ geo.textContent = 'Your browser can’t share your location — please pick an area.'; return; }
      geo.textContent = 'Finding your location…';
      navigator.geolocation.getCurrentPosition(function(pos){
        var run = function(){
          build();
          var best = null, bd = 1e9;
          ALL.forEach(function(p){ if(!p.ll) return; var d = km(pos.coords.latitude, pos.coords.longitude, p.ll[0], p.ll[1]); if(d < bd){ bd = d; best = p; } });
          if(!best){ geo.textContent = 'No locations found — please pick an area.'; return; }
          var gi = -1; GROUPS.forEach(function(g, i){ if(gi < 0 && g.points.indexOf(best) > -1) gi = i; });
          gov.value = String(gi); listGroup(gi, best.id);
          var dist = bd < 1 ? Math.round(bd * 1000) + ' m away' : bd.toFixed(1) + ' km away';
          geo.textContent = bd > 60 ? 'Our nearest counter is ' + Math.round(bd) + ' km away — you can also order online or call 16162.' : 'Closest to you: ' + dist + '.';
          show(best, dist);
        };
        if(window.CNE_LOC) run(); else { load(); var t = setInterval(function(){ if(window.CNE_LOC){ clearInterval(t); run(); } }, 120); setTimeout(function(){ clearInterval(t); }, 8000); }
      }, function(){ geo.textContent = 'We couldn’t get your location. Allow location access, or pick an area.'; }, { timeout:10000, maximumAge:600000 });
    });

    function openFinder(){ load(); modal.open(); }
    fab.addEventListener('click', openFinder);
    document.querySelectorAll('[data-open-locator]').forEach(function(el){
      el.addEventListener('click', function(e){ e.preventDefault(); openFinder(); });
    });
  })();

  /* ---------- 3b · YouTube block: load the player only when a video is clicked ---------- */
  document.addEventListener('click', function(e){
    var b = e.target.closest('[data-yt]'); if(!b) return;
    var box = b.closest('.yt'); if(!box) return;
    var frame = box.querySelector('.yt-frame'), now = box.querySelector('.yt-now'), id = b.getAttribute('data-yt');
    frame.innerHTML = '<iframe src="https://www.youtube-nocookie.com/embed/' + id + '?autoplay=1&rel=0" title="' + esc(b.getAttribute('data-title') || 'CNE video') + '" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>';
    if(now){ now.textContent = b.getAttribute('data-title') || ''; now.dir = /[\u0600-\u06FF]/.test(now.textContent) ? 'rtl' : 'ltr'; }
    box.querySelectorAll('.yt-item').forEach(function(x){ x.classList.toggle('on', x === b); });
    if(b.classList.contains('yt-item') && window.matchMedia('(max-width:900px)').matches){ try{ frame.scrollIntoView({behavior:'smooth', block:'center'}); }catch(err){} }
  });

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
    function norm(x){ return (x || '').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f\u064B-\u0652\u0640]/g, '').replace(/[أإآ]/g, 'ا').replace(/ة/g, 'ه').replace(/ى/g, 'ي'); }   /* Arabic: ignore diacritics and hamza / ta marbuta / alef maqsura spellings */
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
