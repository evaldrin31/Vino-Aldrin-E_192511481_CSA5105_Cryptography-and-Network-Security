# Vino Aldrin E, 192511481
import re,time,itertools
from collections import Counter
from ciphers import *; from attacks import *
import attacks
note=re.sub('[^A-Z]','',open('data/note.txt').read()); L=LETTERS; KT=keyword_table('PHARMACY')
C={'Caesar':caesar_enc(note,3,L),'Mono':mono_enc(note,KT,L),'Vigenere':vig_enc(note,'MEDICS',L),'Hill':hill_enc(note,'HOSPITALS',L),'Columnar':col_enc(note,'TRIAGE',L)}
ok=lambda q:round(100*sum(a==b for a,b in zip(q,note))/len(note),1)
print('IC',{k:round(ic(v),4) for k,v in C.items()})
import subprocess
def hillrow(c): r=subprocess.run(['./hillrow','40'],input=c,capture_output=True,text=True).stdout.split('\n'); return r
for name,c in C.items():
    t=time.time(); a=crack_caesar(c); b=crack_mono(c,3); v=crack_vigenere(c); d=crack_columnar(c); h=hillrow(c)
    print(f'{name:<9} brute25 {ok(a[1]):5} | frequency {ok(b[1]):5} | kasiski/IC {ok(v[1]):5} ({v[0]}) | digram {ok(d[1]):5} ({d[0]}) | hill rows {ok(h[2]):5} {h[0]} {h[1]}  {time.time()-t:.1f}s')
print(note[:27]); B=[note[i:i+3] for i in range(0,24,3)]
for k in range(3,9):
    g=[x for x in itertools.combinations(B[:k],3) if gcd(det([nums(y,L) for y in x])%26,26)==1]; print(k*3,'known letters:',g[:3])
