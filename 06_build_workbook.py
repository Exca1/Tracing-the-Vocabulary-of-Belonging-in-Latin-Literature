# Batch-16 build script as it ran (batch-15 script as displayed in the session + the batch-16 patch list).
# It is the ONLY step that touches the master workbook. NOT RUNNABLE AS-IS: it exec()s a segment of an older
# script (build_batch3.py: dicts KEY and SEARCH, term -> hit-key and term -> pattern text) that was lost with the
# container, and long NOTES prose is abbreviated here (the full text is in the 'Notes & Verification' tab).
import json, re, math, sys, unicodedata, copy, shutil, glob
from collections import Counter, OrderedDict
SP='PATH/TO/'; D=SP+'b16/'
ns={}; exec(''.join(open(f).read()+'\n' for f in sorted(glob.glob(D+'rowsQ*.py'),key=lambda x:int(x.split('rowsQ')[1][:-3]))), ns); R=ns['R']
MASTER='latin_word_study_master.xlsx'
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
U=json.load(open(D+'units16.json')); H=json.load(open(D+'hits16.json')); P=json.load(open(D+'P13.json'))
IDX={}
for i,u in enumerate(U): IDX.setdefault((u['work'],u['ref']),[]).append(i)
SILV='Silver Latin (early Empire), c. AD 17-130'
AU={}   # work -> (author string for column E, period label for column G)
SEN=[('De Consolatione ad Helviam','c. AD 42','consolation addressed to his mother from exile'),('De Consolatione ad Marciam','c. AD 40','consolation addressed to a bereaved mother'),('De Consolatione ad Polybium','c. AD 43','consolation to an imperial freedman, written from exile'),('De Constantia','date uncertain, 40s-60s','essay on the Stoic sage addressed to Serenus'),('De Ira','c. AD 41-49','three-book essay on anger'),('De Otio','date uncertain, 60s','essay on withdrawal from public life'),('De Providentia','date uncertain, 60s','essay on why good men suffer'),('De Tranquillitate Animi','date uncertain, 50s-60s','essay on peace of mind, addressed to Serenus'),('De Vita Beata','c. AD 58','essay on the happy life, addressed to his brother')]
for k,dt,d in SEN: AU[k]=("Seneca the Younger, "+k+" (Silver, "+dt+", dates from memory; "+d+")",SILV)
TERT='Early Christian Latin (late second to early third century), c. AD 197-220'
SIDP='Late Antique Latin (fifth century), c. AD 430-489'
AU['Apologeticum']=("Tertullian, Apologeticum (Early Christian Latin, c. AD 197, date from memory; prose defence of the Christians addressed to Roman magistrates)",TERT)
AU['De Spectaculis']=("Tertullian, De Spectaculis (Early Christian Latin, c. AD 197-202, date from memory; prose treatise against attending public shows)",TERT)
AU['Epistulae VIII-IX (Sidonius)']=("Sidonius Apollinaris, Epistulae VIII-IX (Late Antique, fifth century, c. AD 430-489, dates from memory; Gallo-Roman bishop and letter-writer, letters of his later years)",SIDP)
def author_for(u): return AU[u['work']]
def plain(t): return ''.join(unicodedata.normalize('NFD',c)[0] for c in t)
def passage(i, rx):                      # builds the 'Passage Text' cell from the XML text, never from the model
    u=U[i]; w,r=u['work'],u['ref']
    t=re.sub(r'\s+',' ',u['text'].replace('\n',' ')).strip()
    if u['kind']=='verse':
        pv=''
        if i>0 and U[i-1]['work']==w and U[i-1]['kind']=='verse': pv=re.sub(r'\s+',' ',U[i-1]['text']).strip()
        s=(pv+' / ' if pv else '')+t
        return f'{w} {r} - "{s}"'
    m=rx.search(plain(t)) or rx.search(t) or rx.search(u['norm'])
    if not m: s=t[:320]
    else:
        pos=m.start()
        a=max(t.rfind('. ',0,pos),t.rfind('? ',0,pos),t.rfind('! ',0,pos)); a=0 if a<0 else a+2
        ends=[x for x in (t.find('. ',m.end()),t.find('? ',m.end()),t.find('! ',m.end())) if x>=0]
        b=min(ends)+1 if ends else len(t)
        s=t[a:b]
        if len(s)>420:
            off=pos-a; lo=max(0,off-200); hi=min(len(s),off+220)
            s=('…' if lo else '')+s[lo:hi]+('…' if hi<len(s) else '')
    return f'{w} {r} - "{s}"'
KEY={}; SEARCH={}   # <-- restored from build_batch3.py in the original run (lost)
def pkey(t): return KEY.get(t,t)
def nrm(s):
    s=unicodedata.normalize('NFD',s); s=''.join(c for c in s if unicodedata.category(c)!='Mn')
    s=s.lower().replace('j','i').replace('æ','ae').replace('œ','oe').replace('v','u'); s=re.sub(r'[^a-z ]+',' ',s)
    return re.sub(r'\s+',' ',s).strip()
ALLC=' '+nrm(' '.join(u['text'] for u in U))+' '
bad=[]; nph=0
def check(why):                          # same phrase test as 05_verify_quotes.py, repeated at build time
    global nph
    for ph in re.findall(r'<<(.+?)>>',why):
        for part in re.split(r'\s*(?:\.\.\.|…|/|--)\s*',ph):
            p=nrm(part)
            if p:
                nph+=1
                if (' '+p+' ') not in ALLC: bad.append(part)
wb=load_workbook(MASTER); ws=wb['Latin Word Study']; cov=wb['Coverage']; last_old=ws.max_row
BASEMAP={}
for r in range(3,last_old+1):
    t=ws.cell(r,1).value; b=ws.cell(r,2).value
    if b and t not in BASEMAP: BASEMAP[t]=b      # baseline meaning copied from the term's first existing row
PATX={'optimates / populares':r'optimat\w*|popular\w*','novus homo':r'nov\w+ homin\w*|homin\w* nov\w*|novitat\w*|ignoto et novo','erus / herus (comparison)':r'\beros?\b|\bheri\b|\beri\b|erili\w*|erum\b','populus':r'popul\w+','plebs / plebeius':r'pleb\w*','Poenus / Punicus':r'fallax|poen\w*|punic\w*','vulgus':r'v[ou]lg\w*','Germanus':r'german\w*','mollities':r'moll\w*','superstitio':r'superstit\w*|superstes|superstit\w*','religio':r'\brel+ig\w*'}
def phrase_rx(ph):
    ws_=[w for w in nrm(ph).split()][:3]
    if not ws_: return None
    def fl(w): return w.replace('u','[uv]').replace('i','[ij]')
    return re.compile(r'\b'+r'\W+'.join(fl(w) for w in ws_),re.I)
def pick_rx(u,term,why):
    for ph in re.findall(r'<<(.+?)>>',why):
        for part in re.split(r'\s*(?:\.\.\.|…|/|--)\s*',ph):
            rx=phrase_rx(part)
            if rx and rx.search(plain(u['text'])): return rx
    base=re.compile(PATX.get(term,P.get(pkey(term),r'$^')),re.I)
    if base.search(plain(u['text'])): return base
    FB.append((term,u['work'],u['ref'])); return base
FB=[]
NAL='Seneca (nine dialogues), Tertullian (Apologeticum, De Spectaculis) and Sidonius (Epistulae VIII-IX) - no occurrence in the files supplied'
NAPER='Not applicable: no text (files cover c. AD 40 to 489)'
new=OrderedDict(); missing=[]; cited=Counter()
for term,base,out,why,refs in R:
    check(why)
    why_clean=re.sub(r'<<(.+?)>>',r'\1',why)
    authors=[];passages=[];pers=[]
    for ref in refs:
        work,rr=ref[0],ref[1]; ids=IDX.get((work,rr))
        if not ids: missing.append(ref); continue
        i=ids[0]; u=U[i]; rx=pick_rx(u,term,why)
        a,p=author_for(u); authors.append(a); pers.append(p); passages.append(passage(i,rx)); cited[term]+=1
    if not refs:
        authors=[NAL]; pers=[NAPER]
        passages=[f"No attestation. Pattern searched: {SEARCH.get(term,'')} across all {len(U):,} sections and lines of the files."]
    new.setdefault(term,[]).append([term,BASEMAP.get(term,base),out,why_clean,'\n'.join(authors),'\n\n'.join(passages),'\n'.join(pers)])
print('rows',len(R),'missing refs',missing,'bad phrases',len(bad),'phrases',nph)
if bad or missing: sys.exit(1)
terms_in_master=[]
for r in range(3,last_old+1):
    t=ws.cell(r,1).value
    if t not in terms_in_master: terms_in_master.append(t)
assert set(new)==set(terms_in_master)            # every one of the 51 terms must have at least one row
old=[([ws.cell(r,c).value for c in range(1,8)], ws.row_dimensions[r].height) for r in range(3,last_old+1)]
cnt={}
for r in range(4,cov.max_row+1):
    t=cov.cell(r,1).value
    if t in terms_in_master: cnt[t]=sum(int(cov.cell(r,c).value) for c in range(6,21))   # rows already present per term
out=[]
for t in terms_in_master:                        # insertion: new rows go after the term's existing rows of earlier batches
    grp=[x for x in old if x[0][0]==t]; k=cnt[t]; assert 0<=k<=len(grp)
    out+=grp[:k]
    for v in new[t]: out.append((v,None))
    out+=grp[k:]
assert len(out)==len(old)+len(R)
# ... rewrite rows 3..N with Arial 10, wrap, thin grey borders, row heights from text length; extend Coverage column
# 21 with per-term row counts; create tab 'Cov - Seneca Tert. Sidonius'; append Notes rows; wb.save(MASTER)
