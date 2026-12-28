"""Write the copy of Monetra that runs inside Claude, from index.html.

Usage: python3 tools/make-artifact.py OUTPUT.html

The two copies share all app code. The Claude copy has no manifest, icons or
service worker, and carries a search description instead.
"""
import re
import sys
from pathlib import Path

SEARCH = (
    "Monetra is a personal income and expense tracker for phones and computers. "
    "You log spending with a name, shop, items and tags, fill in daily income that changes from day to day, "
    "and keep a card for each source such as daily work, salary, rent or business. "
    "A blue dashboard shows what is left this month over a day-by-day chart, and Analytics covers weeks, months and years, "
    "like a budgeting or money manager app. Amounts are in rufiyaa with US dollars alongside."
)

html = (Path(__file__).resolve().parent.parent / "index.html").read_text(encoding="utf-8")
html, n = re.subn(
    r"<!-- installable app only -->.*?<!-- /installable app only -->",
    f'<meta name="claude:search" content="{SEARCH}">\n<meta name="theme-color" content="#2b59c8">',
    html, flags=re.S)
html, m = re.subn(r"if\('serviceWorker' in navigator\).*\n", "", html)
if (n, m) != (1, 1):
    sys.exit("index.html no longer has the markers this script replaces")
Path(sys.argv[1]).write_text(html, encoding="utf-8")
