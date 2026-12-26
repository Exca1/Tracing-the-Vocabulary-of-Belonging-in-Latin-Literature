#!/usr/bin/env python3
"""Reconstruction of the Perseus TEI/EpiDoc parser used in batches 15-16.
Splits each file into 'units' (prose: lowest-level textpart; verse: one <l>) with a citation ref,
plus a normalised copy (norm) used only for searching."""
import sys, re, json, unicodedata, xml.etree.ElementTree as ET
import re as _r
def loc(e): return _r.sub(r'^\{.*\}','',e.tag) if isinstance(e.tag,str) else ''
def isdiv(e): return _r.fullmatch(r'div\d?',loc(e)) is not None
def norm(s):
    s = unicodedata.normalize('NFD', s)
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    s = s.lower().replace('j', 'i').replace('æ', 'ae').replace('œ', 'oe').replace('v', 'u')
    s = re.sub(r'[^a-z ]+', ' ', s)
    return re.sub(r'\s+', ' ', s).strip()
def text_of(el, skip=('note', 'bibl', 'head')):
    out = []
    def walk(e):
        tag = loc(e)
        if tag in skip: 
            if e.tail: out.append(e.tail)
            return
        if e.text: out.append(e.text)
        for c in e: walk(c)
        if e.tail: out.append(e.tail)
    if el.text: out.append(el.text)
    for c in el: walk(c)
    return re.sub(r'\s+', ' ', ''.join(out)).strip()
def parse(path, work, author):
    raw = open(path, encoding='utf-8').read()
    raw = raw.replace('&lsquo;', '‘').replace('&rsquo;', '’')   # entity fix needed for 1 file
    root = ET.fromstring(raw.encode('utf-8'))
    body = next(e for e in root.iter() if loc(e)=='body')
    units = []
    def walk(el, ref):
        kids = [c for c in el if isdiv(c)]
        if kids:
            for c in kids:
                n = c.get('n'); walk(c, ref + ([n] if n else []))
            return
        ls = [e for e in el.iter() if loc(e)=='l']
        has_p = any(loc(e)=='p' for e in el.iter())
        if ls and not has_p:   # verse: one unit per line
            for i, l in enumerate(ls, 1):
                t = text_of(l)
                if t: units.append(dict(work=work, author=author, ref='.'.join(ref + [l.get('n') or str(i)]), kind='verse', text=t, norm=norm(t)))
        else:
            t = text_of(el)
            if t: units.append(dict(work=work, author=author, ref='.'.join(ref), kind='prose', text=t, norm=norm(t)))
    walk(body, [])
    return units
if __name__ == '__main__':
    # usage: parse_perseus.py out.json path:work:author ...
    out, units = sys.argv[1], []
    for spec in sys.argv[2:]:
        p, w, a = spec.split('|'); units += parse(p, w, a)
    json.dump(units, open(out, 'w'), ensure_ascii=False)
    from collections import Counter
    c = Counter(u['work'] for u in units); print(len(units), dict(c))
