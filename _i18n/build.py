#!/usr/bin/env python3
"""Builds /<lang>/index.html for every _i18n/<lang>.txt from the English index.html.

Run after ANY change to index.html:   python3 _i18n/build.py
Store links, videos, icons and layout come from index.html; only the words come from _i18n.
New app card? Add one line `slug|tagline|description` to every _i18n/*.txt and its facts to FACTS.
`--check` fails if a page is out of date, a translation is missing, or English wording changed.
Once the translations match the new English wording, run with --accept.
"""
import hashlib, html, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://singaporesdk.github.io/'
# folder: (hreflang, name shown in the picker, right-to-left)
LANGS = {
    'en': ('en', 'English', 0), 'es': ('es', 'Español', 0), 'pt': ('pt', 'Português', 0),
    'fr': ('fr', 'Français', 0), 'de': ('de', 'Deutsch', 0), 'it': ('it', 'Italiano', 0),
    'ru': ('ru', 'Русский', 0), 'tr': ('tr', 'Türkçe', 0), 'ar': ('ar', 'العربية', 1),
    'ur': ('ur', 'اردو', 1), 'hi': ('hi', 'हिन्दी', 0), 'bn': ('bn', 'বাংলা', 0),
    'ta': ('ta', 'தமிழ்', 0), 'id': ('id', 'Bahasa Indonesia', 0), 'th': ('th', 'ไทย', 0),
    'vi': ('vi', 'Tiếng Việt', 0), 'ja': ('ja', '日本語', 0), 'ko': ('ko', '한국어', 0),
    'zh': ('zh-Hans', '简体中文', 0), 'zh-hant': ('zh-Hant', '繁體中文', 0),
}
# F free with ads, f free, a no ads, N no account, P optional purchases, O offline, number = languages
FACTS = {
    'buskaki': '', 'expirydatetracker': '', 'passportphoto': '', 'pinned-tabs-keeper': '', 'cookiemaster': '',
    'counteverypenny': 'N', 'unpack': 'f a O', 'callmelater': '17', 'cubecoach': 'F 17 O', 'makerlink': 'F 17',
    'lunarsync': 'N', 'wheeloflife': 'a N 17 O', 'singlefocus': 'F N 6', 'growuprush': 'F', 'sleighsweep': 'F 17',
    'lioncityhustle': 'F', 'mysterygarage': 'F 18', 'vaultspin': 'F', 'orbitdrop': 'F O', 'dreamcart': 'F 19',
    'frontlinedefense': 'F 18', 'mahjongdoctor': 'F P 18 O', 'ghostline': 'F P 18 O', 'oddcouple': 'F P 17 O',
    'arrowpop': 'F', 'trickypranks': 'F', 'goingviral': 'F', 'singaporebus': 'F 17', 'forgebots': 'F P 18',
    'traplane': 'F 18 O', 'nightmarketrush': 'F 18 O', 'sortrix': 'F P 17 O', 'plankword': 'F P 18 O', 'glowwords': 'F 17',
    **{k: 'F 17 O' for k in ('koidrift spicetwist lostfound trishawsprint stitchhoop lapisstack colorcity '
                             'colorsofsingapore reefcensus clamdive raingarden twinkletangle').split()},
}
UI = ('read title meta h1 tag about p1 p2 allios allplay apps games web chrome privacy terms open '
      'F f a N P O L built contact visits soundon soundoff video language').split()
problems = []


def esc(t):
    return html.escape(t, quote=True)


def load(lang):
    ui, cards = {}, {}
    for line in open(f'{ROOT}/_i18n/{lang}.txt', encoding='utf-8'):
        line = line.strip()
        if not line:
            continue
        if line[0] == '@':
            k, v = line[1:].split('|', 1)
            ui[k] = v
        else:
            k, tag, desc = line.split('|')
            cards[k] = (tag, desc)
    problems.extend(f'{lang}: missing @{k}' for k in UI if not ui.get(k))
    return ui, cards


def picker(cur, label):
    items = ''.join(
        f'\n          <a href="/{"" if k == "en" else k + "/"}" lang="{h}" hreflang="{h}" data-lang="{k}"'
        f'{" aria-current=" + chr(34) + "page" + chr(34) if k == cur else ""}>{n}</a>'
        for k, (h, n, _) in LANGS.items())
    return (f'<!--langs--><details class="langs">\n        <summary aria-label="{esc(label)}">🌐 {LANGS[cur][1]}</summary>'
            f'\n        <div class="lang-list">{items}\n        </div>\n      </details><!--/langs-->')


def alternates():
    out = [f'  <link rel="alternate" hreflang="{h}" href="{SITE}{"" if k == "en" else k + "/"}" />' for k, (h, _, _) in LANGS.items()]
    out.append(f'  <link rel="alternate" hreflang="x-default" href="{SITE}" />')
    return '<!--hreflang-->\n' + '\n'.join(out) + '\n  <!--/hreflang-->'


def between(s, name, new):
    s, n = re.subn(rf'<!--{name}-->.*?<!--/{name}-->', lambda m: new, s, flags=re.S)
    assert n == 1, name
    return s


def one(s, pat, new, count=1):
    s, n = re.subn(pat, new if callable(new) else (lambda m: new), s, flags=re.S)
    assert n == count, (pat, n)
    return s


def page(en, lang):
    hl, native, rtl = LANGS[lang]
    ui, cards = load(lang)
    if any(p.startswith(lang + ':') for p in problems):
        return None
    t = {k: esc(v) for k, v in ui.items()}
    url = f'{SITE}{lang}/'
    s = en
    s = one(s, r'<html lang="en">', f'<html lang="{hl}"{" dir=" + chr(34) + "rtl" + chr(34) if rtl else ""}>')
    s = one(s, r'<title>.*?</title>', f'<title>{t["title"]}</title>')
    s = one(s, r'(<meta name="description" content=").*?"', lambda m: m[1] + t['meta'] + '"')
    s = one(s, r'(<link rel="canonical" href=").*?"', lambda m: m[1] + url + '"')
    s = one(s, r'(<meta property="og:url" content=").*?"', lambda m: m[1] + url + '"')
    s = one(s, r'(<meta (?:property="og|name="twitter):title" content=").*?"', lambda m: m[1] + t['title'] + '"', 2)
    s = one(s, r'(<meta (?:property="og|name="twitter):description" content=").*?"', lambda m: m[1] + t['meta'] + '"', 2)
    ld = {'@context': 'https://schema.org', '@type': 'WebPage', '@id': url, 'url': url, 'name': ui['title'],
          'description': ui['meta'], 'inLanguage': hl, 'author': {'@id': SITE + '#lalit'},
          'publisher': {'@id': SITE + '#singaporesdk'}, 'translationOfWork': {'@id': SITE}}
    s = one(s, r'(<script type="application/ld\+json">).*?(</script>)',
            lambda m: m[1] + '\n' + json.dumps(ld, ensure_ascii=False, indent=2) + '\n  ' + m[2])
    s = between(s, 'langs', picker(lang, ui['language']))
    h1 = re.sub(r'\*(.+?)\*', r'<span class="accent">\1</span>', t['h1'].replace('/', '<br/>', 1))
    s = one(s, r'<h1>.*?</h1>', f'<h1>{h1}</h1>')
    s = one(s, r'<p class="tag">.*?</p>', f'<p class="tag">{t["tag"]}</p>')
    s = one(s, r'(<h2 id="about-title">).*?(</h2>).*?(\s*<div class="store-row")',
            lambda m: f'{m[1]}{t["about"]}{m[2]}\n        <p>{t["p1"]}</p>\n        <p>{t["p2"]}</p>{m[3]}')
    for a, k in (('All apps on the App Store', 'allios'), ('All apps on Google Play', 'allplay')):
        s = one(s, re.escape(a), t[k])
    for a, k in (('Mobile apps', 'apps'), ('Games', 'games'), ('Web apps', 'web'), ('Chrome extensions', 'chrome')):
        s = one(s, rf'(<h2 class="section-title">){a}<', lambda m: m[1] + t[k] + '<')

    def card(m):
        c = m[0]
        key = re.search(r'src="assets/([\w-]+)\.', c)[1]
        if key not in cards:
            problems.append(f'{lang}: no translation for card "{key}"')
            return c
        tag, desc = map(esc, cards.pop(key))
        name = re.search(r'card-name">(.*?)<', c)[1]
        facts = [t['L'].replace('{n}', f) if f.isdigit() else t[f] for f in FACTS.get(key, '').split() if f]
        c = one(c, r'(card-name">).*?(</h3>)', lambda x: f'{x[1]}<bdi>{name}</bdi>{x[2]}')
        c = one(c, r'(card-tagline">).*?(</div>)', lambda x: x[1] + tag + x[2])
        c = one(c, r'(<p class="card-desc">).*?(</p>)', lambda x: x[1] + desc
                + (f'<span class="facts">{" · ".join(facts)}</span>' if facts else '') + x[2])
        c = re.sub(r'(<img class="card-icon"[^>]*alt=").*?"', lambda x: x[1] + '"', c)
        c = re.sub(r'(<video[^>]*aria-label=").*?"', lambda x: f'{x[1]}{name} – {t["video"]}"', c)
        c = re.sub(r'(>\s*)Privacy policy(\s*<)', lambda x: x[1] + t['privacy'] + x[2], c)
        c = re.sub(r'(>\s*)Terms(\s*<)', lambda x: x[1] + t['terms'] + x[2], c)
        return c.replace('Open PassportPhoto.shop', t['open'])
    s = re.sub(r'<article class="card">.*?</article>', card, s, flags=re.S)
    problems.extend(f'{lang}: "{k}" is translated but has no card' for k in cards)

    s = one(s, r'<span>© (\d+) SingaporeSDK · .*?</span>', lambda m: f'<span>© {m[1]} SingaporeSDK · {t["built"]} 🇸🇬</span>')
    s = one(s, r'(<a href="#about">)About<', lambda m: m[1] + t['about'] + '<')
    s = one(s, r'(<a href="mailto:[^"]*">)Contact<', lambda m: m[1] + t['contact'] + '<')
    s = one(s, r'(sg-bus-for-everyone">)Privacy<', lambda m: m[1] + t['privacy'] + '<')
    s = one(s, r'(</strong>) visits · no cookies', lambda m: m[1] + ' ' + t['visits'])
    s = s.replace('Turn sound on', t['soundon'].replace('&#x27;', '’')).replace('Turn sound off', t['soundoff'].replace('&#x27;', '’'))
    s = re.sub(r'\s*<!--suggest-->.*?<!--/suggest-->', '', s, flags=re.S)
    # one folder down: make local links absolute
    s = re.sub(r'((?:src|href|poster)=")(?!https?:|mailto:|#|/|data:)', r'\1/', s)
    return s.replace('<!DOCTYPE html>', '<!DOCTYPE html>\n<!-- Generated by _i18n/build.py from index.html. Do not edit. -->', 1)


def english_text(s):
    """Fingerprint of each English card, to notice wording that changed after it was translated."""
    out = {}
    for c in re.findall(r'<article class="card">.*?</article>', s, flags=re.S):
        key = re.search(r'src="assets/([\w-]+)\.', c)[1]
        words = ' '.join(re.sub(r'<[^>]+>', ' ', ''.join(re.search(rf'class="{k}">.*?</', c, re.S)[0] + '>'
                                                       for k in ('card-tagline', 'card-desc'))).split())
        out[key] = hashlib.sha1(words.encode()).hexdigest()[:10]
        if key not in FACTS:
            problems.append(f'FACTS in build.py has no entry for "{key}"')
    return out


def main():
    check = '--check' in sys.argv
    src = open(f'{ROOT}/index.html', encoding='utf-8').read()
    en = between(src, 'langs', picker('en', 'Language'))
    en = between(en, 'hreflang', alternates())
    reads = {k: load(k)[0].get('read', '') for k in LANGS if k != 'en'}
    en = one(en, r'var READ = \{.*?\};', 'var READ = ' + json.dumps(reads, ensure_ascii=False) + ';')
    problems.clear()
    out = {'index.html': en}
    for lang in LANGS:
        if lang != 'en':
            out[f'{lang}/index.html'] = page(en, lang)
    seen, now = f'{ROOT}/_i18n/english.json', english_text(src)
    if '--accept' in sys.argv or not os.path.exists(seen):
        json.dump(now, open(seen, 'w'), indent=1, sort_keys=True)
    was = json.load(open(seen))
    problems.extend(f'English text of "{k}" is new or changed: update every _i18n/*.txt and FACTS, then run with --accept'
                    for k in now if was.get(k) != now[k])
    stale = []
    for path, text in out.items():
        if text is None:
            continue
        full = f'{ROOT}/{path}'
        old = open(full, encoding='utf-8').read() if os.path.exists(full) else ''
        if old != text:
            stale.append(path)
            if not check:
                os.makedirs(os.path.dirname(full), exist_ok=True)
                open(full, 'w', encoding='utf-8').write(text)
    print('\n'.join(problems) or f'{len(out)} pages, all text translated')
    print(('Out of date: ' if check else 'Updated: ') + (', '.join(stale) or 'nothing'))
    sys.exit(1 if problems or (check and stale) else 0)


main()
