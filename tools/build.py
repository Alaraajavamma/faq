#!/usr/bin/env python3
"""Build public/faq.json from the markdown in faq/."""
import glob, json, os, re, sys, unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
META = re.compile(r'^<!--\s*(.*?)\s*-->\s*$')


def slugify(text):
    text = unicodedata.normalize('NFKD', text).encode('ascii', 'ignore').decode()
    return re.sub(r'-+', '-', re.sub(r'[^a-z0-9]+', '-', text.lower())).strip('-')[:70]


def parse(path):
    category, entries, cur, fence = None, [], None, False
    for line in open(path, encoding='utf-8').read().split('\n'):
        if line.startswith('```'):
            fence = not fence
        meta = None if fence else META.match(line)
        if not fence and line.startswith('## '):
            cur = {'question': line[3:].strip(), 'body': [], 'keywords': ''}
            entries.append(cur)
        elif not fence and line.startswith('# ') and category is None:
            category = line[2:].strip()
        elif cur is None:
            continue
        elif meta:
            for part in meta.group(1).split('|'):
                key, _, value = part.partition(':')
                if key.strip().lower() == 'keywords':
                    cur['keywords'] = value
        else:
            cur['body'].append(line)
    return category, entries


def main():
    files = sorted(glob.glob(os.path.join(ROOT, 'faq', '*.md')))
    if not files:
        sys.exit('faq/: nothing to build')

    categories, entries, seen = [], [], {}
    for path in files:
        name = os.path.basename(path)
        category, found = parse(path)
        if not category:
            sys.exit(f'{name}: needs "# Category" on the first line')
        categories.append(category)

        for e in found:
            question = e['question']
            answer = '\n'.join(e['body']).strip()
            keywords = [k.strip() for k in e['keywords'].split(',') if k.strip()]
            if not answer:
                sys.exit(f'{name}: "{question}" has no answer')
            if not keywords:
                sys.exit(f'{name}: "{question}" needs <!-- keywords: one, two -->')

            slug = slugify(question)
            if slug in seen:
                sys.exit(f'{name}: "{question}" and "{seen[slug]}" make the same link')
            seen[slug] = question

            entries.append({'slug': slug, 'category': category, 'question': question,
                            'answer': answer, 'keywords': keywords})

    os.makedirs(os.path.join(ROOT, 'public'), exist_ok=True)
    with open(os.path.join(ROOT, 'public', 'faq.json'), 'w', encoding='utf-8') as f:
        json.dump({'count': len(entries), 'categories': categories, 'entries': entries},
                  f, ensure_ascii=False, indent=1)
        f.write('\n')
    print(f'{len(entries)} entries')


main()
