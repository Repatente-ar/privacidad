import json,re,time,unicodedata
from wordfreq import top_n_list, zipf_frequency
from spylls.hunspell import Dictionary
H=Dictionary.from_files('node_modules/dictionary-es/index')
fold=lambda s:''.join(c for c in unicodedata.normalize('NFD',s.lower().replace('ñ','#')) if unicodedata.category(c)!='Mn').replace('#','ñ').upper()
A=set(fold(w) for w in json.load(open('node_modules/an-array-of-spanish-words/index.json')) if re.fullmatch(r'[a-zñáéíóúü]+',w))
common={};disp={};valid=set();t=time.time();n=0
for w in top_n_list('es',600000):
    if not re.fullmatch(r'[a-zñáéíóúü]{4,22}',w): continue
    z=zipf_frequency(w,'es')
    if z<1.2: break
    f=fold(w)
    n+=1
    try:
        if H.lookup(w): ok=True
        elif H.lookup(w[0].upper()+w[1:]): ok=False
        else: ok = f in A
    except Exception: ok = f in A
    if not ok: continue
    valid.add(f)
    if z>=3.0 and f not in common: common[f]=z; disp[f]=w.upper()
from blocklist_es import bloqueadas
_B=bloqueadas()
common={k:v for k,v in common.items() if k not in _B}; valid={w for w in valid if w not in _B}
json.dump(sorted(_B),open('blocked.json','w'),separators=(',',':'))
print('hunspell checks',n,'secs',round(time.time()-t),'valid',len(valid),'common',len(common))
json.dump({'common':[disp[w] for w in sorted(common,key=lambda w:-common[w])],'valid':sorted(valid-set(common))},open('words.json','w'),separators=(',',':'))
import os;print(os.path.getsize('words.json'))
