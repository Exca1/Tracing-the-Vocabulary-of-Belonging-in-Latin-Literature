# VERBATIM (chk10.py, batch-16 paths). Run after every rows file is written; the batch is not built until bad == 0.
# Check 1: every cited (work, ref) exists in the parsed units.
# Check 2: every <<Latin phrase>> in the reasoning occurs, after normalisation, in the concatenated text of ALL
#          units of the batch (a string test, so it proves the quotation exists, not where or what it means).
# Check 3 (warning only): for each cited unit, at least one of the row's quotations occurs inside that unit.
import json,re,unicodedata,sys,glob
D='PATH/TO/b16/'
U=json.load(open(D+'units16.json')); IDX={(u['work'],u['ref']):i for i,u in enumerate(U)}
H=json.load(open(D+'hits16.json')); P=json.load(open(D+'P13.json')); P['vulgus']=r'\bv[ou]lg\w*'
def nrm(s):
    s=unicodedata.normalize('NFD',s); s=''.join(c for c in s if unicodedata.category(c)!='Mn')
    s=s.lower().replace('j','i').replace('æ','ae').replace('œ','oe').replace('v','u'); s=re.sub(r'[^a-z ]+',' ',s)
    return re.sub(r'\s+',' ',s).strip()
ALL=' '+nrm(' '.join(u['text'] for u in U))+' '
ns={}; exec('\n'.join(open(f).read() for f in sorted(glob.glob(D+'rowsQ*.py'))),ns)
bad=0; terms=[]
for t,b,o,why,refs in ns['R']:
    if t not in terms: terms.append(t)
    for r in refs:
        if r not in IDX: print('MISSING',t,r); bad+=1
    for ph in re.findall(r'<<(.+?)>>',why):
        p=nrm(ph)
        if p and ' '+p+' ' not in ALL: print('BAD',t,'|',ph); bad+=1

W_=0
for t,b,o,why,refs in ns['R']:
    phs=[nrm(p) for p in re.findall(r'<<(.+?)>>',why)]
    for r in refs:
        if r in IDX:
            un=' '+nrm(U[IDX[r]]['text'])+' '
            if phs and not any(p and ' '+p+' ' in un for p in phs): print('NOQUOTE',t,r); W_+=1
print('noquote warnings',W_)
print('rows',len(ns['R']),'terms',len(terms),'bad',bad)
