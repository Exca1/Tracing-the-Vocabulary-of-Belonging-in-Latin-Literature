import sys, glob, json, re
import xml.etree.ElementTree as ET
NS={'t':'http://www.tei-c.org/ns/1.0'}
T='{http://www.tei-c.org/ns/1.0}'
out=[]
for f in sorted(glob.glob('/mnt/user-data/uploads/phi0119_phi0*_perseus-lat2.xml')):
    tree=ET.parse(f); root=tree.getroot()
    title=root.find('.//t:titleStmt/t:title',NS).text.strip()
    pid=re.search(r'phi(\d+)',f.split('/')[-1].split('_')[1]).group(1)
    body=root.find('.//t:body',NS)
    def walk(el,act=None,scene=None):
        for c in el:
            if c.tag==T+'div':
                st=c.get('subtype'); n=c.get('n')
                if st=='act': walk(c,n,None)
                elif st=='scene': walk(c,act,n)
                else: walk(c,act,scene)
            elif c.tag==T+'l':
                txt=''.join(c.itertext()); txt=re.sub(r'\s+',' ',txt).strip()
                out.append(dict(play=title,pid=pid,act=act,scene=scene,n=c.get('n'),text=txt))
            else:
                walk(c,act,scene)
    walk(body)
json.dump(out,open('lines.json','w'),ensure_ascii=False)
from collections import Counter
c=Counter((o['pid'],o['play']) for o in out)
for k,v in sorted(c.items()): print(k,v)
print(len(out)); print(out[0]); print(out[500])
