/* =====================================================================
   CNE — internal pages (FAQs, Events, Articles)
   Shell: theme toggle, header, drawer, top-bar ticker, reveal-on-scroll.
   Features: FAQ search + categories + accordion, card filters + search.
   ===================================================================== */
(function(){
  'use strict';
  var root = document.documentElement;
  var yr = document.getElementById('yr'); if(yr) yr.textContent = new Date().getFullYear();

  /* ---------- theme ---------- */
  function current(){ return root.getAttribute('data-theme') === 'dark' ? 'dark' : 'light'; }
  function apply(mode){
    if(mode === 'dark') root.setAttribute('data-theme','dark'); else root.removeAttribute('data-theme');
    try{ localStorage.setItem('cne-theme', mode); }catch(e){}
    var tc = document.querySelector('meta[name="theme-color"]');
    if(tc) tc.setAttribute('content', mode === 'dark' ? '#08090c' : '#ffffff');
    var b = document.getElementById('themeBtn'); if(b) b.setAttribute('aria-pressed', mode === 'dark' ? 'true' : 'false');
  }
  var themeBtn = document.getElementById('themeBtn');
  if(themeBtn){ apply(current()); themeBtn.addEventListener('click', function(){ apply(current() === 'dark' ? 'light' : 'dark'); }); }

  /* ---------- header: solid on scroll, hides while scrolling down ---------- */
  var nav = document.getElementById('nav'), last = 0;
  function onScroll(){
    var y = window.scrollY;
    nav.classList.toggle('stuck', y > 60);
    if(y > 420 && y > last && !document.body.classList.contains('menu-on')) nav.classList.add('hidden');
    else nav.classList.remove('hidden');
    last = y;
  }
  window.addEventListener('scroll', onScroll, {passive:true}); onScroll();

  /* ---------- drawer ---------- */
  var burger = document.getElementById('burger'), drawer = document.getElementById('drawer');
  if(burger && drawer){
    var links = drawer.querySelectorAll('a');
    links.forEach(function(a, i){ a.style.transitionDelay = (0.28 + i * 0.04) + 's'; });
    function setOpen(on){
      document.body.classList.toggle('menu-on', on);
      burger.setAttribute('aria-expanded', on ? 'true' : 'false');
    }
    burger.addEventListener('click', function(){ setOpen(!document.body.classList.contains('menu-on')); });
    links.forEach(function(a){ a.addEventListener('click', function(){ setOpen(false); }); });
  }

  /* ---------- top-bar ticker ---------- */
  var ticker = document.getElementById('tbTicker');
  if(ticker){
    var TITLES = [
      'Black Friday at CNE: up to 40% off annual packages',
      'Re-tuning your beIN receiver after a frequency change',
      "What's inside the AFC Asian Cup pass — and how to add it",
      'Public-viewing rights, explained for cafés and hotels',
      'Streaming on every screen with beIN CONNECT'
    ];
    var T = window.CNE_T || function(x){ return x; }, H = window.CNE_HREF || function(x){ return x; };
    var unit = TITLES.map(function(t){
      return '<span class="tb-item"><a href="' + H('articles.html') + '">' + T(t).replace(/&/g,'&amp;').replace(/</g,'&lt;') + '</a></span>';
    }).join('');
    var track = document.createElement('div');
    track.className = 'tb-track';
    track.innerHTML = unit + unit + unit + unit + unit + unit;
    ticker.appendChild(track);
    track.style.setProperty('--tb-t', Math.round(track.offsetWidth / 2 / 45) + 's');   /* 45px a second, however long the titles are */
  }

  /* ---------- reveal on scroll ---------- */
  var pv = document.querySelectorAll('.pv');
  if('IntersectionObserver' in window){
    var io = new IntersectionObserver(function(entries){
      entries.forEach(function(e){ if(e.isIntersecting){ e.target.classList.add('in'); io.unobserve(e.target); } });
    }, {rootMargin:'0px 0px -8% 0px'});
    pv.forEach(function(el){ io.observe(el); });
  } else pv.forEach(function(el){ el.classList.add('in'); });

  function norm(s){ return String(s || '').toLowerCase().replace(/\s+/g,' ').trim(); }

  /* ---------- FAQ: accordion + categories + search ---------- */
  var faq = document.getElementById('faqList');
  if(faq){
    var cats = document.querySelectorAll('.faq-cat'), search = document.getElementById('faqSearch');
    var count = document.getElementById('faqCount'), empty = document.getElementById('faqEmpty');
    var activeCat = 'all';

    faq.addEventListener('click', function(e){
      var q = e.target.closest('.qa-q'); if(!q) return;
      var item = q.parentNode, open = !item.classList.contains('open');
      item.classList.toggle('open', open);
      q.setAttribute('aria-expanded', open ? 'true' : 'false');
    });

    function run(){
      var term = norm(search && search.value), shown = 0;
      faq.querySelectorAll('.faq-group').forEach(function(g){
        var inCat = activeCat === 'all' || g.dataset.cat === activeCat, visible = 0;
        g.querySelectorAll('.qa').forEach(function(qa){
          var hit = inCat && (!term || norm(qa.textContent).indexOf(term) > -1);
          qa.classList.toggle('is-hidden', !hit);
          if(hit) visible++;
          if(term && hit && !qa.classList.contains('open')){ /* surface the answer when searching */
            qa.classList.add('open'); qa.querySelector('.qa-q').setAttribute('aria-expanded','true'); qa.dataset.auto = '1';
          } else if(!term && qa.dataset.auto){
            qa.classList.remove('open'); qa.querySelector('.qa-q').setAttribute('aria-expanded','false'); delete qa.dataset.auto;
          }
        });
        g.classList.toggle('is-hidden', !visible);
        shown += visible;
      });
      if(count){ var T = window.CNE_T || function(x){ return x; }; count.textContent = T(shown === 1 ? '{n} question' : '{n} questions').replace('{n}', shown); }
      if(empty) empty.classList.toggle('show', !shown);
    }
    cats.forEach(function(c){
      c.addEventListener('click', function(){
        activeCat = c.dataset.cat;
        cats.forEach(function(x){ x.classList.toggle('on', x === c); x.setAttribute('aria-pressed', x === c ? 'true' : 'false'); });
        run();
      });
    });
    if(search) search.addEventListener('input', run);

    /* deep link: faq.html#billing opens that category */
    var hash = location.hash.slice(1);
    if(hash){ var target = document.querySelector('.faq-cat[data-cat="' + hash + '"]'); if(target) target.click(); }
    run();
  }

  /* ---------- card filters (events, articles) ---------- */
  document.querySelectorAll('[data-filter-scope]').forEach(function(scope){
    var chips = scope.querySelectorAll('[data-filter]'), items = scope.querySelectorAll('[data-cat]');
    var input = scope.querySelector('[data-search]'), empty = scope.querySelector('.empty');
    var cat = 'all';
    function run(){
      var term = norm(input && input.value), shown = 0;
      items.forEach(function(it){
        var hit = (cat === 'all' || it.dataset.cat === cat) && (!term || norm(it.textContent).indexOf(term) > -1);
        it.classList.toggle('is-hidden', !hit);
        if(hit) shown++;
      });
      if(empty) empty.classList.toggle('show', !shown);
    }
    chips.forEach(function(c){
      c.addEventListener('click', function(){
        cat = c.dataset.filter;
        chips.forEach(function(x){ x.classList.toggle('on', x === c); x.setAttribute('aria-pressed', x === c ? 'true' : 'false'); });
        run();
      });
    });
    if(input) input.addEventListener('input', run);
  });
})();

/* ---------- motion: scroll reveals, word-by-word headings, counters, parallax (styles in pages.css) ---------- */
(function(){
  var main = document.querySelector('body.page main');
  if(!main || !('IntersectionObserver' in window)) return;
  var still = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  var vh = innerHeight;
  var below = function(el){ return el.getBoundingClientRect().top > vh * .92; };
  var shown = function(el){ var cs = getComputedStyle(el); return cs.display !== 'none' && cs.visibility !== 'hidden' && el.getClientRects().length; };
  var skip = function(el){ return el.closest('.pv:not(.in),.mo,[data-no-mo]') || /^(SCRIPT|STYLE|TEMPLATE|INPUT|SELECT|TEXTAREA|BR)$/.test(el.tagName); };

  /* cards: anything in a row of boxes that has its own surface; cover photos inside them drift on hover */
  function tagCard(el){
    var cs = getComputedStyle(el);
    var surface = (cs.backgroundColor !== 'rgba(0, 0, 0, 0)' && cs.backgroundColor !== 'transparent') || parseFloat(cs.borderTopWidth) > 0 || cs.backgroundImage !== 'none';
    if(surface && (el.tagName === 'A' || el.querySelector('a,button')) && el.offsetHeight > 90) el.classList.add('mo-card');
  }
  main.querySelectorAll('img').forEach(function(im){ if(getComputedStyle(im).objectFit === 'cover' && im.offsetWidth > 160) im.classList.add('mo-zoom'); });

  if(still) { main.querySelectorAll('section:not(:first-child) *').forEach(function(el){ if(el.parentElement && /grid|flex/.test(getComputedStyle(el.parentElement).display)) tagCard(el); }); return; }

  var io = new IntersectionObserver(function(es){
    es.forEach(function(e){ if(e.isIntersecting){ e.target.classList.add('in'); io.unobserve(e.target); if(e.target._count) e.target._count(); } });
  }, {rootMargin:'0px 0px -9% 0px'});
  function mark(el, kind, delay){
    if(skip(el) || !shown(el) || !below(el)) return;
    el.classList.add('mo'); if(kind) el.classList.add(kind);
    if(delay) el.style.setProperty('--mo-d', delay + 's');
    io.observe(el);
  }

  /* headings: wrap each word so it can rise from behind a mask (Arabic words keep their joined letters) */
  function words(h){
    if(skip(h) || !below(h) || h.querySelector('img,svg,input')) return;
    var i = 0;
    (function walk(node){
      Array.prototype.slice.call(node.childNodes).forEach(function(n){
        if(n.nodeType === 3){
          var parts = n.nodeValue.split(/(\s+)/), frag = document.createDocumentFragment();
          parts.forEach(function(w){
            if(!w) return;
            if(/^\s+$/.test(w)){ frag.appendChild(document.createTextNode(w)); return; }
            var o = document.createElement('span'), x = document.createElement('span');
            o.className = 'mo-w'; x.textContent = w; x.style.setProperty('--wi', i++); o.appendChild(x); frag.appendChild(o);
          });
          node.replaceChild(frag, n);
        } else if(n.nodeType === 1 && !/^(BR|BDI)$/.test(n.tagName) && getComputedStyle(n).display === 'inline') walk(n);
        else if(n.nodeType === 1){ var o2 = document.createElement('span'), x2 = document.createElement('span'); o2.className = 'mo-w'; x2.style.setProperty('--wi', i++); n.parentNode.replaceChild(o2, n); x2.appendChild(n); o2.appendChild(x2); }
      });
    })(h);
    h.classList.add('mo-h', 'mo'); h.style.opacity = 1; h.style.transform = 'none';
    io.observe(h);
  }

  /* counters: plain numbers in stat blocks count up when they come into view */
  function counter(b){
    var t = b.textContent.trim(), m = t.match(/^([^\d]*)([\d,]+)([^\d]*)$/);
    if(!m || b.children.length) return;
    var end = parseInt(m[2].replace(/,/g, ''), 10);
    if(!end || (end > 1900 && end < 2100) || !below(b)) return;
    var comma = m[2].indexOf(',') > -1;
    b.textContent = m[1] + '0' + m[3];
    b._count = function(){
      var t0 = performance.now(), dur = Math.min(1800, 900 + end * 4);
      (function step(now){
        var k = Math.min(1, (now - t0) / dur), v = Math.round(end * (1 - Math.pow(1 - k, 3)));
        b.textContent = m[1] + (comma ? v.toLocaleString('en-US') : v) + m[3];
        if(k < 1) requestAnimationFrame(step);
      })(t0);
    };
    io.observe(b);
  }

  /* the older whole-block fade hands below-the-fold blocks over to these finer reveals */
  main.querySelectorAll('section:not(:first-child) .pv').forEach(function(el){ if(below(el)) el.classList.remove('pv'); else el.classList.add('in'); });
  var sections = Array.prototype.slice.call(main.children).filter(function(s){ return s.tagName === 'SECTION'; });
  sections.forEach(function(sec, si){
    if(si === 0) return; /* the hero plays in with CSS */
    var root = sec.querySelector(':scope > .wrap') || sec;
    sec.querySelectorAll('h2,h3[class*="-h"],[class*="-h2"]').forEach(function(h){ if(!h.closest('a,button,li,td')) words(h); });
    (function walk(el, depth){
      Array.prototype.slice.call(el.children).forEach(function(c){
        if(skip(c) || c.classList.contains('mo-h') || !shown(c)) return;
        var cs = getComputedStyle(c), kids = Array.prototype.slice.call(c.children).filter(shown);
        var row = /grid|flex/.test(cs.display) && kids.length > 1 && kids.every(function(k){ return k.offsetHeight > 44; });
        var big = c.offsetHeight > vh * .7 && kids.length > 0 && depth < 4;
        if(c.tagName === 'IMG' || c.tagName === 'FIGURE' || c.tagName === 'IFRAME') mark(c, 'mo-img');
        else if(row){
          var cols = new Set(kids.map(function(k){ return Math.round(k.getBoundingClientRect().left); })).size;
          kids.forEach(function(k, i){
            tagCard(k);
            if(k.classList.contains('mo-h')) return;
            var isMedia = k.tagName === 'FIGURE' || k.tagName === 'IMG' || (k.querySelector(':scope > img') && k.children.length === 1);
            var side = cols === 2 && kids.length === 2 ? (i === 0 ? 'mo-l' : 'mo-r') /* the Arabic stylesheet mirrors these */ : 'mo-s';
            mark(k, isMedia ? 'mo-img' : side, Math.min(i % Math.max(cols, 1) + Math.floor(i / Math.max(cols, 1)) * .5, 6) * .08);
          });
        }
        else if(big || (c.tagName === 'DIV' && !c.className && kids.length)) walk(c, depth + 1);
        else mark(c, '', 0);
      });
    })(root, 0);
    /* a full-bleed photo behind a section drifts slower than the page */
    var bg = sec.querySelector(':scope > img, :scope > [class*="-bg"]');
    if(bg && getComputedStyle(bg).position === 'absolute') { bg.classList.add('mo-par'); }
  });
  main.querySelectorAll('[class*="stat"] b,[class*="-strip"] b,.ab-badge b').forEach(counter);

  /* footer columns follow the same rhythm */
  document.querySelectorAll('footer .f-top > *').forEach(function(c, i){ mark(c, '', i * .08); });

  /* parallax + reading progress, one frame at a time */
  var par = Array.prototype.slice.call(document.querySelectorAll('.mo-par, body.page main > section:first-child :is([class$="-media"],[class$="-banner"]) img'));
  var prog = document.createElement('div'); prog.className = 'mo-prog'; prog.setAttribute('aria-hidden', 'true'); document.body.appendChild(prog);
  var ticking = false;
  function frame(){
    ticking = false;
    var max = document.documentElement.scrollHeight - innerHeight;
    prog.style.setProperty('--p', max > 0 ? (scrollY / max).toFixed(4) : 0);
    par.forEach(function(el){
      var r = el.parentElement.getBoundingClientRect();
      if(r.bottom < 0 || r.top > innerHeight) return;
      var k = (r.top + r.height / 2 - innerHeight / 2) / innerHeight;
      el.style.translate = '0 ' + (k * -46).toFixed(1) + 'px';
      if(!el._sc){ el._sc = 1; el.style.scale = '1.12'; }
    });
  }
  addEventListener('scroll', function(){ if(!ticking){ ticking = true; requestAnimationFrame(frame); } }, {passive:true});
  addEventListener('resize', function(){ vh = innerHeight; frame(); });
  frame();
})();
