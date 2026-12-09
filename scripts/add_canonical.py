#!/usr/bin/env python3
"""给所有页面加上指向 dianbaosousuo.com 的 canonical 标签，可重复运行。

同一份网站同时部署在 dianbaosousuo.com、www.dianbaosousuo.com、feijiqun.github.io、
feijiqun.pages.dev 上，canonical 告诉搜索引擎以 dianbaosousuo.com 为准。

用法:
    python3 scripts/add_canonical.py
"""
import os
import re
import subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://dianbaosousuo.com'
# 不需要被收录的页面（跳转页、404 等）
SKIP = {'404.html', 'go/index.html', 'link/index.html'}
CANONICAL_RE = re.compile(r'\n?[ \t]*<link rel=["\']?canonical["\']?[^>]*>')


def canonical_url(path):
    d = os.path.dirname(path)
    return f'{SITE}/{d}/' if d else f'{SITE}/'


def main():
    files = subprocess.run(['git', 'ls-files', '*index.html'], cwd=ROOT, check=True,
                           capture_output=True, text=True).stdout.split()
    changed = 0
    for path in files:
        if path in SKIP:
            continue
        f = os.path.join(ROOT, path)
        s = open(f, encoding='utf-8').read()
        tag = f'<link rel=canonical href="{canonical_url(path)}">'
        new = CANONICAL_RE.sub('', s)
        new, n = re.subn(r'(</title>)', r'\1\n    ' + tag, new, count=1)
        if not n:
            print('跳过（没有 <title>）:', path)
            continue
        if new != s:
            with open(f, 'w', encoding='utf-8') as fh:
                fh.write(new)
            changed += 1
    print('更新', changed, '个页面')


if __name__ == '__main__':
    main()
