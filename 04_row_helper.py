# VERBATIM (hdr.py of batch 16; only the data path is a placeholder). Every rows file (rowsQ1.py ...) starts with
# this and then calls add(term, baseline, model_output, reasoning[, refs]).
# The reasoning text marks every Latin quotation as <<...>>. add() finds the unit containing the quotation
# (normalised substring match), records (work, ref), and appends ' [Work ref]' after the quotation.
R = []
import json as _j, re as _re, unicodedata as _ud
_D0='PATH/TO/b16/'
_U=_j.load(open(_D0+'units16.json'))
def _n(s):
    s=_ud.normalize('NFD',s); s=''.join(c for c in s if _ud.category(c)!='Mn')
    s=s.lower().replace('j','i').replace('æ','ae').replace('œ','oe').replace('v','u'); s=_re.sub(r'[^a-z ]+',' ',s)
    return _re.sub(r'\s+',' ',s).strip()
_N=[' '+_n(u['text'])+' ' for u in _U]
UNRES=[]
def _find(q,wk=None):
    p=' '+_n(q)+' '
    return [i for i,t in enumerate(_N) if p in t and (not wk or _U[i]['work'].startswith(wk))]
def add(term, base, out, why, refs=None):
    if refs is None:
        refs=[]; seen=set()
        def rep(m):
            body=m.group(1); wk=None
            mm=_re.match(r'^([A-Z][A-Za-z .()]{2,40}):(.+)$',body)
            if mm: wk,body=mm.group(1).strip(),mm.group(2).strip()
            c=_find(body,wk)
            if not c:
                UNRES.append((term,body)); print('UNRESOLVED',term,'|',body); return '<<'+body+'>>'
            i=c[0]; u=_U[i]; key=(u['work'],u['ref'])
            if key not in refs: refs.append(key)
            lab='' if key in seen else ' ['+u['work']+' '+u['ref']+']'
            seen.add(key)
            return '<<'+body+'>>'+lab
        why=_re.sub(r'<<(.+?)>>',rep,why)
    R.append((term, base, out, why, refs))
NA = 'NOT ATTESTED in this batch'; B = ''
def W(name): return lambda r: (name, r)
