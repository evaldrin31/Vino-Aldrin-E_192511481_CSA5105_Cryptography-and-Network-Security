# Vino Aldrin E, 192511481
# CSA5105 Assignment I, Task 6: the cryptanalysis tools (letters A to Z)
import array,itertools,math,os,random
from collections import Counter
from ciphers import LETTERS as A,nums,det,inverse,caesar_dec,vig_dec,mono_dec,col_dec
quad=array.array('f'); f=os.path.join(os.path.dirname(os.path.abspath(__file__)),'data','quad.bin')
with open(f,'rb') as h: quad.fromfile(h,26**4)   # log10 of how common each four-letter group is
def tables():
    one,two=[0]*26,[0]*676
    for i,q in enumerate(quad): two[i//676]+=10**q
    for i,p in enumerate(two): one[i//26]+=p
    return one,[math.log10(p) for p in two]
ONE,TWO=tables()
def english(v):   # how much a list of numbers looks like English
    return sum([quad[a*17576+b*676+c*26+d] for a,b,c,d in zip(v,v[1:],v[2:],v[3:])])
def ic(s): n=len(s); return sum(v*(v-1) for v in Counter(s).values())/(n*(n-1))
# caesar: try all 25 keys
def crack_caesar(c):
    k=max(range(1,26),key=lambda k:english(nums(caesar_dec(c,k,A),A)))
    return k,caesar_dec(c,k,A)
# monoalphabetic: letter frequency, then swap two key letters while the text improves
def crack_mono(c,runs=6,seed=1):
    v=nums(c,A); rnd=random.Random(seed); tried=0; best=None
    count=Counter(v); start=[0]*26
    for x,y in zip(sorted(range(26),key=lambda x:-count[x]),sorted(range(26),key=lambda x:-ONE[x])): start[x]=y
    for r in range(runs):
        k=start[:]
        for _ in range(8*(r>0)): i,j=rnd.sample(range(26),2); k[i],k[j]=k[j],k[i]
        s=english([k[x] for x in v]); tried+=1; better=True
        while better:
            better=False
            for i in range(26):
                for j in range(i+1,26):
                    k[i],k[j]=k[j],k[i]; t=english([k[x] for x in v]); tried+=1
                    if t>s: s=t; better=True
                    else: k[i],k[j]=k[j],k[i]
        if best is None or s>best[0]+1e-6: best=(s,k[:],tried)
    s,k,when=best
    table=''.join(A[k.index(i)] for i in range(26))
    return table,mono_dec(c,table,A),when
# vigenere: kasiski and index of coincidence give the key length, letter frequency gives each key letter
def kasiski(c):
    last,votes={},Counter()
    for i in range(len(c)-2):
        g=c[i:i+3]
        if g in last:
            for m in range(2,21):
                if (i-last[g])%m==0: votes[m]+=1
        last[g]=i
    return votes
def column_key(c,m):   # letter frequency of every m-th letter gives one key letter each
    word=''
    for i in range(m):
        col=Counter(nums(c[i::m],A))
        word+=A[max(range(26),key=lambda k:sum(n*math.log10(ONE[(x-k)%26]) for x,n in col.items()))]
    return word
def crack_vigenere(c):
    mean={m:sum(ic(c[i::m]) for i in range(m))/m for m in range(1,21) if len(c)//m>1}
    best=(-1e9,'')
    for m in sorted(mean,key=lambda m:-mean[m])[:6]+[1]:   # the six most English-looking lengths
        w=column_key(c,m); s=english(nums(vig_dec(c,w,A),A))
        if s>best[0]+1e-6 or (s>best[0]-1e-6 and len(w)<len(best[1])): best=(s,w)
    w=best[1]; w=next(w[:m] for m in range(1,len(w)+1) if (w[:m]*len(w))[:len(w)]==w)   # MEDICSMEDICS is MEDICS
    return w,vig_dec(c,w,A),kasiski(c),mean
# hill: a known piece of plaintext at the start of the message gives K = C x P^-1
def crack_hill(c,known,al=A,n=3):
    N=len(al); p,q=nums(known,al),nums(c,al)
    blocks=[(p[i:i+n],q[i:i+n]) for i in range(0,len(p)-n+1,n)]
    for pick in itertools.combinations(blocks,n):
        P=[[b[0][r] for b in pick] for r in range(n)]; C=[[b[1][r] for b in pick] for r in range(n)]
        if math.gcd(det(P)%N,N)==1:
            I=inverse(P,N)
            return ''.join(al[sum(C[i][k]*I[k][j] for k in range(n))%N] for i in range(n) for j in range(n)),len(blocks)
    return None,len(blocks)
# hill, ciphertext only: each row of K^-1 gives every third letter by itself, so rows are tested one at a time
LOG=[math.log10(x) for x in ONE]
def crack_hill_rows(c,top=12):
    v=nums(c,A); X,Y,Z=v[::3],v[1::3],v[2::3]; found=[]; tried=0
    for x in range(26):
        for y in range(26):
            part=[x*a+y*b for a,b in zip(X,Y)]
            for z in range(26):
                if math.gcd(math.gcd(x,y),math.gcd(z,26))>1: continue   # cannot be a row of an invertible matrix
                found.append((sum([LOG[(p+z*q)%26] for p,q in zip(part,Z)]),(x,y,z)))
    found.sort(reverse=True); best=(-1e9,)
    for rows in itertools.permutations([r for _,r in found[:top]],3):
        if math.gcd(det([list(r) for r in rows])%26,26)>1: continue
        q=[sum([r[0]*a+r[1]*b+r[2]*d])%26 for a,b,d in zip(X,Y,Z) for r in rows]; tried+=1; s=english(q)
        if s>best[0]: best=(s,rows,q)
    if len(best)<2: return None,c,(len(found),tried)
    return [list(r) for r in best[1]],''.join(A[x] for x in best[2]),(len(found),tried)
# columnar: try every order of 2 to 8 columns, digrams show which columns stand side by side
def crack_columnar(c,most=8):
    v=nums(c,A); best=(-99,)
    for n in range(2,most+1):
        if len(v)%n: continue
        r=len(v)//n; cols=[v[i*r:i*r+r] for i in range(n)]
        side=[[sum([TWO[a*26+b] for a,b in zip(x,y)])/r for y in cols] for x in cols]          # y right of x
        wrap=[[sum([TWO[a*26+b] for a,b in zip(x,y[1:])])/r for y in cols] for x in cols]       # end of a row to the next row
        for o in itertools.permutations(range(n)):
            s=(sum(side[a][b] for a,b in zip(o,o[1:]))+wrap[o[-1]][o[0]])/n
            if s>best[0]+1e-9: best=(s,n,o)
    s,n,o=best; word=''.join(A[x] for x in o)   # any word with this order of letters works
    return word,col_dec(c,word,A)
