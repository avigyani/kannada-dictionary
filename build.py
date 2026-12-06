#!/usr/bin/env python3
"""Build the Kannada Dictionary static site.

Sources:
  - ~/workspace/kannada-dictionary-data/alar.yml  (V. Krishna / Alar, ODC-ODbL)
  - HF hudaiapa88/dict en-hi / en-ta / en-te / en-ml sqlite (English-pivot,
    common words only, approximate translations)
  - kn-kaikki.jsonl (Wiktionary, CC-BY-SA) — fallback only if a common word
    is missing from Alar.

Output: site/  (project root ~/workspace/kannada-dictionary/)
  - index.html, about.html, words/<slug>.html (120 common-word pages)
  - data/kn-XX.json (letter chunks), data/phone.json, data/reverse.json
  - style.css, main.js, sitemap.xml, robots.txt, llms.txt
"""
import json, os, re, sqlite3, sys, unicodedata, collections, pickle

ROOT = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.expanduser('~/workspace/kannada-dictionary-data')
SITE = os.path.join(ROOT, 'site')
CACHE = '/tmp/alar_merged.pkl'

BASE = 'https://avigyani.com/kannada-dictionary/'
BEACON = ("<!-- Cloudflare Web Analytics --><script type='module' "
          "src='https://static.cloudflareinsights.com/beacon.min.js' "
          "data-cf-beacon='{\"token\": \"2b2821f9a88e46babf6dc936bd78f0c9\"}'></script>"
          "<!-- End Cloudflare Web Analytics -->")
ATTRIB = ('Dictionary data &copy; V. Krishna (Alar), licensed under the '
          '<a href="https://opendatacommons.org/licenses/odbl/">Open Database License (ODbL)</a>. '
          'Source: <a href="https://github.com/alar-dict/data">alar-dict/data</a> &middot; '
          '<a href="https://alar.ink">alar.ink</a>')

# Traditional Kannada varnamala order for the browse grid
KANNADA_ORDER = list('ಅಆಇಈಉಊಋಎಏಐಒಓಔಕಖಗಘಙಚಛಜಝಞಟಠಡಢಣತಥದಧನಪಫಬಭಮಯರಱಲವಶಷಸಹಳೞ')

# (kannada, english headword, category)
COMMON_WORDS = [
    # greetings (13)
    ('ನಮಸ್ಕಾರ', 'hello', 'greetings'), ('ಧನ್ಯವಾದ', 'thank you', 'greetings'),
    ('ಸ್ವಾಗತ', 'welcome', 'greetings'), ('ವಿದಾಯ', 'goodbye', 'greetings'),
    ('ನಮಸ್ತೆ', 'hello', 'greetings'), ('ಬೀಳ್ಕೊಡುಗೆ', 'farewell', 'greetings'),
    ('ಕ್ಷಮೆ', 'forgiveness', 'greetings'), ('ದಯವಿಟ್ಟು', 'please', 'greetings'),
    ('ಹೌದು', 'yes', 'greetings'), ('ಇಲ್ಲ', 'no', 'greetings'),
    ('ಶುಭಾಶಯ', 'best wishes', 'greetings'), ('ಕ್ಷೇಮ', 'well-being', 'greetings'),
    ('ಸುಪ್ರಭಾತ', 'good morning', 'greetings'),
    # family (15)
    ('ಅಮ್ಮ', 'mother', 'family'), ('ಅಪ್ಪ', 'father', 'family'),
    ('ಅಣ್ಣ', 'elder brother', 'family'), ('ತಮ್ಮ', 'younger brother', 'family'),
    ('ಅಕ್ಕ', 'elder sister', 'family'), ('ತಂಗಿ', 'younger sister', 'family'),
    ('ಮಗ', 'son', 'family'), ('ಮಗಳು', 'daughter', 'family'),
    ('ಅಜ್ಜ', 'grandfather', 'family'), ('ಅಜ್ಜಿ', 'grandmother', 'family'),
    ('ಗಂಡ', 'husband', 'family'), ('ಹೆಂಡತಿ', 'wife', 'family'),
    ('ಮಗು', 'child', 'family'), ('ಕುಟುಂಬ', 'family', 'family'),
    ('ಸ್ನೇಹಿತ', 'friend', 'family'),
    # food (16)
    ('ಅನ್ನ', 'rice', 'food'), ('ನೀರು', 'water', 'food'), ('ಹಾಲು', 'milk', 'food'),
    ('ರೊಟ್ಟಿ', 'bread', 'food'), ('ಹಣ್ಣು', 'fruit', 'food'),
    ('ತರಕಾರಿ', 'vegetable', 'food'), ('ಮಾಂಸ', 'meat', 'food'),
    ('ಮೀನು', 'fish', 'food'), ('ಮೊಟ್ಟೆ', 'egg', 'food'),
    ('ಸಕ್ಕರೆ', 'sugar', 'food'), ('ಉಪ್ಪು', 'salt', 'food'),
    ('ಚಹಾ', 'tea', 'food'), ('ಕಾಫಿ', 'coffee', 'food'),
    ('ಬೆಣ್ಣೆ', 'butter', 'food'), ('ಮೊಸರು', 'curd', 'food'),
    ('ಊಟ', 'meal', 'food'),
    # body (12)
    ('ಕಣ್ಣು', 'eye', 'body'), ('ಕಿವಿ', 'ear', 'body'), ('ಮೂಗು', 'nose', 'body'),
    ('ಬಾಯಿ', 'mouth', 'body'), ('ಕೈ', 'hand', 'body'), ('ಕಾಲು', 'leg', 'body'),
    ('ತಲೆ', 'head', 'body'), ('ಹೃದಯ', 'heart', 'body'),
    ('ಹಲ್ಲು', 'tooth', 'body'), ('ಕೂದಲು', 'hair', 'body'),
    ('ಬೆರಳು', 'finger', 'body'), ('ಚರ್ಮ', 'skin', 'body'),
    # nature (14)
    ('ಸೂರ್ಯ', 'sun', 'nature'), ('ಚಂದ್ರ', 'moon', 'nature'),
    ('ನಕ್ಷತ್ರ', 'star', 'nature'), ('ಮಳೆ', 'rain', 'nature'),
    ('ಮೋಡ', 'cloud', 'nature'), ('ಗಾಳಿ', 'wind', 'nature'),
    ('ಬೆಂಕಿ', 'fire', 'nature'), ('ಭೂಮಿ', 'earth', 'nature'),
    ('ಆಕಾಶ', 'sky', 'nature'), ('ಸಮುದ್ರ', 'sea', 'nature'),
    ('ನದಿ', 'river', 'nature'), ('ಪರ್ವತ', 'mountain', 'nature'),
    ('ಮರ', 'tree', 'nature'), ('ಹೂವು', 'flower', 'nature'),
    # home (12)
    ('ಮನೆ', 'house', 'home'), ('ಬಾಗಿಲು', 'door', 'home'),
    ('ಕಿಟಕಿ', 'window', 'home'), ('ಮೇಜು', 'table', 'home'),
    ('ಕುರ್ಚಿ', 'chair', 'home'), ('ಹಾಸಿಗೆ', 'bed', 'home'),
    ('ಪಾಕಶಾಲೆ', 'kitchen', 'home'), ('ಪುಸ್ತಕ', 'book', 'home'),
    ('ದೀಪ', 'lamp', 'home'), ('ಕನ್ನಡಿ', 'mirror', 'home'),
    ('ಗಡಿಯಾರ', 'clock', 'home'), ('ಕೀಲಿ', 'key', 'home'),
    # verbs (14)
    ('ಹೋಗು', 'go', 'verbs'), ('ಬರು', 'come', 'verbs'),
    ('ತಿನ್ನು', 'eat', 'verbs'), ('ಕುಡಿ', 'drink', 'verbs'),
    ('ಓದು', 'read', 'verbs'), ('ಬರೆ', 'write', 'verbs'),
    ('ನೋಡು', 'see', 'verbs'), ('ಕೇಳು', 'listen', 'verbs'),
    ('ಮಾತಾಡು', 'speak', 'verbs'), ('ನಡೆ', 'walk', 'verbs'),
    ('ಓಡು', 'run', 'verbs'), ('ಮಲಗು', 'sleep', 'verbs'),
    ('ಏಳು', 'wake up', 'verbs'), ('ಮಾಡು', 'do', 'verbs'),
    # numbers (12)
    ('ಒಂದು', 'one', 'numbers'), ('ಎರಡು', 'two', 'numbers'),
    ('ಮೂರು', 'three', 'numbers'), ('ನಾಲ್ಕು', 'four', 'numbers'),
    ('ಐದು', 'five', 'numbers'), ('ಆರು', 'six', 'numbers'),
    ('ಏಳು', 'seven', 'numbers'), ('ಎಂಟು', 'eight', 'numbers'),
    ('ಒಂಬತ್ತು', 'nine', 'numbers'), ('ಹತ್ತು', 'ten', 'numbers'),
    ('ನೂರು', 'hundred', 'numbers'), ('ಸಾವಿರ', 'thousand', 'numbers'),
    # time (12)
    ('ದಿನ', 'day', 'time'), ('ರಾತ್ರಿ', 'night', 'time'),
    ('ಬೆಳಿಗ್ಗೆ', 'morning', 'time'), ('ಸಂಜೆ', 'evening', 'time'),
    ('ವಾರ', 'week', 'time'), ('ತಿಂಗಳು', 'month', 'time'),
    ('ವರ್ಷ', 'year', 'time'), ('ಇಂದು', 'today', 'time'),
    ('ನಾಳೆ', 'tomorrow', 'time'), ('ನಿನ್ನೆ', 'yesterday', 'time'),
    ('ಈಗ', 'now', 'time'), ('ಸಮಯ', 'time', 'time'),
]

CATEGORIES = [
    ('greetings', 'Greetings', 'ನಮಸ್ಕಾರಗಳು'),
    ('family', 'Family', 'ಕುಟುಂಬ'),
    ('food', 'Food & Drink', 'ಆಹಾರ'),
    ('body', 'Body', 'ದೇಹ'),
    ('nature', 'Nature', 'ಪ್ರಕೃತಿ'),
    ('home', 'Home', 'ಮನೆ'),
    ('verbs', 'Verbs', 'ಕ್ರಿಯಾಪದಗಳು'),
    ('numbers', 'Numbers', 'ಸಂಖ್ಯೆಗಳು'),
    ('time', 'Time', 'ಸಮಯ'),
]

# romanization oddities in the Alar phones that NFKD cannot decompose
PHONE_FOLD_EXTRA = {'ŋ': 'n', 'ř': 'r', 'ł': 'l'}

def slugify(phone, fallback):
    """Phone/English -> URL slug: nīru -> niru, taŋgi -> tangi, nu1ru -> nuru."""
    s = (phone or fallback or '').lower()
    s = unicodedata.normalize('NFKD', s)
    s = ''.join(c for c in s if not unicodedata.combining(c))
    for a, b in PHONE_FOLD_EXTRA.items():
        s = s.replace(a, b)
    s = re.sub(r'[0-9]', '', s)  # source-data artefacts like nu1ru -> nuru
    s = re.sub(r'[^a-z]+', '-', s).strip('-')
    return s or 'word'

STOPWORDS = set('''a an the and or of to in on for with by at from as is are was were be been being
have has had do does did will would shall should can could may might must i you he she it we they
this that these those there here what which who whom whose when where why how all any both each few
more most other some such no nor not only own same so than too very just also used use one two
form persons person thing things way means kind part called name given made make etc per vs cf see
also esp'''.split())

def parse_alar():
    """Parse alar.yml, merge duplicate headwords. Returns (merged, types, stats)."""
    if os.path.exists(CACHE) and '--no-cache' not in sys.argv:
        with open(CACHE, 'rb') as f:
            return pickle.load(f)
    import yaml
    with open(os.path.join(DATA_DIR, 'alar.yml'), encoding='utf-8') as f:
        data = yaml.safe_load(f)
    types = []
    type_idx = {}
    def tid(t):
        t = (t or '').strip()
        if t not in type_idx:
            type_idx[t] = len(types)
            types.append(t)
        return type_idx[t]
    merged = {}   # word -> {'phone': str, 'head': str, 'defs': [(tid, def), ...]}
    n_entries = len(data)
    n_defs = 0
    for e in data:
        w = (e.get('entry') or '').strip()
        if not w:
            continue
        head = (e.get('head') or '').strip() or w[0]
        m = merged.get(w)
        if m is None:
            m = merged[w] = {'phone': (e.get('phone') or '').strip(),
                             'head': head, 'defs': [], '_seen': set()}
        if not m['phone']:
            m['phone'] = (e.get('phone') or '').strip()
        for d in (e.get('defs') or []):
            dtxt = (d.get('entry') or '').strip()
            if not dtxt:
                continue
            key = (tid(d.get('type')), dtxt)
            if key in m['_seen']:
                continue
            m['_seen'].add(key)
            m['defs'].append(key)
            n_defs += 1
    # drop words with no definitions, drop helper sets
    merged = {w: {'phone': v['phone'], 'head': v['head'], 'defs': v['defs']}
              for w, v in merged.items() if v['defs']}
    # presentation: obsolete / archaic senses last (stable, keeps source order otherwise)
    n_moved = 0
    for v in merged.values():
        defs = v['defs']
        obs = [d for d in defs if d[1].lstrip().startswith(
            ('(obs.)', '(obsel.)', '(arch.)', '(archaic'))]
        if obs and len(obs) < len(defs):
            v['defs'] = [d for d in defs if d not in obs] + obs
            n_moved += len(obs)
    stats = {'entries_parsed': n_entries, 'defs_total': n_defs,
             'unique_words': len(merged), 'obs_defs_last': n_moved}
    with open(CACHE, 'wb') as f:
        pickle.dump((merged, types, stats), f)
    return merged, types, stats

def load_kaikki():
    """Wiktionary Kannada fallback: word -> (gloss, pos)."""
    out = {}
    path = os.path.join(DATA_DIR, 'kn-kaikki.jsonl')
    if not os.path.exists(path):
        return out
    with open(path, encoding='utf-8') as f:
        for line in f:
            try:
                o = json.loads(line)
            except Exception:
                continue
            w = o.get('word')
            senses = o.get('senses') or []
            glosses = []
            for s in senses:
                glosses += [g for g in (s.get('glosses') or []) if g]
            if w and glosses:
                out.setdefault(w, (glosses[0], o.get('pos', '')))
    return out

# ---------------- data files ----------------

def build_data_files(merged, types):
    """Split merged words into letter chunk files. Returns manifest."""
    os.makedirs(os.path.join(SITE, 'data'), exist_ok=True)
    by_head = collections.defaultdict(list)
    for w, v in merged.items():
        by_head[v['head']].append(w)
    # order heads by varnamala, unknowns last (by count desc)
    order = {c: i for i, c in enumerate(KANNADA_ORDER)}
    heads = sorted(by_head, key=lambda h: (order.get(h, 999), -len(by_head[h])))
    # chunking: a head with >=3000 words gets its own file; smaller heads are
    # packed together (max ~4000 words per combined file)
    files = []          # list of (filename, [heads])
    for h in heads:
        n = len(by_head[h])
        if n >= 3000:
            files.append(('kn-%s.json' % h, [h]))
    small = [h for h in heads if len(by_head[h]) < 3000]
    cur, cur_n = [], 0
    for h in small:
        if cur and cur_n + len(by_head[h]) > 14000:
            files.append(('kn-misc-%d.json' % (len(files) + 1), cur))
            cur, cur_n = [], 0
        cur.append(h)
        cur_n += len(by_head[h])
    if cur:
        files.append(('kn-misc-%d.json' % (len(files) + 1), cur))
    # sort files by total size desc for stable naming (keep kn-<head> names)
    manifest = {'types': types, 'totalWords': len(merged),
                'heads': {}, 'files': []}
    file_index = {}     # filename -> index in manifest['files']
    for fi, (fname, hs) in enumerate(files):
        file_index[fname] = fi
        words = []
        for h in hs:
            for w in sorted(by_head[h]):
                v = merged[w]
                words.append([w, v['phone'], v['defs']])
        words.sort(key=lambda r: r[0])
        payload = json.dumps(words, ensure_ascii=False, separators=(',', ':'))
        with open(os.path.join(SITE, 'data', fname), 'w', encoding='utf-8') as f:
            f.write(payload)
        manifest['files'].append({'file': fname, 'heads': hs, 'words': len(words),
                                  'bytes': len(payload.encode('utf-8'))})
        for h in hs:
            manifest['heads'][h] = fi
    return manifest, file_index

def fold_phone(s):
    """Scholarly romanization -> plain ASCII (nīru -> niru, taŋgi -> tangi)."""
    nfkd = unicodedata.normalize('NFKD', s)
    out = ''.join(c for c in nfkd if not unicodedata.combining(c)).lower()
    for a, b in PHONE_FOLD_EXTRA.items():
        out = out.replace(a, b)
    return out

def build_phone_index(merged, manifest, file_index):
    """folded phone (romanized) -> [fileIdx, wordIdx]; parallel sorted arrays."""
    # need word index inside its file: rebuild mapping from manifest files
    ref = {}
    for fi, finfo in enumerate(manifest['files']):
        with open(os.path.join(SITE, 'data', finfo['file']), encoding='utf-8') as f:
            words = json.load(f)
        for wi, (w, phone, defs) in enumerate(words):
            p = fold_phone((phone or '').strip())
            if p:
                ref.setdefault(p, []).append(fi * 100000 + wi)
    phones = sorted(ref)
    # 'r' keeps every match: int for a single word, list for homophones
    refs = [v[0] if len(v) == 1 else v for v in (ref[p] for p in phones)]
    payload = json.dumps({'p': phones, 'r': refs}, ensure_ascii=False,
                         separators=(',', ':'))
    with open(os.path.join(SITE, 'data', 'phone.json'), 'w', encoding='utf-8') as f:
        f.write(payload)
    return len(phones), len(payload.encode('utf-8')), ref

def build_reverse_index(merged, manifest, common_set=None):
    """English keyword (from definitions) -> [[fileIdx, wordIdx], ...] capped at 30.

    Refs are ranked: everyday common words first, then by earliest position
    of the keyword in the word's definitions, so the word the keyword actually
    defines (e.g. water -> ನೀರು) ranks first instead of a word that merely
    mentions it.
    """
    common_set = common_set or set()
    tok_re = re.compile(r"[a-z]+")
    index = collections.defaultdict(dict)   # token -> {(fi, wi): (tier, best_pos)}
    for fi, finfo in enumerate(manifest['files']):
        with open(os.path.join(SITE, 'data', finfo['file']), encoding='utf-8') as f:
            words = json.load(f)
        for wi, (w, phone, defs) in enumerate(words):
            best = {}
            for _tid, dtxt in defs:
                for m in tok_re.finditer(dtxt.lower()):
                    t = m.group(0)
                    if len(t) >= 3 and t not in STOPWORDS:
                        if t not in best or m.start() < best[t]:
                            best[t] = m.start()
            tier = 0 if w in common_set else 1
            for t, pos in best.items():
                cur = index[t].get((fi, wi))
                if cur is None or (tier, pos) < cur:
                    index[t][(fi, wi)] = (tier, pos)
    out = {}
    for t, refs in index.items():
        ranked = sorted(refs.items(), key=lambda kv: kv[1])
        out[t] = [list(k) for k, _ in ranked[:30]]
    # split in two files (a-m / n-z) so no single file exceeds ~2 MB
    am = {t: v for t, v in out.items() if t[0] <= 'm'}
    nz = {t: v for t, v in out.items() if t[0] > 'm'}
    sizes = {}
    for name, part in (('reverse-am.json', am), ('reverse-nz.json', nz)):
        payload = json.dumps(part, ensure_ascii=False, separators=(',', ':'))
        with open(os.path.join(SITE, 'data', name), 'w', encoding='utf-8') as f:
            f.write(payload)
        sizes[name] = len(payload.encode('utf-8'))
    return len(out), sizes

# ---------------- pivot translations ----------------

# English headword -> alternate written_rep queries to try in the HF dicts
# (exact match first, then these, then 'to <word>' for verbs)
PIVOT_FALLBACKS = {
    'hello': ['hello (greeting)', 'a greeting used for most purposes including hello'],
    'goodbye': ['and goodbye', 'farewell'],
    'farewell': ['goodbye', 'and goodbye'],
    'grandfather': ['paternal grandfather'],
    'grandmother': ['paternal grandmother'],
    'tea': ['cup of tea'],
    'meal': ['food'],
    'tooth': ['a tooth'],
    'lamp': ['a lamp'],
    'clock': ['a clock (originally a cup for measuring the hours by sinking in water)'],
    'do': ['to make'],
    'listen': ['to hear'],
    'best wishes': ['wishes', 'wish'],
    'well-being': ['welfare', 'wellbeing'],
    'forgiveness': ['to forgive', 'forgive'],
    'three': ['three (numeral: ൩).'],
    'four': ['four (numeral: ൪).'],
    'six': ['six (numeral: ൬).'],
    'eight': ['eight (numeral: ൮).'],
    'nine': ['nine (numeral: ൯).'],
    'hundred': ['hundred (numeral: ൱).'],
}

def pivot_lookup(word_en):
    """Look up an English word in the 4 HF sqlite files. Returns dict lang->list."""
    res = {}
    for lang, fn in [('hi', 'en-hi.sqlite3'), ('ta', 'en-ta.sqlite3'),
                     ('te', 'en-te.sqlite3'), ('ml', 'en-ml.sqlite3')]:
        path = os.path.join(DATA_DIR, fn)
        c = sqlite3.connect('file:%s?mode=ro' % path, uri=True)
        tries = [word_en] + PIVOT_FALLBACKS.get(word_en, []) + ['to ' + word_en]
        found = None
        for t in tries:
            row = c.execute(
                "SELECT trans_list FROM entries WHERE lower(written_rep)=lower(?) LIMIT 1",
                (t,)).fetchone()
            if row and row[0]:
                found = [x.strip() for x in row[0].split(',') if x.strip()][:3]
                break
        if found:
            res[lang] = found
        c.close()
    return res

def build_common_words(merged, kaikki):
    """Resolve the 120 common words: Alar gloss + pivot translations."""
    out = []
    missing = []
    used_slugs = {}
    for kn, en, cat in COMMON_WORDS:
        rec = merged.get(kn)
        source = 'alar'
        if rec is None and kn in kaikki:
            gloss, pos = kaikki[kn]
            rec = {'phone': '', 'head': kn[0], 'defs': [[pos or 'noun', gloss]]}
            source = 'wiktionary'
        if rec is None:
            missing.append(kn)
            continue
        base = slugify(rec['phone'], en)
        slug = base
        n = 2
        while slug in used_slugs:
            slug = '%s-%d' % (base, n)
            n += 1
        used_slugs[slug] = kn
        piv = pivot_lookup(en)
        out.append({'kn': kn, 'en': en, 'cat': cat, 'slug': slug,
                    'phone': rec['phone'], 'defs': rec['defs'][:5],
                    'source': source, 'pivot': piv})
    return out, missing

# ---------------- HTML rendering ----------------

import html as htmllib

LANG_NAMES = {'hi': 'Hindi', 'ta': 'Tamil', 'te': 'Telugu', 'ml': 'Malayalam'}
LANG_NATIVE = {'hi': 'हिन्दी', 'ta': 'தமிழ்', 'te': 'తెలుగు', 'ml': 'മലയാളം'}

def page_shell(title, desc, canonical, body, extra_head='', extra_scripts=''):
    return ('<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            '<title>%s</title>\n<meta name="description" content="%s">\n'
            '<link rel="canonical" href="%s">\n'
            '<link rel="preconnect" href="https://fonts.googleapis.com">\n'
            '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
            '<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Noto+Sans+Kannada:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">\n'
            '<link rel="stylesheet" href="/kannada-dictionary/style.css">\n'
            '<!-- Google AdSense -->\n'
            '<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-2089759388986732"\n'
            '     crossorigin="anonymous"></script>\n'
            '%s\n</head>\n<body>\n%s\n%s%s\n</body>\n</html>\n'
            % (htmllib.escape(title), htmllib.escape(desc), canonical, extra_head, body, extra_scripts, BEACON))

def nav(active=''):
    return ('<header class="nav"><div class="wrap nav-inner">'
            '<a class="logo" href="/kannada-dictionary/"><span class="logo-mark">ಕ</span>'
            'Kannada Dictionary <span class="logo-sub">ಕನ್ನಡ ನಿಘಂಟು</span></a>'
            '<nav class="nav-links"><a href="/kannada-dictionary/"%s>Home</a>'
            '<a href="/kannada-dictionary/#browse">Browse</a>'
            '<a href="/kannada-dictionary/#common-words">Common Words</a>'
            '<a href="/kannada-dictionary/about.html">About</a></nav>'
            '</div></header>'
            % (' class="active"' if active == 'home' else ''))

def footer():
    return ('<footer><div class="wrap"><p class="foot-note">%s</p>'
            '<p class="foot-note">Hindi, Tamil, Telugu and Malayalam translations on common-word '
            'pages are approximate — translated via English, not dictionary-grade.</p>'
            '<p class="foot-note"><a href="/kannada-dictionary/">Kannada Dictionary</a> &middot; '
            '<a href="/kannada-dictionary/about.html">About &amp; sources</a> &middot; '
            'Made by Nizamuddin (ಅವಿಜ್ಞಾನಿ)</p>'
            '<p class="foot-note"><a href="https://avigyani.com/privacy.html">ಗೌಪ್ಯತಾ ನೀತಿ</a> &middot; <a href="https://avigyani.com/faq.html">FAQ</a> &middot; <a href="https://avigyani.com/refund.html">ಮರುಪಾವತಿ ನೀತಿ</a></p></div></footer>' % ATTRIB)

def type_label(t, types):
    if isinstance(t, int):
        return types[t] if 0 <= t < len(types) else ''
    return str(t)

def render_word_page(rec, types, siblings):
    kn, en, cat = rec['kn'], rec['en'], rec['cat']
    defs_html = ''
    first_def = ''
    for i, (t, d) in enumerate(rec['defs']):
        if i == 0:
            first_def = d
        defs_html += ('<li><span class="pos">%s</span> %s</li>'
                      % (htmllib.escape(type_label(t, types)), htmllib.escape(d)))
    pivot_rows = ''
    for lang in ('hi', 'ta', 'te', 'ml'):
        vals = rec['pivot'].get(lang)
        cell = htmllib.escape(', '.join(vals)) if vals else '<span class="muted">—</span>'
        pivot_rows += ('<tr><td>%s <span class="muted">(%s)</span></td><td>%s</td></tr>'
                       % (LANG_NAMES[lang], LANG_NATIVE[lang], cell))
    sib = ''.join('<a class="chip" href="/kannada-dictionary/words/%s.html">%s</a>'
                  % (s['slug'], htmllib.escape(s['kn'])) for s in siblings if s['kn'] != kn)
    cat_label = dict((c[0], c[1]) for c in CATEGORIES).get(cat, cat)
    src_note = ('English meanings from the Alar Kannada–English dictionary (V. Krishna, ODbL).'
                if rec['source'] == 'alar' else
                'English meaning from Wiktionary (CC-BY-SA).')
    ld = {"@context": "https://schema.org", "@type": "DefinedTerm",
          "name": kn, "alternateName": rec['phone'],
          "description": first_def,
          "inDefinedTermSet": {"@type": "DefinedTermSet",
                               "name": "Kannada Dictionary", "url": BASE}}
    body = (nav() +
            '<main class="wrap"><article class="word-page">'
            '<p class="eyebrow">%s &middot; %s</p>'
            '<h1 class="word-kn">%s</h1>'
            '<p class="word-phone">%s &middot; “%s” in English</p>'
            '<h2>Meaning in English</h2><ol class="defs">%s</ol>'
            '<h2>In other languages</h2>'
            '<p class="muted small">Approximate translations — translated via English, '
            'not dictionary-grade.</p>'
            '<table class="pivot"><tr><th>Language</th><th>Translation</th></tr>%s</table>'
            '<p class="muted small">%s</p>'
            '<h2>More %s words</h2><div class="chips">%s</div>'
            '</article></main>' % (htmllib.escape(cat_label), htmllib.escape(en),
                htmllib.escape(kn), htmllib.escape(rec['phone']), htmllib.escape(en),
                defs_html, pivot_rows, src_note, htmllib.escape(cat_label), sib)
            + footer())
    title = '%s — %s in English | Kannada Dictionary' % (kn, en)
    desc = '%s (%s) means “%s” in English. %s' % (kn, rec['phone'], en, first_def[:120])
    head = ('<script type="application/ld+json">%s</script>'
            % json.dumps(ld, ensure_ascii=False))
    return page_shell(title, desc, BASE + 'words/%s.html' % rec['slug'], body, head)

FAQ = [
    ("ಕನ್ನಡ ನಿಘಂಟು ಎಂದರೇನು?",
     "ಸುಮಾರು 1,40,000 ಕನ್ನಡ ಪದಗಳು ಮತ್ತು ಅವುಗಳ ಇಂಗ್ಲಿಷ್ ಅರ್ಥಗಳನ್ನು ಹೊಂದಿರುವ ಉಚಿತ ಆನ್‌ಲೈನ್ ಕನ್ನಡ–ಇಂಗ್ಲಿಷ್ ನಿಘಂಟು. ಕನ್ನಡ ಲಿಪಿಯಲ್ಲಿ, ರೋಮನ್ ಕನ್ನಡದಲ್ಲಿ, ಅಥವಾ ಇಂಗ್ಲಿಷ್‌ನಲ್ಲಿ ಹುಡುಕಬಹುದು."),
    ("ಕನ್ನಡದಲ್ಲಿ ಹೇಗೆ ಹುಡುಕುವುದು?",
     "ಕನ್ನಡ ಪದವನ್ನು ಕನ್ನಡ ಲಿಪಿಯಲ್ಲಿ (ಉದಾಹರಣೆಗೆ ನೀರು) ಅಥವಾ ರೋಮನ್ ಅಕ್ಷರಗಳಲ್ಲಿ (ಉದಾಹರಣೆಗೆ neeru) ಟೈಪ್ ಮಾಡಿ. ಇಂಗ್ಲಿಷ್ ಪದವನ್ನು (ಉದಾಹರಣೆಗೆ “water”) ಟೈಪ್ ಮಾಡಿದರೆ ಅದಕ್ಕೆ ಕನ್ನಡ ಪದಗಳು ಸಿಗುತ್ತವೆ."),
    ("ನಿಘಂಟಿನ ಮಾಹಿತಿ ಎಲ್ಲಿಂದ ಬಂತು?",
     "ಇಂಗ್ಲಿಷ್ ಅರ್ಥಗಳು ವಿ. ಕೃಷ್ಣ ಅವರ ಅಲಾರ್ ಕನ್ನಡ–ಇಂಗ್ಲಿಷ್ ನಿಘಂಟಿನಿಂದ ಬಂದಿವೆ — Open Database License (ODbL) ಅಡಿಯಲ್ಲಿ ಹಂಚಲಾದ ಮುಕ್ತ ಮಾಹಿತಿ. ಕೆಲವು ಸಾಮಾನ್ಯ ಪದಗಳು ವಿಕ್ಷನರಿಯಿಂದ ಬಂದಿವೆ (CC-BY-SA)."),
    ("ಹಿಂದಿ, ತಮಿಳು, ತೆಲುಗು ಮತ್ತು ಮಲಯಾಳಂ ಅನುವಾದಗಳು ನಿಖರವೇ?",
     "ಇಲ್ಲ. ಅವು ಇಂಗ್ಲಿಷ್ ಮೂಲಕ ಮಾಡಿದ ಅಂದಾಜು ಅನುವಾದಗಳು, ಸಾಮಾನ್ಯ ಪದಗಳಿಗೆ ಮಾತ್ರ ತೋರಿಸಲಾಗಿದೆ. ಕನ್ನಡ–ಇಂಗ್ಲಿಷ್ ಅರ್ಥಗಳು ನಿಘಂಟು-ದರ್ಜೆಯ ಮಾಹಿತಿ; ಇತರ ಭಾಷೆಗಳು ಸಹಾಯಕ ಮಾರ್ಗದರ್ಶಿ ಮಾತ್ರ."),
    ("ಕನ್ನಡ ನಿಘಂಟು ಉಚಿತವೇ?",
     "ಹೌದು. ಯಾವುದೇ ಸೈನ್-ಅಪ್ ಇಲ್ಲ, ಯಾವುದೇ ಪಾವತಿ ಇಲ್ಲ — ಸಂಪೂರ್ಣ ಉಚಿತ."),
    ("ನಿಘಂಟಿನಲ್ಲಿ ಎಷ್ಟು ಪದಗಳಿವೆ?",
     "ಸುಮಾರು 1,40,000 ವಿಶಿಷ್ಟ ಕನ್ನಡ ಪದಗಳು ಮತ್ತು 2,47,000ಕ್ಕೂ ಹೆಚ್ಚು ಇಂಗ್ಲಿಷ್ ಅರ್ಥಗಳು."),
]

def render_home(manifest, common):
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage",
              "mainEntity": [{"@type": "Question", "name": q,
                              "acceptedAnswer": {"@type": "Answer", "text": a}}
                             for q, a in FAQ]}
    site_ld = {"@context": "https://schema.org", "@type": "WebSite",
               "name": "Kannada Dictionary", "alternateName": "ಕನ್ನಡ ನಿಘಂಟು",
               "url": BASE,
               "potentialAction": {"@type": "SearchAction",
                                   "target": BASE + "?q={search_term_string}",
                                   "query-input": "required name=search_term_string"}}
    faq_html = ''.join(
        '<details><summary>%s</summary><p>%s</p></details>' % (htmllib.escape(q), htmllib.escape(a))
        for q, a in FAQ)
    cat_sections = ''
    for cid, cname, ckn in CATEGORIES:
        chips = ''.join(
            '<a class="chip" href="/kannada-dictionary/words/%s.html">%s <span>%s</span></a>'
            % (r['slug'], htmllib.escape(r['kn']), htmllib.escape(r['en']))
            for r in common if r['cat'] == cid)
        cat_sections += ('<h3>%s <span class="muted">%s</span></h3><div class="chips">%s</div>'
                         % (htmllib.escape(ckn), cname, chips))
    body = (nav('home') +
            '<main><section class="hero"><div class="wrap">'
            '<p class="eyebrow">ಕನ್ನಡ ನಿಘಂಟು &middot; Free Kannada–English Dictionary</p>'
            '<h1>ಪ್ರತಿ ಕನ್ನಡ ಪದಕ್ಕೂ,<br>ಅದರ ಇಂಗ್ಲಿಷ್ ಅರ್ಥ.</h1>'
            '<p class="lead">%s ಕನ್ನಡ ಪದಗಳು — ಕನ್ನಡ ಲಿಪಿಯಲ್ಲಿ, ರೋಮನ್ ಅಕ್ಷರಗಳಲ್ಲಿ, '
            'ಅಥವಾ ಇಂಗ್ಲಿಷ್‌ನಲ್ಲಿ ಹುಡುಕಿ. ಸಾಮಾನ್ಯ ಪದಗಳಿಗೆ ಹಿಂದಿ, ತಮಿಳು, ತೆಲುಗು ಮತ್ತು ಮಲಯಾಳಂ ಅರ್ಥಗಳೂ ಇವೆ.</p>'
            '<p class="muted">Search %s Kannada words in Kannada script, roman letters, '
            'or English.</p>'
            '<div class="search-box"><input id="q" type="text" placeholder="ಹುಡುಕಿ — ನೀರು, neeru, or water…" '
            'autocomplete="off" spellcheck="false"><button id="go" type="button">ಹುಡುಕಿ</button></div>'
            '<p class="muted small">ಸಲಹೆ: ಕನ್ನಡ ಪದ, ಅದರ ರೋಮನ್ ಸ್ಪೆಲ್ಲಿಂಗ್, ಅಥವಾ ಇಂಗ್ಲಿಷ್ ಪದವನ್ನು ಟೈಪ್ ಮಾಡಿ. &middot; Tip: type a Kannada word, its roman spelling, or an English word.</p>'
            '<div id="results" aria-live="polite"></div>'
            '</div></section>'
            '<section id="browse"><div class="wrap"><div class="section-head">'
            '<h2>ಮೊದಲ ಅಕ್ಷರದ ಪ್ರಕಾರ ಹುಡುಕಿ <span class="muted">&middot; Browse by first letter</span></h2>'
            '<p class="lead">ಒಂದು ಅಕ್ಷರವನ್ನು ಒತ್ತಿದರೆ ಆ ಅಕ್ಷರದಿಂದ ಶುರುವಾಗುವ ಪದಗಳ ಪಟ್ಟಿ ಬರುತ್ತೆ.</p></div>'
            '<div id="letters" class="letters"></div>'
            '<div id="browse-results"></div>'
            '</div></section>'
            '<section id="wod"><div class="wrap"><div class="section-head">'
            '<h2>ಇಂದಿನ ಪದ <span class="muted">&middot; Word of the day</span></h2></div><div id="word-of-day"></div>'
            '</div></section>'
            '<section id="common-words"><div class="wrap"><div class="section-head">'
            '<h2>ಸಾಮಾನ್ಯ ಪದಗಳು <span class="muted">&middot; Common words</span></h2><p class="lead">ದಿನನಿತ್ಯದ ಪದಗಳು — ಇಂಗ್ಲಿಷ್, ಹಿಂದಿ, ತಮಿಳು, '
            'ತೆಲುಗು ಮತ್ತು ಮಲಯಾಳಂನಲ್ಲಿ. &middot; Everyday words in English, Hindi, Tamil, Telugu and Malayalam.</p></div>%s</div></section>'
            '<section><div class="wrap"><div class="section-head"><h2>ಆಗಾಗ್ಗೆ ಕೇಳುವ ಪ್ರಶ್ನೆಗಳು <span class="muted">&middot; Frequently asked questions</span></h2>'
            '</div><div class="faq">%s</div></div></section>'
            '</main>' % (format(manifest['totalWords'], ',d'), format(manifest['totalWords'], ',d'), cat_sections, faq_html)
            + footer())
    head = ('<script type="application/ld+json">%s</script>\n'
            '<script type="application/ld+json">%s</script>'
            % (json.dumps(site_ld, ensure_ascii=False), json.dumps(faq_ld, ensure_ascii=False)))
    return page_shell('Kannada Dictionary (ಕನ್ನಡ ನಿಘಂಟು) — Kannada to English Dictionary',
                      'Free online Kannada–English dictionary: nearly 140,000 Kannada words with English meanings. Search in Kannada script, roman letters, or English. Common words also in Hindi, Tamil, Telugu and Malayalam.',
                      BASE, body, head,
                      '<script src="/kannada-dictionary/main.js" defer></script>\n')

def render_about():
    body = (nav() +
            '<main class="wrap"><article class="prose">'
            '<p class="eyebrow">About</p><h1>About the Kannada Dictionary</h1>'
            '<p>The Kannada Dictionary (ಕನ್ನಡ ನಿಘಂಟು) is a free online Kannada–English dictionary. '
            'It holds nearly 140,000 Kannada words with more than 247,000 English definitions, '
            'searchable in Kannada script, in roman letters, or from English.</p>'
            '<h2>Where the words come from</h2>'
            '<p>English meanings come from the <strong>Alar Kannada–English dictionary</strong> by '
            'V. Krishna — a full, modern Kannada–English dictionary shared as open data under the '
            '<a href="https://opendatacommons.org/licenses/odbl/">Open Database License (ODbL)</a>. '
            'Source: <a href="https://github.com/alar-dict/data">github.com/alar-dict/data</a> and '
            '<a href="https://alar.ink">alar.ink</a>. Where a common word was missing from Alar, '
            'its English meaning comes from <a href="https://en.wiktionary.org/">Wiktionary</a> '
            '(CC-BY-SA).</p>'
            '<h2>Other languages</h2>'
            '<p>For about 120 common everyday words, the site also shows Hindi, Tamil, Telugu and '
            'Malayalam translations. These are <strong>approximate translations made via English</strong> '
            '(English-pivot), using open bilingual wordlists — they are a helpful guide, not '
            'dictionary-grade translations. The Kannada–English meanings are the dictionary data.</p>'
            '<h2>How search works</h2>'
            '<p>All searching happens in your browser. Dictionary data is split by first letter and '
            'loaded only when needed, so the site stays fast. Type a Kannada word (ನೀರು), its roman '
            'spelling (neeru), or an English word (water) — all three find the same entry.</p>'
            '<h2>Contact</h2><p>Questions or corrections: '
            '<a href="mailto:nizampj23@gmail.com">nizampj23@gmail.com</a>.</p>'
            '<p class="muted small">%s</p>'
            '</article></main>' % ATTRIB + footer())
    return page_shell('About — Kannada Dictionary (ಕನ್ನಡ ನಿಘಂಟು)',
                      'About the Kannada Dictionary: free Kannada–English dictionary with nearly 140,000 words. Data from the Alar dictionary (V. Krishna, ODbL).',
                      BASE + 'about.html', body)

# ---------------- SEO files ----------------

def write_seo(common):
    urls = [BASE, BASE + 'about.html'] + [BASE + 'words/%s.html' % r['slug'] for r in common]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in urls:
        sm.append('  <url><loc>%s</loc></url>' % u)
    sm.append('</urlset>')
    with open(os.path.join(SITE, 'sitemap.xml'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(sm) + '\n')
    with open(os.path.join(SITE, 'robots.txt'), 'w', encoding='utf-8') as f:
        f.write('User-agent: *\nAllow: /\n\nSitemap: %ssitemap.xml\n' % BASE)
    lines = ['# Kannada Dictionary (ಕನ್ನಡ ನಿಘಂಟು)',
             '',
             '> Free online Kannada–English dictionary with nearly 140,000 Kannada words and '
             '247,000+ English definitions. Search in Kannada script, roman letters, or English. '
             'About 120 common words also have Hindi, Tamil, Telugu and Malayalam translations '
             '(approximate, via English).',
             '',
             '- Home: %s' % BASE,
             '- About & sources: %sabout.html' % BASE,
             '- Sitemap: %ssitemap.xml' % BASE,
             '',
             '## Common words',
             '']
    for r in common:
        lines.append('- %s (%s) — %s: %swords/%s.html'
                     % (r['kn'], r['phone'], r['en'], BASE, r['slug']))
    lines += ['', '## Data', '',
              '- English meanings: Alar Kannada–English dictionary, V. Krishna, Open Database License (ODbL) — https://github.com/alar-dict/data, https://alar.ink',
              '- Other-language translations (common words only): approximate, English-pivot.',
              '']
    with open(os.path.join(SITE, 'llms.txt'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines))
    return len(urls)

# ---------------- main ----------------

def main():
    import shutil
    os.makedirs(SITE, exist_ok=True)
    # clean stale generated outputs so renames don't leave orphans
    for d in (os.path.join(SITE, 'data'), os.path.join(SITE, 'words')):
        if os.path.isdir(d):
            shutil.rmtree(d)
    os.makedirs(os.path.join(SITE, 'words'), exist_ok=True)
    merged, types, stats = parse_alar()
    print('parsed entries:', stats['entries_parsed'], '| unique words:', stats['unique_words'],
          '| defs:', stats['defs_total'], '| types:', len(types))
    manifest, file_index = build_data_files(merged, types)
    print('letter files:', len(manifest['files']))
    n_phones, phone_bytes, _ = build_phone_index(merged, manifest, file_index)
    print('phone index entries:', n_phones, '| bytes:', phone_bytes)
    kaikki = load_kaikki()
    common, missing = build_common_words(merged, kaikki)
    print('common words built:', len(common), '| missing from both sources:', missing)
    n_keys, rev_sizes = build_reverse_index(
        merged, manifest, set(r['kn'] for r in common))
    print('reverse index keywords:', n_keys, '| bytes:', rev_sizes)
    pivot_cov = collections.Counter()
    pivot_miss = []
    for r in common:
        for lang in ('hi', 'ta', 'te', 'ml'):
            if r['pivot'].get(lang):
                pivot_cov[lang] += 1
            else:
                pivot_miss.append((r['kn'], r['en'], lang))
    print('pivot coverage (of %d):' % len(common), dict(pivot_cov))
    print('pivot misses:', pivot_miss)
    # enrich manifest with per-head counts for the browse grid
    head_counts = collections.Counter(v['head'] for v in merged.values())
    manifest['headCounts'] = dict(head_counts)
    # write main.js from template with embedded manifest + common list
    with open(os.path.join(ROOT, 'main.js.tpl'), encoding='utf-8') as f:
        tpl = f.read()
    common_js = [{'kn': r['kn'], 'en': r['en'], 'slug': r['slug'], 'cat': r['cat']}
                 for r in common]
    js = tpl.replace('__MANIFEST__', json.dumps(manifest, ensure_ascii=False))
    js = js.replace('__COMMON__', json.dumps(common_js, ensure_ascii=False))
    with open(os.path.join(SITE, 'main.js'), 'w', encoding='utf-8') as f:
        f.write(js)
    # render pages
    with open(os.path.join(SITE, 'index.html'), 'w', encoding='utf-8') as f:
        f.write(render_home(manifest, common))
    with open(os.path.join(SITE, 'about.html'), 'w', encoding='utf-8') as f:
        f.write(render_about())
    by_cat = collections.defaultdict(list)
    for r in common:
        by_cat[r['cat']].append(r)
    for r in common:
        with open(os.path.join(SITE, 'words', r['slug'] + '.html'), 'w', encoding='utf-8') as f:
            f.write(render_word_page(r, types, by_cat[r['cat']]))
    n_urls = write_seo(common)
    # report
    total = 0
    files = []
    for dirpath, _dirs, names in os.walk(SITE):
        for n in names:
            p = os.path.join(dirpath, n)
            sz = os.path.getsize(p)
            total += sz
            files.append((os.path.relpath(p, SITE), sz))
    files.sort(key=lambda x: -x[1])
    print('---')
    print('site files:', len(files), '| total bytes:', total, '=', round(total / 1048576, 2), 'MB')
    print('sitemap urls:', n_urls)
    for name, sz in files[:12]:
        print('  %10d  %s' % (sz, name))
    with open(os.path.join(ROOT, 'build-report.json'), 'w', encoding='utf-8') as f:
        json.dump({'stats': stats, 'files': files, 'total_bytes': total,
                   'sitemap_urls': n_urls, 'common_missing': missing,
                   'pivot_coverage': dict(pivot_cov),
                   'letter_files': len(manifest['files']),
                   'phone_entries': n_phones, 'reverse_keywords': n_keys,
                   'reverse_sizes': rev_sizes}, f, indent=1)

if __name__ == '__main__':
    main()
