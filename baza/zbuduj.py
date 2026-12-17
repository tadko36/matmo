#!/usr/bin/env python3
"""Zamienia pliki baza/klasa*.txt na bazę zadań (JSON) i wstawia ją do index.html.

Format pliku: '# 4' – numer klasy, '## Nazwa tematu' – temat, potem wiersze:
  zmienne | treść | odpowiedź | wskazówka | warunek | poziom
"""
import json, re, glob, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
APP = os.path.join(HERE, '..', 'index.html')

def parse():
    db, stats = {}, {}
    for path in sorted(glob.glob(os.path.join(HERE, 'klasa*.txt'))):
        g, topic = None, None
        for ln, raw in enumerate(open(path, encoding='utf-8'), 1):
            line = raw.rstrip('\n')
            if not line.strip():
                continue
            m = re.match(r'^#\s+(\d)\s*$', line)
            if m:
                g = int(m.group(1)); continue
            if line.startswith('## '):
                topic = line[3:].strip(); continue
            if line.startswith('#'):
                continue
            parts = [p.strip() for p in re.split(r'(?<=\s)\|(?=\s|$)', line)]
            if len(parts) < 3:
                sys.exit(f'{os.path.basename(path)}:{ln}: za mało pól')
            while len(parts) < 6:
                parts.append('')
            vars_, text, ans, hint, cond, lvl = parts[:6]
            lvl = int(lvl) if lvl else 1
            if lvl > 2:          # wiersze robocze oznaczone poziomem 9 są pomijane
                continue
            key = f'{g}|{topic}'
            db.setdefault(key, []).append([vars_ if vars_ != '-' else '', text, ans, hint, cond, lvl])
            stats[g] = stats.get(g, 0) + 1
    return db, stats

def main():
    db, stats = parse()
    payload = json.dumps(db, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    s = open(APP, encoding='utf-8').read()
    tag = f'<script type="application/json" id="zadaniaDB">{payload}</script>'
    if 'id="zadaniaDB"' in s:
        s = re.sub(r'<script type="application/json" id="zadaniaDB">.*?</script>', lambda m: tag, s, count=1, flags=re.S)
    else:
        s = s.replace('<script>\n{\n/* ---------- helpers', tag + '\n<script>\n{\n/* ---------- helpers', 1)
        assert 'id="zadaniaDB"' in s, 'nie znaleziono miejsca na bazę'
    open(APP, 'w', encoding='utf-8').write(s)
    total = sum(stats.values())
    print('tematy:', len(db), 'zadania:', total, 'wg klas:', dict(sorted(stats.items())))

if __name__ == '__main__':
    main()
