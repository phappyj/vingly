#!/usr/bin/env python3
"""Static link checker for the Vingly repo.

Checks every local href/src in the English hub pages and the /ko/ pages:
 - the target file exists (query/hash stripped)
 - the fragment (#id) exists in the target page
 - absolute paths ("/ko/x.html") resolve from the repo root
"""
import os, re, sys, urllib.parse

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
ROOT = os.path.abspath('.')
pages = []
for base, dirs, files in os.walk('.'):
    if '.git' in base.split(os.sep):
        continue
    for f in files:
        if f.endswith('.html'):
            pages.append(os.path.normpath(os.path.join(base, f)))

ids_cache = {}

def get_ids(path):
    if path not in ids_cache:
        try:
            txt = open(path, encoding='utf-8').read()
        except Exception:
            ids_cache[path] = set()
            return ids_cache[path]
        ids_cache[path] = set(re.findall(r'\bid="([^"]+)"', txt))
    return ids_cache[path]

href_re = re.compile(r'(?:href|src)="([^"]+)"')
errors = []
checked = 0

for page in sorted(pages):
    txt = open(page, encoding='utf-8').read()
    for raw in href_re.findall(txt):
        if raw.startswith(('http://', 'https://', 'mailto:', 'data:', '//', 'tel:', 'javascript:')):
            continue
        if '${' in raw:          # JS template literal inside a script string, not a real link
            continue
        if raw.startswith('#'):
            frag = raw[1:]
            if frag and frag not in get_ids(page):
                errors.append(f'{page}: missing anchor {raw}')
            continue
        checked += 1
        parsed = urllib.parse.urlsplit(raw)
        path = urllib.parse.unquote(parsed.path)
        frag = parsed.fragment
        if path == '':
            target = page
        elif path.startswith('/'):
            target = os.path.normpath('.' + path)
        else:
            target = os.path.normpath(os.path.join(os.path.dirname(page), path))
        if path.endswith('/'):
            target = os.path.normpath(os.path.join(target, 'index.html'))
        if not os.path.exists(target):
            errors.append(f'{page}: {raw} -> missing file {target}')
            continue
        if frag and target.endswith('.html'):
            if frag not in get_ids(target):
                errors.append(f'{page}: {raw} -> missing anchor #{frag} in {target}')

print(f'pages scanned: {len(pages)}')
print(f'local links checked: {checked}')
if errors:
    print(f'ERRORS: {len(errors)}')
    for e in errors:
        print(' -', e)
    sys.exit(1)
print('OK: no broken local links')
