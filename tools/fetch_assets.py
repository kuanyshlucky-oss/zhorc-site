#!/usr/bin/env python3
"""Скачивает фото/PDF/видео со старого zhorc.kz в репозиторий (папки gallery/ и gallery_gen/).
Запуск из корня репозитория: python3 tools/fetch_assets.py"""
import os, sys, urllib.parse, urllib.request
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
urls = [u.strip() for u in open(os.path.join(root, 'tools', 'assets-urls.txt'), encoding='utf-8') if u.strip()]
ok = fail = 0
for u in urls:
    rel = urllib.parse.unquote(u.split('zhorc.kz/', 1)[1])
    dst = os.path.join(root, *rel.split('/'))
    if os.path.exists(dst) and os.path.getsize(dst) > 0:
        ok += 1; continue
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    try:
        q = 'https://zhorc.kz/' + urllib.parse.quote(rel)
        req = urllib.request.Request(q, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=120) as r, open(dst, 'wb') as f:
            f.write(r.read())
        ok += 1; print('ok  ', rel)
    except Exception as e:
        fail += 1; print('FAIL', rel, e, file=sys.stderr)
print(f'done: {ok} ok, {fail} failed of {len(urls)}')
