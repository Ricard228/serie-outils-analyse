# -*- coding: utf-8 -*-
import sys, re; sys.path.insert(0, '/home/claude/article/scripts')
from logsnip import out
from wb import Hl
def _dedent(res):
    m = min(len(l) - len(l.lstrip()) for l in res if l.strip()); m = min(m, 6)
    return [l[m:] for l in res]
def grab(n, pats, maxw=80, sep_after=0, start=None):
    o = out(n, maxw=maxw)[1:]; res = []
    if start:
        k = [i for i, l in enumerate(o) if start in l][0]; o = o[k:]
    for l in o:
        if any((p.search(l) if hasattr(p, 'search') else p in l) for p in pats): res.append(l.rstrip())
    if sep_after is not None and res: res.insert(sep_after + 1, '-' * max(len(l) for l in res))
    return _dedent(res)
def hl(tag, lines, i, sub, color='r'):
    c = lines[i].index(sub); return Hl(tag, i, c, c + len(sub), color)
from logsnip import L as _L
def raw(a, b, maxw=80):
    return _dedent([l[:maxw].rstrip() for l in _L[a - 1:b]])
def pick(n, idxs, maxw=80):
    o = out(n, maxw=maxw); return _dedent([o[i].rstrip() for i in idxs])
