# Vino Aldrin E, 192511481
# CSA5105 Assignment 1, Task 6: does a longer key help? 90 % success length for longer keys
import itertools,random,re
import numpy as np
from multiprocessing import Pool
from ciphers import *; from attacks import *
from task6 import long,right,L
Qd=np.array(quad,dtype=np.float32); LG=np.array(LOG)
R4=np.array(list(itertools.product(range(26),repeat=4)),dtype=np.int16)
R4=R4[((R4%2).any(1))&((R4%13).any(1))]   # rows that can belong to an invertible 4x4 matrix
def hill4(c):
    v=np.array(nums(c,L),dtype=np.int16).reshape(-1,4); s=np.zeros(len(R4))
    for b in v: s+=LG[(R4@b)%26]
    top=R4[np.argsort(-s)[:10]]; best=(-1e9,None)
    for o in itertools.permutations(range(10),4):
        q=((v@top[list(o)].T)%26).reshape(-1).astype(np.int64); t=Qd[q[:-3]*17576+q[1:-2]*676+q[2:-1]*26+q[3:]].sum()
        if t>best[0] and gcd(det(top[list(o)].tolist())%26,26)==1: best=(t,q)
    return ''.join(L[x] for x in best[1]) if best[1] is not None else c
def trial(a):
    kind,m,n,i=a; r=random.Random(f'{a}'); at=r.randrange(len(long)-n); p=long[at:at+n]
    if kind=='vig': return right(crack_vigenere(vig_enc(p,''.join(r.choice(L) for _ in range(m)),L))[1],p)>=0.9
    if kind=='col': return right(crack_columnar(col_enc(p,''.join(r.sample('ABCDEFGH',8)),L))[1],p)>=0.9
    while True:
        w=''.join(r.choice(L) for _ in range(16))
        if gcd(det(matrix(w,L))%26,26)==1: return right(hill4(hill_enc(p,w,L)),p)>=0.9
if __name__=='__main__':
    print('possible rows 4x4',len(R4))
    with Pool(2) as pool:
        for kind,m,sizes in (('vig',12,(240,288,336,384,432,480,600)),('vig',20,(432,600,720,800,1000,1200)),('col',8,(48,72,96,120,144,192)),('hill',4,(96,120,144,192,240,288))):
            print(kind,m,[(n,sum(pool.map(trial,[(kind,m,n,i) for i in range(40)]))*100/40) for n in sizes],flush=True)
