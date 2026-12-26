#!/usr/bin/env python3
"""Reconstruction of the concordance step: one regex per term, run over the *normalised* text of every unit
(lower-case, accents stripped, j->i, v->u, punctuation removed), so every pattern is written with u, i.
Output: hits.json {term: [unit indices]}; table of hits per term per work."""
import json, re, sys, collections
P = {
 'peregrinus': r'\bperegr\w*|\bperegrin\w*',
 'alienus': r'\balien\w*',
 'hostis': r'\bhost(?:is|es|ibus|ium|em|e)\b|\bhostil\w*|\bhostic\w*',
 'hospes / hospita': r'\bhosp(?:es|itis|ite|item|itum|ites|itibus|itio|itium|ita|itae|itam|itibus)\b|\bhospit\w*',
 'advena': r'\baduena\w*',
 'barbarus': r'\bbarbar\w*',
 'Graecus / Graeculus': r'\bgrae[ck]\w*|\bgrai\w*',
 'Poenus / Punicus': r'\bpoen(?:us|i|os|is|o|um|orum)\b|\bpunic\w*',
 'Syrus / Syriacus': r'\bsyr(?:us|i|ia|iae|iam|um|os|ac\w*)\b|\bsyri\w*',
 'Gallus': r'\bgall\w*',
 'Germanus': r'\bgerman\w*',
 'Iudaeus': r'\biudae\w*|\biudaic\w*|\bhebrae\w*',
 'provincialis': r'\bprouincial\w*',
 'civis': r'\bciu(?:is|es|ibus|ium|em|e|itas|itat\w*|ita\w*)\b|\bciuic\w*',
 'socius': r'\bsoci(?:us|i|o|um|e|os|is|orum|a|ae|am|as)\b|\bsocia[mtvr]\w*',
 'plebs / plebeius': r'\bpleb\w*',
 'populus': r'\bpopul\w*',
 'vulgus': r'\bu[uo]lg\w*',
 'servus / ancilla': r'\bseru(?:us|i|o|um|e|os|is|orum|ulus|ulum|ulo)\b|\bancill\w*|\bseru(?:u|o)l\w*',
 'libertus / libertinus': r'\bliberti\w*|\blibertus\b|\bliberto\w*|\blibertum\b|\bliberte\b',
 'ingenuus': r'\bingenu\w*',
 'novus homo': r'\bnou(?:us|i|o|um|os) (?:homo|homin\w*)\b|\b(?:homo|homin\w*) nou(?:us|i|o|um|os)\b',
 'optimates / populares': r'\boptimat\w*|\bpopulares\b',
 'tyrannus': r'\btyrann\w*',
 'rex': r'\breg(?:is|i|em|e|es|um|ibus)\b|\brex\b',
 'princeps': r'\bprincip(?:s|is|i|em|e|es|um|ibus)\b|\bprinceps\b',
 'dominus': r'\bdomin(?:us|i|o|um|e|os|is|orum|ibus|a|ae|am)\b',
 'erus / herus (comparison)': r'\bh?er(?:us|i|o|um|e)\b|\bh?eril\w*',
 'christianus': r'\bchrist\w*|\bchrest\w*',
 'paganus': r'\bpagan\w*|\bpagus\b|\bpagi\b',
 'gentilis': r'\bgentil\w*',
 'superstitio': r'\bsuperstit\w*|\bsuperstes\b',
 'religio': r'\brel+ig\w*',
 'impius / pius': r'\b(?:in|im)?pi(?:us|a|um|i|ae|o|e|os|is|orum|ae|ssim\w*)\b|\b(?:in|im)?pietat\w*|\b(?:in|im)?pie\b',
 'haereticus': r'\b(?:haeret|heret|haeres|heres)i\w*|\bhereses\b|\bhaereses\b',
 'sacrilegus': r'\bsacrileg\w*',
 'mulier': r'\bmulier\w*',
 'femina': r'\bfemin\w*|\bfemin\w*',
 'virago': r'\bvirag\w*|\buirag\w*',
 'matrona': r'\bmatron\w*',
 'meretrix': r'\bmeretri\w*',
 'virgo': r'\buirg\w*',
 'virtus': r'\buirtu\w*|\buirtut\w*',
 'libertas': r'\bliberta\w*',
 'servitus': r'\bseruit\w*',
 'luxuria': r'\bluxu\w*',
 'mollities': r'\bmoll\w*',
 'avaritia': r'\bauar\w*',
 'superbia': r'\bsuperb\w*',
 'clementia': r'\bclem\w*',
 'fides': r'\bfid(?:es|ei|em|e|elis|elit\w*|elem|eli\w*)\b|\bperfid\w*|\binfid\w*|\bfidu\w*|\bfide\b',
}
if __name__ == '__main__':
    U = json.load(open(sys.argv[1])); H = {}
    for t, p in P.items():
        rx = re.compile(p)
        H[t] = [i for i, u in enumerate(U) if rx.search(u['norm'])]
    json.dump(H, open(sys.argv[2], 'w'))
    works = list(dict.fromkeys(u['work'] for u in U))
    for t in P:
        c = collections.Counter(U[i]['work'] for i in H[t])
        print(f"{t:28s}{len(H[t]):5d}  " + ' '.join(f"{c[w]}" for w in works))
