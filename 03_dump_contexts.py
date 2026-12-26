# VERBATIM (as run in batch 16, paths parameterised). Prints, for every term, either all hits (<=14) or an
# evenly spaced sample (about 16, spread across works) with ~90 characters before and ~150 after the match,
# to text files that the model then READ. This is the point at which the model's reading becomes selective.
import json,re,collections,sys
U=json.load(open('units16.json'));H=json.load(open('hits16.json')); P=json.load(open('P13.json'))
def short(u,key):
    t=u['text']
    m=re.search(P.get(key,'xxxx'),u['norm'],re.I); i=m.start() if m else 0
    return t[max(0,i-90):i+150] if len(t)>240 else t
def sample(ids,cap):
    by=collections.OrderedDict()
    for i in ids: by.setdefault(U[i]['work'],[]).append(i)
    per=max(1,cap//len(by)); out=[]
    for ws,l in by.items():
        if len(l)<=per: out+=l
        else:
            step=len(l)/per; out+=[l[int(k*step)] for k in range(per)]
    return sorted(out)
terms=[k for k in H]
for fn,ts in (('d1.txt',terms[:17]),('d2.txt',terms[17:34]),('d3.txt',terms[34:])):
    out=open(fn,'w')
    for k in ts:
        ids=H[k]; s=ids if len(ids)<=14 else sample(ids,16)
        out.write('\n=== %s (%d, shown %d) ===\n'%(k,len(ids),len(s)))
        for i in s:
            u=U[i]; out.write('[%s %s] %s\n'%(u['work'][:12],u['ref'],short(u,k)))
