#!/usr/bin/env python3
"""Client preview of the BOX OFFICE monthly schedule, with placeholder movies: demo-box-office.html (+ ar/).
It is the real BOX OFFICE page with a sample schedule; no page links to it and search engines are told to skip it.
Run after build_offer_pages.py and before build_arabic.py. Delete this file and the page once the real schedule is in."""
import re
from build_offer_pages import ROOT, ico
from build_services_page import schedule

SAMPLE = [
    dict(channel='BOX OFFICE 1', title='Movie name 1', start='2026-12-31', end='2027-01-13', about='Action · 2h 10m'),
    dict(channel='BOX OFFICE 1', title='Movie name 2', start='2027-01-14', end='2027-01-31', about='Comedy · 1h 45m'),
    dict(channel='BOX OFFICE 2', title='Movie name 3', start='2026-12-31', end='2027-01-20', about='Drama · 2h 00m'),
    dict(channel='BOX OFFICE 2', title='Movie name 4', start='2027-01-21', end='2027-01-31', about='Family · 1h 35m'),
]

if __name__ == '__main__':
    s = (ROOT / 'offer-box-office.html').read_text(encoding='utf-8')
    s = re.sub(r'<div class="bo-sched".*?</div><!--/bo-sched-->|<p class="bo-next">.*?</p>', '', s, flags=re.S)
    note = f'<p class="bo-demo">{ico("info")}<span>Design preview: the movie names, posters and dates below are placeholders.</span></p>'
    assert '<p class="bo-stale"' in s
    s = s.replace('<p class="bo-stale"', note + schedule(SAMPLE) + '<p class="bo-stale"', 1)
    s = s.replace('offer-box-office.html', 'demo-box-office.html').replace('</title>', '</title>\n<meta name="robots" content="noindex,nofollow">', 1)
    (ROOT / 'demo-box-office.html').write_text(s, encoding='utf-8')
    print('wrote demo-box-office.html')
