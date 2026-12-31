#!/usr/bin/env python3
"""Index and checks for the graphs in this repository.

graphs.py index        write INDEX.md, the README.md of every topic folder and the pictures in README.md from graphs.csv
graphs.py check        exit 1 unless files, names, rows and generated pages agree
graphs.py find WORDS   list the graphs whose title, sees or says holds all the words
graphs.py new LETTER   print the next free ID of a topic
"""
import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COLUMNS = ['id', 'file', 'title', 'sees', 'says', 'solutions', 'D', 'status', 'finding', 'script', 'data',
           'old_names', 'made']
TOPICS = {
    'P': ('periods', 'the echo period: against D, against the solution number, formulas for it'),
    'S': ('solutions', 'the solutions themselves: where they exist, their shapes, overviews'),
    'F': ('flips', 'the field on the light cone: flips, rests, swings, the magnet'),
    'C': ('center', 'the center and the core'),
    'G': ('growth', 'growing modes of round disturbances, growth lines, counts, dots that meet'),
    'N': ('nonround', 'disturbances that are not round (l = 2 and up) and their growth'),
    'L': ('light', 'light rays, light rings, turns of light'),
    'W': ('waves', 'waves held by light rings, and other waves on the solutions'),
    'K': ('collapse', "tuned collapses, squashed collapses, the critical exponent, why nature picks Choptuik's solution"),
    'E': ('echofree', 'solutions without an echo'),
    'H': ('horizon', 'the Cauchy horizon'),
    'M': ('maps', 'how things hang together, what is derived, checklists, accuracy of methods'),
}
FOLDERS = {folder: letter for letter, (folder, _) in TOPICS.items()}
FILE = re.compile(r'([a-z]+)/([A-Z]\d{3})-[a-z0-9]+(?:-[a-z0-9]+){1,5}\.svg')
STATUS = re.compile(r'current|replaced by ([A-Z]\d{3})|withdrawn: \S.*')
SHOWN = re.compile(r'(<!-- graphs: ([A-Z0-9 ]+) -->\n).*?(<!-- /graphs -->)', re.S)
NOTE = '<!-- written by tools/graphs.py index from graphs.csv; edit graphs.csv instead -->\n'


def read_rows():
    with open(ROOT / 'graphs.csv', newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        rows = list(reader)
    if reader.fieldnames != COLUMNS:
        sys.exit(f'graphs.csv: columns are {reader.fieldnames}, not {COLUMNS}')
    return rows


def topic_rows(rows, letter):
    return sorted((r for r in rows if r['id'].startswith(letter)), key=lambda r: r['id'])


def cell(text):
    return ' '.join(text.split()).replace('|', '\\|')


def picture(r, link):
    status = '' if r['status'] == 'current' else f" **Status: {cell(r['status'])}.**"
    return f"{cell(r['says'])}{status}\n\n![{r['id']}: {cell(r['title'])}]({link})\n"


def front_page(rows):
    """README.md with the graphs that its comment names."""
    by_id = {r['id']: r for r in rows}
    def fill(m):
        shown = [by_id[i] for i in m[2].split() if i in by_id]
        return m[1] + '\n' + '\n'.join(
            f"### {r['id']} {cell(r['title'])}\n\n{picture(r, r['file'])}" for r in shown) + '\n' + m[3]
    return SHOWN.sub(fill, (ROOT / 'README.md').read_text(encoding='utf-8'))


def pages(rows):
    """Every generated page, by its path."""
    out = [NOTE, '# All graphs\n', 'Every graph by topic. The ID opens the picture.\n']
    out.append(' · '.join(f'[{folder}](#{folder})' for folder, _ in TOPICS.values()) + '\n')
    result = {}
    for letter, (folder, about) in TOPICS.items():
        own = topic_rows(rows, letter)
        out.append(f'## {folder}\n')
        out.append(f'{letter}: {about}. With pictures: [{folder}/]({folder}/README.md)\n')
        out.append('| ID | title | says | solutions | D | status |\n|---|---|---|---|---|---|')
        page = [NOTE, f'# {folder}\n', f'{about[0].upper()}{about[1:]}. All topics: [INDEX.md](../INDEX.md)\n']
        for r in own:
            out.append('| ' + ' | '.join([f"[{r['id']}]({r['file']})"] + [
                cell(r[k]) for k in ('title', 'says', 'solutions', 'D', 'status')]) + ' |')
            page.append(f"## {r['id']} {cell(r['title'])}\n")
            page.append(picture(r, Path(r['file']).name))
        out.append('')
        result[ROOT / folder / 'README.md'] = '\n'.join(page)
    result[ROOT / 'INDEX.md'] = '\n'.join(out)
    result[ROOT / 'README.md'] = front_page(rows)
    return result


def index():
    rows = read_rows()
    for path, text in pages(rows).items():
        path.parent.mkdir(exist_ok=True)
        path.write_text(text, encoding='utf-8')
    print(f'{len(rows)} graphs in {len({r["id"][0] for r in rows})} topics')


def check():
    rows, bad = read_rows(), []
    ids = [r['id'] for r in rows]
    files = [r['file'] for r in rows]
    on_disk = {str(p.relative_to(ROOT)) for p in ROOT.rglob('*.svg') if '.git' not in p.parts}
    bad += [f'{i}: the ID stands in {ids.count(i)} rows' for i in sorted(set(ids)) if ids.count(i) > 1]
    bad += [f'{f}: the file stands in {files.count(f)} rows' for f in sorted(set(files)) if files.count(f) > 1]
    bad += [f'{f}: no row in graphs.csv' for f in sorted(on_disk - set(files))]
    bad += [f'{f}: in graphs.csv, but no such file' for f in sorted(set(files) - on_disk)]
    for r in rows:
        name = r['id'] or r['file']
        m = FILE.fullmatch(r['file'])
        if not m:
            bad.append(f"{name}: {r['file']} is not folder/ID-two-to-six-words.svg")
        elif m[2] != r['id']:
            bad.append(f"{name}: the file is named {m[2]}")
        elif FOLDERS.get(m[1]) != r['id'][0]:
            bad.append(f"{name}: letter {r['id'][0]} does not belong in {m[1]}/")
        bad += [f'{name}: {k} is empty' for k in ('title', 'sees', 'says', 'status', 'made') if not r[k].strip()]
        status = STATUS.fullmatch(r['status'])
        if r['status'].strip() and not status:
            bad.append(f"{name}: status '{r['status']}' is not current, replaced by ID or withdrawn: reason")
        elif status and status[1] and (status[1] not in ids or status[1] == r['id']):
            bad.append(f"{name}: replaced by {status[1]}, which is no other graph")
        if r['made'] and not re.fullmatch(r'\d{4}-\d\d-\d\d', r['made']):
            bad.append(f"{name}: made '{r['made']}' is not a date")
    bad += [f'{f}: no dark mode (prefers-color-scheme)' for f in sorted(on_disk)
            if 'prefers-color-scheme' not in (ROOT / f).read_text(encoding='utf-8')]
    old = [n for r in rows for n in re.split(r'[;\s]+', r['old_names']) if n]
    gist = (ROOT / 'tools' / 'gist_names.txt').read_text(encoding='utf-8').split()
    bad += [f'old name {n}: {old.count(n)} times in old_names, not once' for n in gist if old.count(n) != 1]
    bad += [f'old name {n}: not in tools/gist_names.txt' for n in sorted(set(old) - set(gist))]
    for path, text in pages(rows).items():
        if not path.exists() or path.read_text(encoding='utf-8') != text:
            bad.append(f'{path.relative_to(ROOT)}: not current, run tools/graphs.py index')
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')
    bad += [f'README.md: no file {link}' for link in re.findall(r'\]\(([^)#:]+)\)', readme) if not (ROOT / link).exists()]
    bad += [f'README.md: no graph {i}' for m in SHOWN.finditer(readme) for i in m[2].split() if i not in ids]
    print('\n'.join(bad) if bad else f'ok: {len(rows)} graphs, {len(gist)} old names')
    return 1 if bad else 0


def find(words):
    hits = [r for r in read_rows()
            if all(w.lower() in f"{r['title']} {r['sees']} {r['says']}".lower() for w in words)]
    for r in hits:
        print(f"{r['id']}  {r['file']}" + ('' if r['status'] == 'current' else f"  ({r['status']})"))
        print(f"      {r['says']}")
    return 0 if hits else 1


def new(letter):
    letter = letter.upper()
    if letter not in TOPICS:
        sys.exit(f"no topic {letter}; the letters are {' '.join(TOPICS)}")
    print(f"{letter}{max([int(r['id'][1:]) for r in topic_rows(read_rows(), letter)], default=0) + 1:03d}")


def main(args):
    if args == ['index']:
        return index()
    if args == ['check']:
        return check()
    if len(args) > 1 and args[0] == 'find':
        return find([w for a in args[1:] for w in a.split()])
    if len(args) == 2 and args[0] == 'new':
        return new(args[1])
    sys.exit(__doc__)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
