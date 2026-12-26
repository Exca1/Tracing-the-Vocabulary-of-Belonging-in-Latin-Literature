exp={'peregrinus':24,'alienus':104,'hostis':61,'hospes / hospita':12,'advena':1,'barbarus':17,'Graecus / Graeculus':27,'Poenus / Punicus':7,'Syrus / Syriacus':5,'Gallus':12,'Germanus':13,'Iudaeus':24,'provincialis':1,'civis':71,'socius':7,'plebs / plebeius':11,'populus':72,'vulgus':32,'servus / ancilla':44,'libertus / libertinus':3,'ingenuus':4,'novus homo':0,'optimates / populares':0,'tyrannus':17,'rex':52,'princeps':32,'dominus':63,'erus / herus (comparison)':0,'christianus':139,'paganus':1,'gentilis':2,'superstitio':19,'religio':51,'impius / pius':66,'haereticus':2,'sacrilegus':15,'mulier':10,'femina':34,'virago':0,'matrona':3,'meretrix':3,'virgo':10,'virtus':138,'libertas':43,'servitus':22,'luxuria':34,'mollities':17,'avaritia':20,'superbia':33,'clementia':11,'fides':96}
import json
H=json.load(open('hits.json')); ok=0
for t,e in exp.items():
    g=len(H[t]); ok+=g==e
    if g!=e: print('DIFF',t,'recorded',e,'reconstructed',g)
print('exact matches',ok,'of',len(exp))
