#!/usr/bin/env python3
"""Rebuild the body of events.html as CNE's match schedule ("Today's matches"), like the Events page of
https://www.cne-eg.com/todayevents.aspx. The fixtures live in assets/matches.js (edited by CNE); events.html?demo=1
fills the schedule with clearly labelled sample fixtures for previewing the design.
events.html stays a hand-kept page (its header/footer come from the site); this script rewrites the hero copy and
everything between the hero and </main>. Run from the repo root:  python3 tools/build_events_page.py"""
import sys, re, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from build_offer_pages import ROOT, ico, e, btn, sec_head, section, card

P = ROOT / 'events.html'
START, END = '<!-- EVENTS:START -->', '<!-- EVENTS:END -->'

HERO_TITLE = '<h1 class="ph-title">Today’s matches<span>on beIN.</span></h1>'
HERO_LEAD = ('<p class="ph-lead">Kick-off times and channels for the matches on beIN SPORTS this week. '
             'Pick a day, follow your tournament and add matches to your calendar. All times are Cairo time.</p>')
HERO_FACTS = ('<div class="ph-facts" id="mxFacts" aria-live="polite"><span><b id="mxFM">–</b> matches today</span>'
              '<span><b id="mxFT">–</b> tournaments</span><span><b id="mxFC">–</b> channels</span></div>')

def schedule():
    return (f'<section class="op-sec mx-sec" id="schedule"><div class="wrap">'
            f'<div class="mx-demo" id="mxDemo" hidden>{ico("info")}<span><b>Sample schedule.</b> These fixtures are for previewing the page design only — they are not real matches.</span></div>'
            f'<div class="mx-next" id="mxNext" hidden></div>'
            f'<div class="mx-bar">'
            f'<div class="mx-days" id="mxDays" role="tablist" aria-label="Choose a day"></div>'
            f'<label class="mx-search">{ico("search")}<span class="sr-only">Search by team</span>'
            f'<input id="mxQ" type="search" placeholder="Search a team or tournament" autocomplete="off"></label></div>'
            f'<div class="mx-tours" id="mxTours" role="group" aria-label="Filter by tournament"></div>'
            f'<p class="mx-count" id="mxCount" role="status" aria-live="polite"></p>'
            f'<div class="mx-list" id="mxList"></div>'
            f'<div class="mx-empty" id="mxEmpty" hidden>'
            f'<span class="mx-empty-ico">{ico("tv")}</span><h3 id="mxEmptyT">No matches today</h3><p id="mxEmptyP"></p>'
            f'<div class="op-cta" id="mxEmptyCta"></div></div>'
            f'<p class="mx-note">{ico("clock")}Times are Cairo time. Channels and kick-off times can change at short notice — check your receiver’s TV guide on match day.</p>'
            f'</div></section>')

def watch():
    items = [card('trophy', 'beIN sports packages', 'ULTIMATE, PREMIUM, TOGETHER and BASIC — compare channels, prices and what each one covers.', 'packages.html#g-bein', 'Compare packages'),
             card('star', 'AFCON 2027', 'Every match of the Africa Cup of Nations 2027, live on beIN SPORTS.', 'offer-afcon-2027.html', 'See the offer'),
             card('globe', 'AFC Asian Cup 2027', 'The tournament package for the AFC Asian Cup 2027.', 'package-bein-afc-asian-cup-2027.html', 'View package'),
             card('mobile', 'beIN CONNECT', 'Watch live matches on your phone, tablet, laptop or smart TV, wherever you are.', 'services.html#connect', 'Stream anywhere')]
    return section(sec_head('Watch every match', 'Get the channels', 'Subscribe or upgrade to watch the matches on beIN SPORTS at home and on the go.', 'for the big games.')
                   + f'<div class="op-cards mx-four">{"".join(items)}</div>', alt=True)

def help_():
    return section(
        '<div class="mx-help">'
        f'<div class="mx-help-c"><span class="mx-help-ico">{ico("tv")}</span><div><h3>Channel missing on match day?</h3>'
        '<p>If a beIN SPORTS channel has gone dark after a frequency change, re-tune your receiver — it only takes a few minutes.</p>'
        f'<div class="op-cta">{btn("Tuning guide", "services.html#tuning", "red", "arrow")}{btn("Call 16162", "tel:16162", "line", "phone")}</div></div></div>'
        f'<div class="mx-help-c"><span class="mx-help-ico">{ico("coffee")}</span><div><h3>Showing the match at your café?</h3>'
        '<p>Screening beIN SPORTS to customers needs a commercial licence. Cafés, hotels and venues can subscribe through CNE.</p>'
        f'<div class="op-cta">{btn("beIN in cafés", "offer-bein-in-cafes.html", "red", "arrow")}{btn("CNE Business", "services.html#business", "line", "briefcase")}</div></div></div>'
        '</div>')

JS = r'''<script src="assets/matches.js"></script>
<script>
(function(){
  "use strict";
  var DAYS_AHEAD = 7, LIVE_MIN = 115;
  var demo = /[?&]demo=1\b/.test(location.search);
  var $ = function(id){ return document.getElementById(id); };
  var ICAL = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3.5" y="5" width="17" height="15.5" rx="2.5"/><path d="M3.5 10h17M8 3v4M16 3v4M12 13.5v4M10 15.5h4"/></svg>';
  var ITV = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="6" width="18" height="12" rx="2"/><path d="M8 21h8M12 18v3"/></svg>';
  var IMIC = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5.5 11a6.5 6.5 0 0 0 13 0M12 17.5V21"/></svg>';
  function esc(s){ return String(s == null ? '' : s).replace(/[&<>"]/g, function(c){ return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]; }); }

  /* ---- Cairo wall-clock (handles daylight saving through Intl) ---- */
  var fmt = new Intl.DateTimeFormat('en-GB', {timeZone:'Africa/Cairo', year:'numeric', month:'2-digit', day:'2-digit', hour:'2-digit', minute:'2-digit', hourCycle:'h23'});
  function cairoNow(){
    var p = {}; fmt.formatToParts(new Date()).forEach(function(x){ p[x.type] = x.value; });
    return { date: p.year + '-' + p.month + '-' + p.day, min: Date.UTC(+p.year, +p.month - 1, +p.day, +p.hour, +p.minute) / 60000 };
  }
  function addDays(iso, n){ var d = new Date(iso + 'T00:00:00Z'); d.setUTCDate(d.getUTCDate() + n); return d.toISOString().slice(0, 10); }
  function kick(m){ var a = m.date.split('-'), t = (m.time || '00:00').split(':'); return Date.UTC(+a[0], +a[1] - 1, +a[2], +t[0], +t[1]) / 60000; }
  /* text templates: {x} placeholders keep the word order translatable (the Arabic build translates the templates) */
  function L(s, v){ for(var k in v) s = s.split('{' + k + '}').join(v[k]); return s; }
  function nMatches(n){ return L(n === 1 ? '{n} match' : '{n} matches', {n:n}); }
  var LOC = document.documentElement.lang === 'ar' ? 'ar-EG-u-nu-latn' : 'en-GB';
  function dayName(iso, i){
    var d = new Date(iso + 'T12:00:00Z');
    return { top: i === 0 ? 'Today' : i === 1 ? 'Tomorrow' : d.toLocaleDateString(LOC, {weekday:'short', timeZone:'UTC'}),
             bot: d.toLocaleDateString(LOC, {day:'numeric', month:'short', timeZone:'UTC'}),
             long: d.toLocaleDateString(LOC, {weekday:'long', day:'numeric', month:'long', timeZone:'UTC'}) };
  }

  var TT = window.CNE_T || function(x){ return x; }, VS = TT('vs');   /* team / tournament names are looked up in the Arabic dictionary at runtime */
  var now = cairoNow(), today = now.date;
  var DATES = []; for(var i = 0; i < DAYS_AHEAD; i++) DATES.push(addDays(today, i));

  /* ---- sample fixtures for ?demo=1 (preview only) ---- */
  function sample(){
    var T = [
      ['UEFA Champions League', 'League phase', [['Real Madrid','Manchester City'],['Bayern Munich','Inter'],['Arsenal','Barcelona'],['PSG','Liverpool']], ['beIN SPORTS 1','beIN SPORTS 2','beIN SPORTS 3']],
      ['Premier League', 'Matchday 19', [['Liverpool','Chelsea'],['Manchester United','Tottenham'],['Newcastle','Aston Villa'],['Arsenal','Brighton']], ['beIN SPORTS 1','beIN SPORTS 2']],
      ['LaLiga', 'Matchday 18', [['Barcelona','Sevilla'],['Atlético Madrid','Real Sociedad'],['Real Madrid','Valencia']], ['beIN SPORTS 3','beIN SPORTS 4']],
      ['Serie A', 'Matchday 17', [['Juventus','AC Milan'],['Napoli','Roma'],['Inter','Lazio']], ['beIN SPORTS 5','beIN SPORTS 6']],
      ['Ligue 1', 'Matchday 16', [['PSG','Marseille'],['Lyon','Monaco']], ['beIN SPORTS 7']]
    ];
    var times = ['15:00','17:30','19:00','20:00','22:00'], out = [], n = 0;
    DATES.forEach(function(d, di){
      if(di === 3) return; /* one quiet day */
      var k = di === 0 ? 4 : 2 + (di % 3);
      for(var j = 0; j < k; j++){
        var t = T[(di + j) % T.length], f = t[2][(n++) % t[2].length];
        var tm = di === 0 && j === 0 ? (function(){ var h = Math.floor(((now.min % 1440) - 40 + 1440) % 1440 / 60); return ('0' + h).slice(-2) + ':00'; })() : times[(j + di) % times.length];
        out.push({date:d, time:tm, tournament:t[0], stage:t[1], home:f[0], away:f[1], channel:t[3][j % t[3].length], commentator:''});
      }
    });
    return out;
  }

  var ALL = (demo ? sample() : (window.CNE_MATCHES || [])).filter(function(m){ return m && m.date && m.home && m.away; })
    .map(function(m, i){ m._k = kick(m); m._id = i; return m; })
    .filter(function(m){ return DATES.indexOf(m.date) > -1; })
    .sort(function(a, b){ return a._k - b._k || String(a.tournament).localeCompare(b.tournament); });
  if(demo) $('mxDemo').hidden = false;

  var st = { day: today, tour: '', q: '' };

  function status(m){
    var d = now.min - m._k;
    if(d >= LIVE_MIN) return { c:'ft', t:'Ended' };
    if(d >= 0) return { c:'live', t:'Live' };
    var left = -d;
    if(left < 60) return { c:'soon', t:L('In {n} min', {n:left}) };
    if(left < 12 * 60) return { c:'soon', t:L('In {h}h {m}m', {h:Math.floor(left / 60), m:('0' + left % 60).slice(-2)}) };
    return null;
  }
  function crest(name){
    var w = String(name).replace(/[^A-Za-z\u00C0-\u024F\u0600-\u06FF ]/g, '').split(/\s+/).filter(Boolean);
    var ini = (w.length > 1 ? w[0][0] + w[1][0] : (w[0] || '?').slice(0, 2)).toUpperCase();
    var h = 0; for(var i = 0; i < name.length; i++) h = (h * 31 + name.charCodeAt(i)) % 360;
    return '<i class="mx-crest" style="--h:' + h + '" aria-hidden="true">' + esc(ini) + '</i>';
  }
  function row(m, showDate){
    var s = status(m), di = DATES.indexOf(m.date);
    return '<article class="mx-row' + (s ? ' is-' + s.c : '') + '">'
      + '<div class="mx-when"><b>' + esc(m.time) + '</b>' + (showDate ? '<small>' + esc(dayName(m.date, di).top + ' · ' + dayName(m.date, di).bot) + '</small>' : '')
      + (s ? '<span class="mx-st mx-st-' + s.c + '">' + (s.c === 'live' ? '<i></i>' : '') + s.t + '</span>' : '') + '</div>'
      + '<div class="mx-teams"><span class="mx-team">' + crest(m.home) + '<b>' + esc(TT(m.home)) + '</b></span><span class="mx-vs">' + VS + '</span><span class="mx-team mx-away"><b>' + esc(TT(m.away)) + '</b>' + crest(m.away) + '</span></div>'
      + '<div class="mx-meta">' + (showDate || st.tour ? '' : '') + (m.stage ? '<span class="mx-stage">' + esc(TT(m.stage)) + '</span>' : '')
      + '<span class="mx-ch">' + ITV + esc(m.channel || 'beIN SPORTS') + '</span>'
      + (m.commentator ? '<span class="mx-com">' + IMIC + esc(m.commentator) + '</span>' : '') + '</div>'
      + (s && s.c === 'ft' ? '<span class="mx-cal-x"></span>' : '<button type="button" class="mx-cal" data-id="' + m._id + '" aria-label="' + L('Add {match} to your calendar', {match:esc(TT(m.home) + ' – ' + TT(m.away))}) + '">' + ICAL + '<span>Add to calendar</span></button>')
      + '</article>';
  }

  function renderDays(){
    $('mxDays').innerHTML = DATES.map(function(d, i){
      var n = ALL.filter(function(m){ return m.date === d; }).length, nm = dayName(d, i), on = d === st.day && !st.q;
      return '<button type="button" role="tab" class="mx-day' + (on ? ' on' : '') + (n ? '' : ' none') + '" aria-selected="' + on + '" data-d="' + d + '">'
        + '<span>' + nm.top + '</span><b>' + nm.bot + '</b><em>' + (n ? nMatches(n) : 'No matches') + '</em></button>';
    }).join('');
  }
  function renderTours(list){
    var t = {}; list.forEach(function(m){ t[m.tournament] = (t[m.tournament] || 0) + 1; });
    var keys = Object.keys(t).sort(function(a, b){ return t[b] - t[a] || a.localeCompare(b); });
    if(st.tour && !t[st.tour]) st.tour = '';
    $('mxTours').hidden = keys.length < 2;
    $('mxTours').innerHTML = '<button type="button" class="mx-tour' + (st.tour ? '' : ' on') + '" data-t="" aria-pressed="' + !st.tour + '">' + 'All tournaments' + ' <i>' + list.length + '</i></button>'
      + keys.map(function(k){ var on = k === st.tour; return '<button type="button" class="mx-tour' + (on ? ' on' : '') + '" data-t="' + esc(k) + '" aria-pressed="' + on + '">' + esc(TT(k)) + ' <i>' + t[k] + '</i></button>'; }).join('');
  }
  function renderNext(){
    var nx = ALL.filter(function(m){ return now.min - m._k < LIVE_MIN; })[0], el = $('mxNext');
    if(!nx){ el.hidden = true; return; }
    var s = status(nx), di = DATES.indexOf(nx.date), nm = dayName(nx.date, di);
    el.hidden = false;
    el.innerHTML = '<span class="mx-next-k">' + (s && s.c === 'live' ? '<i></i>Live now' : 'Next up') + '</span>'
      + '<b class="mx-next-m">' + esc(TT(nx.home)) + ' <em>' + VS + '</em> ' + esc(TT(nx.away)) + '</b>'
      + '<span class="mx-next-i">' + esc(TT(nx.tournament)) + ' · ' + esc(nm.top) + ' ' + esc(nx.time) + ' · ' + esc(nx.channel || 'beIN SPORTS') + (s && s.c === 'soon' ? ' · ' + s.t : '') + '</span>'
      + (s && s.c === 'live' ? '' : '<button type="button" class="mx-cal mx-cal-w" data-id="' + nx._id + '">' + ICAL + '<span>Add to calendar</span></button>');
  }
  function facts(){
    if(!ALL.length){ $('mxFacts').innerHTML = '<span>beIN SPORTS</span><span>All times Cairo time</span><span>Updated by CNE</span>'; return; }
    var t = ALL.filter(function(m){ return m.date === today; }), tt = {}, cc = {};
    t.forEach(function(m){ tt[m.tournament] = 1; cc[m.channel] = 1; });
    $('mxFM').textContent = t.length; $('mxFT').textContent = Object.keys(tt).length; $('mxFC').textContent = Object.keys(cc).length;
  }

  function render(){
    now = cairoNow();
    renderDays(); renderNext(); facts();
    var q = st.q.toLowerCase(), list;
    if(q){
      list = ALL.filter(function(m){ return (m.home + ' ' + m.away + ' ' + m.tournament + ' ' + TT(m.home) + ' ' + TT(m.away) + ' ' + TT(m.tournament) + ' ' + (m.channel || '')).toLowerCase().indexOf(q) > -1; });
      renderTours(list);
    } else {
      list = ALL.filter(function(m){ return m.date === st.day; });
      renderTours(list);
    }
    var shown = st.tour ? list.filter(function(m){ return m.tournament === st.tour; }) : list;
    var html = '';
    if(q){
      DATES.forEach(function(d, i){
        var g = shown.filter(function(m){ return m.date === d; }); if(!g.length) return;
        html += '<section class="mx-group"><h3 class="mx-gh"><span>' + esc(dayName(d, i).long) + '</span><i>' + g.length + '</i></h3>' + g.map(function(m){ return row(m, false); }).join('') + '</section>';
      });
    } else {
      var order = []; shown.forEach(function(m){ if(order.indexOf(m.tournament) < 0) order.push(m.tournament); });
      order.forEach(function(t){
        var g = shown.filter(function(m){ return m.tournament === t; });
        html += '<section class="mx-group"><h3 class="mx-gh"><span>' + esc(TT(t)) + '</span><i>' + g.length + '</i></h3>' + g.map(function(m){ return row(m, false); }).join('') + '</section>';
      });
    }
    $('mxList').innerHTML = html;
    var di = DATES.indexOf(st.day), nm = dayName(st.day, di);
    $('mxCount').textContent = q ? (shown.length ? L('{matches} this week for “{q}”', {matches:nMatches(shown.length), q:st.q}) : '')
      : (shown.length ? nMatches(shown.length) + ' · ' + nm.long : '');
    var empty = !shown.length; $('mxEmpty').hidden = !empty;
    if(empty){
      var later = ALL.filter(function(m){ return m.date > st.day; })[0], cta = '';
      if(q){ $('mxEmptyT').textContent = 'No matches found'; $('mxEmptyP').textContent = L('Nothing this week matches “{q}”. Check the spelling, or browse by day.', {q:st.q}); cta = '<button type="button" class="op-btn line" data-clear>Clear search</button>'; }
      else if(!ALL.length){ $('mxEmptyT').textContent = 'The match schedule is on its way'; $('mxEmptyP').textContent = 'This week’s fixtures haven’t been added yet. In the meantime, your receiver’s TV guide shows every match on beIN SPORTS, or call 16162.'; cta = '<a class="op-btn red" href="packages.html#g-bein">beIN packages</a><a class="op-btn line" href="tel:16162">Call 16162</a>'; }
      else { $('mxEmptyT').textContent = di === 0 ? 'No matches today' : di === 1 ? 'No matches tomorrow' : L('No matches on {day}', {day:nm.long}); $('mxEmptyP').textContent = later ? L('The next matches are on {day}.', {day:dayName(later.date, DATES.indexOf(later.date)).long}) : 'There are no more matches scheduled this week.'; cta = later ? '<button type="button" class="op-btn red" data-go="' + later.date + '">' + L('See {day}’s matches', {day:esc(dayName(later.date, DATES.indexOf(later.date)).top)}) + '</button>' : ''; }
      $('mxEmptyCta').innerHTML = cta;
    }
  }

  /* ---- add to calendar (.ics, Cairo time) ---- */
  function ics(m){
    var p = function(n){ return ('0' + n).slice(-2); }, s = m.date.replace(/-/g, '') + 'T' + m.time.replace(':', '') + '00';
    var e = new Date((m._k + 120) * 60000), end = e.getUTCFullYear() + p(e.getUTCMonth() + 1) + p(e.getUTCDate()) + 'T' + p(e.getUTCHours()) + p(e.getUTCMinutes()) + '00';
    var esc2 = function(t){ return String(t).replace(/([,;\\])/g, '\\$1'); };
    var body = ['BEGIN:VCALENDAR','VERSION:2.0','PRODID:-//CNE//Match schedule//EN','BEGIN:VEVENT',
      'UID:' + s + '-' + (m.home + m.away).replace(/\W/g, '') + '@cne-eg.com','DTSTAMP:' + new Date().toISOString().replace(/[-:]/g, '').slice(0, 15) + 'Z',
      'DTSTART;TZID=Africa/Cairo:' + s, 'DTEND;TZID=Africa/Cairo:' + end,
      'SUMMARY:' + esc2(m.home + ' vs ' + m.away + ' (' + (m.channel || 'beIN SPORTS') + ')'),
      'DESCRIPTION:' + esc2(L('{tournament} — live on {channel}.', {tournament:m.tournament + (m.stage ? ' · ' + m.stage : ''), channel:m.channel || 'beIN SPORTS'})),
      'BEGIN:VALARM','TRIGGER:-PT15M','ACTION:DISPLAY','DESCRIPTION:Kick-off in 15 minutes','END:VALARM','END:VEVENT','END:VCALENDAR'].join('\r\n');
    var a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([body], {type:'text/calendar'}));
    a.download = (m.home + '-vs-' + m.away).replace(/[^\w-]+/g, '-').toLowerCase() + '.ics';
    document.body.appendChild(a); a.click(); setTimeout(function(){ URL.revokeObjectURL(a.href); a.remove(); }, 500);
  }

  document.addEventListener('click', function(ev){
    var t = ev.target.closest('.mx-day, .mx-tour, .mx-cal, [data-go], [data-clear]'); if(!t) return;
    if(t.classList.contains('mx-day')){ st.day = t.dataset.d; st.tour = ''; st.q = ''; $('mxQ').value = ''; render(); }
    else if(t.classList.contains('mx-tour')){ st.tour = t.dataset.t; render(); }
    else if(t.classList.contains('mx-cal')){ var m = ALL.filter(function(x){ return x._id === +t.dataset.id; })[0]; if(m) ics(m); }
    else if(t.hasAttribute('data-go')){ st.day = t.dataset.go; st.tour = ''; render(); $('mxDays').scrollIntoView({block:'nearest', behavior:'smooth'}); }
    else { st.q = ''; $('mxQ').value = ''; render(); }
  });
  $('mxQ').addEventListener('input', function(){ st.q = this.value.trim(); st.tour = ''; render(); });
  render();
  setInterval(render, 60000);
})();
</script>'''

def build():
    s = P.read_text(encoding='utf-8')
    s = re.sub(r'<h1 class="ph-title">.*?</h1>', HERO_TITLE, s, count=1, flags=re.S)
    s = re.sub(r'<p class="ph-lead">.*?</p>', HERO_LEAD, s, count=1, flags=re.S)
    s = re.sub(r'<div class="ph-facts"[^>]*>.*?</div>', HERO_FACTS, s, count=1, flags=re.S)
    body = START + '\n' + schedule() + watch() + help_() + '\n' + END + '\n'
    if START in s:
        s = re.sub(re.escape(START) + r'.*?' + re.escape(END) + r'\n?', lambda m: body, s, count=1, flags=re.S)
    else:
        a = s.index('<!-- ============ FEATURED EVENT')
        b = s.index('</main>')
        s = s[:a] + body + s[b:]
    for css in ('offer.css', 'events.css'):
        if f'assets/{css}' not in s:
            s = s.replace('<link rel="stylesheet" href="assets/responsive.css">', f'<link rel="stylesheet" href="assets/{css}">\n<link rel="stylesheet" href="assets/responsive.css">', 1)
    s = re.sub(r'<script src="assets/matches\.js"></script>\n<script>\n\(function\(\)\{\n  "use strict";\n  var DAYS_AHEAD.*?</script>\n', '', s, flags=re.S)
    s = s.replace('<script src="assets/cne-shared.js"></script>', '<script src="assets/cne-shared.js"></script>\n' + JS, 1)
    s = re.sub(r'<title>.*?</title>', '<title>Today’s matches on beIN — CNE Events</title>', s, count=1, flags=re.S)
    s = re.sub(r'(<meta name="description" content=")[^"]*', r'\1Today’s matches on beIN SPORTS: kick-off times (Cairo time), channels and tournaments for the week, from CNE.', s, count=1)
    return s

if __name__ == '__main__':
    P.write_text(build(), encoding='utf-8')
    print('wrote events.html')
