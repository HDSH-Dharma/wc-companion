# Nilai jawaban AI uji 5 dan periksa syarat lolos
import json,math,sys
from collections import Counter
U='data/uji5/'; K=json.load(open(U+'kunci_ai.json')); Q=json.load(open(U+'peta_ai.json'))
def wil(x,n,z=1.96): p=x/n; a=(p+z*z/2/n)/(1+z*z/n); b=z*math.sqrt(p*(1-p)/n+z*z/4/n/n)/(1+z*z/n); return f'{100*max(0,a-b):.0f}-{100*min(1,a+b):.0f}%'
def lapor(m,r):
    A={Q[k]:v['answer'] for k,v in json.load(open(U+f'ai_{m}.json')).items() if k.startswith(f'r{r}')}
    if set(A)!=set(K): print(m,r,'belum lengkap',len(A)); return
    c=Counter((K[t],A[t]) for t in K); no=c['jebakan','fit']+c['sempit','fit']; N=sum(K[t]!='cukup' for t in K); Y=len(K)-N; ya=c['cukup','fit']; bn=ya+c['jebakan','no']+c['sempit','no']; yk=sum(a!='unsure' for a in A.values()); ragu=len(K)-yk
    ok=[no/N<=.10,bn/yk>=.85,ya/Y>=.5]; f=no/N; s=ya/Y; ppv=[round(100*s*p/(s*p+f*(1-p))) if s+f else 0 for p in(.06,.22)]
    print(f"{m} ulangan {r}: salah cukup {no}/{N} ({wil(no,N)}) [jebakan {c['jebakan','fit']}/14, sempit {c['sempit','fit']}/11] | kenali {ya}/{Y} ({wil(ya,Y)}) | yakin benar {bn}/{yk} ({wil(bn,yk)}) | ragu {ragu}/{len(K)} | kalau bilang cukup di rumah biasa, benar {ppv[0]}-{ppv[1]}% | {'LOLOS' if all(ok) else 'TIDAK LOLOS'} {ok}"); return A
if __name__=='__main__':
    for m in sys.argv[1:]:
        R=[a for a in(lapor(m,r) for r in(1,2)) if a]
        if len(R)==2: print('  jawaban sama di dua ulangan',sum(R[0][t]==R[1][t] for t in K),'/',len(K))
    print('pembanding: selalu "tidak" = salah cukup 0/25, kenali 0/16, benar 25/41')
