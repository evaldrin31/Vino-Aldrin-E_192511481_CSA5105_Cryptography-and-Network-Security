# Vino Aldrin E, 192511481
# CSA5105 Assignment I, Task 6: attacks on the four schemes, all numbers of the report
import itertools,json,random,re,sys
from multiprocessing import Pool
from ciphers import *; from attacks import *
L=LETTERS; note=re.sub('[^A-Z]','',open('data/note.txt').read()); long=re.sub('[^A-Z]','',open('data/plain_100000.txt').read())
def right(q,p): return sum(a==b for a,b in zip(q,p))/len(p)
KEYS=dict(Caesar=3,Monoalphabetic=keyword_table('PHARMACY'),Vigenere='MEDICS',Hill='HOSPITALS',Columnar='TRIAGE')
ENC=dict(Caesar=caesar_enc,Monoalphabetic=mono_enc,Vigenere=vig_enc,Hill=hill_enc,Columnar=col_enc)
TOOL={'brute force, 25 shifts':lambda c:crack_caesar(c)[1],'letter frequency':lambda c:crack_mono(c)[1],'Kasiski and IC':lambda c:crack_vigenere(c)[1],'row by row':lambda c:crack_hill_rows(c)[1],'digrams, all orders':lambda c:crack_columnar(c)[1]}
OWN=dict(Caesar='brute force, 25 shifts',Monoalphabetic='letter frequency',Vigenere='Kasiski and IC',Hill='row by row',Columnar='digrams, all orders')
def new_key(s,r):
    if s=='Caesar': return r.randint(1,25)
    if s=='Monoalphabetic': return ''.join(r.sample(L,26))
    if s=='Vigenere': return ''.join(r.choice(L) for _ in range(6))
    if s=='Columnar': return ''.join(r.sample('ABCDEF',6))
    while True:
        w=''.join(r.choice(L) for _ in range(9))
        if gcd(det(matrix(w,L))%26,26)==1: return w
SIZES=[6,12,18,24,36,48,72,96,120,144,192,240,288,336,432,600]
def trial(a):   # one random text and one random key: is at least 90 % of the text readable afterwards?
    s,n,i=a; r=random.Random(f'{s}{n}{i}'); at=r.randrange(len(long)-n); p=long[at:at+n]
    return right(TOOL[OWN[s]](ENC[s](p,new_key(s,r),L)),p)>=0.9
def known(s,i):   # how many known letters from the start of a message give the key
    r=random.Random(f'k{s}{i}'); at=r.randrange(len(long)-120); p=long[at:at+120]
    if s=='Hill':
        return next((3*k for k in range(3,40) for x in [p[:3*k]] if any(3*k-3 in t and gcd(det([nums(p[j:j+3],L) for j in t])%26,26)==1 for t in itertools.combinations(range(0,3*k,3),3))),120)
    c=col_enc(p,new_key(s,r),L); orders=[]
    for n in range(2,9):
        if 120%n: continue
        for o in itertools.permutations(range(n)): orders.append((n,o))
    for t in range(1,121):
        if t<=8: orders=[(n,o) for n,o in orders if all(c[o.index(j%n)*(120//n)+j//n]==p[j] for j in range(t))]
        else: orders=[(n,o) for n,o in orders if c[o.index((t-1)%n)*(120//n)+(t-1)//n]==p[t-1]]
        if len({unmix(c,''.join(L[o.index(j)] for j in range(n))) for n,o in orders})==1: return t
if __name__=='__main__':
    C={s:ENC[s](note,KEYS[s],L) for s in ENC}
    print('note',len(note),'IC',{s:round(ic(c),4) for s,c in C.items()})
    print('\nevery tool on every cipher, share of the 432 letters recovered')
    table={t:{s:round(100*right(TOOL[t](C[s]),note),1) for s in ENC} for t in TOOL}
    for t in TOOL: print(f'{t:<24}',*[f'{table[t][s]:6}' for s in ENC])
    if 'fast' in sys.argv: sys.exit()
    with Pool(2) as pool:
        res={}
        for s in ENC:
            res[s]=[sum(pool.map(trial,[(s,n,i) for i in range(40)]))*100/40 for n in SIZES]; print(f'{s:<15}',*[f'{x:5.0f}' for x in res[s]],flush=True)
    kn={s:sorted(known(s,i) for i in range(200)) for s in ('Hill','Columnar')}; print('known letters, median and 90 %:',{s:(v[100],v[180]) for s,v in kn.items()})
    json.dump(dict(table=table,sizes=SIZES,success=res,known={s:(v[100],v[180]) for s,v in kn.items()}),open('task6.json','w'))
