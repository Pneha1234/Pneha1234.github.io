"""Create Finnish page bodies from the English ones using the translation tables in tools/fi/.
python tools/translate.py  -> writes src/pages/fi/<page>.html and lists any English text left untranslated."""
import re, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'fi'))
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
from common import COMMON, FINTECH, HEALTH, RT
TABLES = {'fintech-ewallet': FINTECH, 'healthcare-platform': HEALTH, 'real-time-driver-data': RT}
try:
    from aifirst import AIFIRST; TABLES['ai-first-engineering'] = AIFIRST
except ImportError: pass
try:
    from aiplatform import AIP; TABLES['governed-ai-platform'] = AIP
except ImportError: pass
try:
    from compliance import COMP; TABLES['saas-compliance'] = COMP
except ImportError: pass
KEEP = re.compile(r'^[\s\d/→↓·.,:+%()–-]*$')
for page, table in TABLES.items():
    T = dict(COMMON); T.update(table)
    s = open(os.path.join(ROOT, 'src/pages/en', page + '.html'), encoding='utf-8').read()
    left = []
    def rep(m):
        raw = m.group(1); txt = ' '.join(raw.split())
        if not txt or '{{' in txt or KEEP.match(txt): return m.group(0)
        if txt in T:
            lead = raw[:len(raw) - len(raw.lstrip())]; trail = raw[len(raw.rstrip()):]
            return '>' + lead + T[txt] + trail + '<'
        left.append(txt); return m.group(0)
    out = re.sub(r'>([^<>]+)<', rep, s)
    out = re.sub(r"\{\{ url\('((?!assets)[^']*)'\) \}\}", r"{{ url('\1', lang='fi') }}", out)
    out = out.replace('aria-label="On this page"', 'aria-label="Tällä sivulla"').replace('aria-label="Chapters"', 'aria-label="Luvut"').replace('aria-label="Chapters, part 2"', 'aria-label="Luvut, osa 2"').replace('aria-label="Chapters, part 3"', 'aria-label="Luvut, osa 3"')
    open(os.path.join(ROOT, 'src/pages/fi', page + '.html'), 'w', encoding='utf-8').write(out)
    real = [x for x in left if re.search('[a-z]{3}', x)]
    print(page, 'untranslated:', len(real)); [print('   ', x[:110]) for x in real[:60]]
