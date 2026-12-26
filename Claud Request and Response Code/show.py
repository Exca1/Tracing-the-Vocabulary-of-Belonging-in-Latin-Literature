import json,sys,re
H=json.load(open('hits.json'))
for k in sys.argv[1:]:
    print('=====',k,len(H[k]))
    for l in H[k]:
        print(f"{l['play']} {l['act']}.{l['scene']} l.{l['n']}: {l['text']}")
