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
