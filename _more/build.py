# Makes more/list.json and the card icons for the "More games" page inside our games: python3 _more/build.py [--check]
# _more/games.json: one line per game that is LIVE in a store. g = short name, n = name, i = App Store number, a = Google Play package, kids = 1 only if it suits children under 13.
# Taglines come from _i18n/*.txt and index.html, or from _more/taglines.json for games without a card on the home page. Loops: _more/clips.py
import json, re, os, sys, html
from PIL import Image
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); os.chdir(R); LANGS = ['es', 'pt', 'fr', 'de', 'it', 'ru', 'tr', 'ar', 'hi', 'id', 'th', 'vi', 'ja', 'ko', 'zh', 'ta']; bad = []
own = json.load(open('_more/taglines.json')); page = open('index.html').read(); tr = {l: {p[0]: p[1] for p in (x.rstrip('\n').split('|') for x in open(f'_i18n/{l}.txt')) if len(p) >= 3} for l in LANGS}
en = {m[1]: html.unescape(m[2]).strip() for m in re.finditer(r'card-icon" src="assets/([a-z]+)\.png".*?card-tagline">([^<]+)', page, re.S)}
out = []
for q in json.load(open('_more/games.json')):
    g = q['g']; t = dict(own[g]) if g in own else {'en': en.get(g), **{l: tr[l].get(g) for l in LANGS}}
    for l in ['en'] + LANGS:
        if not t.get(l): bad.append(f'{g}: no tagline in {l}')
    if not re.fullmatch(r'\d{9,10}', q.get('i', '000000000')) or not re.fullmatch(r'[a-z]+(\.[a-z0-9]+)+', q.get('a', 'a.b')) or not ('i' in q or 'a' in q): bad.append(g + ': store ids')
    src = next((f for f in (f'_more/src/{g}.png', f'assets/{g}.png') if os.path.exists(f)), None)
    if not src: bad.append(g + ': no icon')
    elif '--check' not in sys.argv: Image.open(src).convert('RGB').resize((192, 192), Image.LANCZOS).save(f'more/{g}.webp', quality=84, method=6)
    out.append({k: v for k, v in q.items()} | ({'m': 1} if os.path.exists(f'more/{g}-play.webp') else {}) | {'t': t})
if len({q['g'] for q in out}) != len(out): bad.append('a game is listed twice')
s = json.dumps({'v': 1, 'pt': '2212886', 'games': out}, ensure_ascii=False, separators=(',', ':'))
if '--check' in sys.argv:
    if open('more/list.json').read() != s: bad.append('more/list.json is out of date')
else: open('more/list.json', 'w').write(s)
print('\n'.join(bad) or f"ok: {len(out)} games, {sum('i' in q for q in out)} on the App Store, {sum('a' in q for q in out)} on Google Play, {len(s)//1024} KB"); sys.exit(bool(bad))
