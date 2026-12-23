# Bingkai untuk 19 kamar mandi yang sudah dinilai pas, dengan cara pilih yang sama
import sys; sys.path.insert(0,'skrip')
from bingkai5 import *
if __name__=='__main__':
    K=json.load(open(U3+'kunci_berdiri.json')); B={h['tempat']:h for h in map(json.loads,open(U3+'berdiri.jsonl')) if h['ok']}; L=[(t,B[t]['id'],t=='t467326') for t,k in K.items() if k['status'].startswith('pas')]; print(len(L),flush=True)
    with ProcessPoolExecutor(4) as ex, open(U3+'bingkai6.jsonl','w') as w:
        for h in ex.map(cari,L): w.write(json.dumps(h)+'\n'); w.flush(); print(h['tempat'],h['ok'],round(h.get('cm',0)),round(h.get('kloset',0),2),round(h.get('lantai',0),2),round(h.get('gerak',9),2),h.get('galat',''),flush=True)
    print('selesai',flush=True)
