# Vino Aldrin E, 192511481
# CSA5105 Assignment 1, design challenge: Hill cipher mod 36 for patient IDs and dosages (A=0 ... Z=25, 0=26 ... 9=35)
from math import gcd
import random
AL='ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789'; N=36
def num(s): return [AL.index(x) for x in s]
def mat(w): v=num(w); return [v[0:3],v[3:6],v[6:9]]
def det(m): return m[0][0]*(m[1][1]*m[2][2]-m[1][2]*m[2][1])-m[0][1]*(m[1][0]*m[2][2]-m[1][2]*m[2][0])+m[0][2]*(m[1][0]*m[2][1]-m[1][1]*m[2][0])
def adj(m):
    c=lambda i,j:m[(i+1)%3][(j+1)%3]*m[(i+2)%3][(j+2)%3]-m[(i+1)%3][(j+2)%3]*m[(i+2)%3][(j+1)%3]
    return [[c(j,i) for j in range(3)] for i in range(3)]
def inverse(m):
    d=det(m)%N
    if gcd(d,N)!=1: raise ValueError(f'det = {d}: gcd({d}, 36) = {gcd(d,N)}, no inverse')
    return [[pow(d,-1,N)*x%N for x in r] for r in adj(m)]
def mul(a,b): return [[sum(a[i][k]*b[k][j] for k in range(3))%N for j in range(len(b[0]))] for i in range(3)]
def code(s,m):   # only letters and digits are encrypted, '-' '.' and spaces keep their place
    v=[x for x in s if x in AL]; v+=['X']*(-len(v)%3); out=''
    for i in range(0,len(v),3): out+=''.join(AL[r[0]] for r in mul(m,[[AL.index(x)] for x in v[i:i+3]]))
    return out
def block(s): v=num(s); return [[v[j*3+i] for j in range(3)] for i in range(3)]   # three blocks as columns
def attack(plain,cipher):   # known plaintext: any three known blocks whose matrix has an inverse
    import itertools
    b=[(num(plain[i:i+3]),num(cipher[i:i+3])) for i in range(0,len(plain)-2,3)]; tried=0
    for t in itertools.combinations(range(len(b)),3):
        P=[[b[j][0][i] for j in t] for i in range(3)]; C=[[b[j][1][i] for j in t] for i in range(3)]; tried+=1
        if gcd(det(P)%N,N)==1: return mul(C,inverse(P)),t,P,C,tried
    return None,None,None,None,tried
if __name__=='__main__':
    KEY='HOSPITAL9'; K=mat(KEY); d=det(K); I=inverse(K)
    print('Hill cipher mod 36 - Vino Aldrin E, 192511481\n\n1. the key',KEY,'=',K)
    print('   det K =',d,'=',d%N,'(mod 36), gcd(%d, 36) ='%(d%N),gcd(d%N,N),'so K has an inverse'); print('   inverse of',d%N,'mod 36:',pow(d%N,-1,N),'because',d%N,'x',pow(d%N,-1,N),'=',d%N*pow(d%N,-1,N),'= 1'); print('   adj K =',adj(K),'\n   K^-1  =',I,'\n   K x K^-1 =',mul(K,I))
    try: inverse(mat('CLINIC25A'))
    except ValueError as e: print('   key CLINIC25A is refused:',e)
    n=(8-1)*(8-2)*(8-4)*8**3; m=(27-1)*(27-3)*(27-9)*27**3; print('   keys: mod 4',n*0+168*2**9,' mod 9',11232*3**9,' together',168*2**9*11232*3**9,'of 36^9 =',36**9,f'({168*2**9*11232*3**9/36**9:.1%})')
    print('\n2. records'); 
    known=['PT-20481','AMOX 500MG','PT-77310','METF 850MG','DOSE 2/DAY','HB 13.5','BP 140/90']
    P=C=''
    for x in known:
        c=code(x,K); p=''.join(y for y in x if y in AL); p+='X'*(-len(p)%3); back=code(c,I); print(f'   {x:<12}{p:<11}{c:<11}back: {back:<11}{"ok" if back==p else "WRONG"}'); P+=p; C+=c
    k,t,p,c,tried=attack(P,C); print('\n3. known-plaintext attack on these records'); print('   blocks used:',[P[3*i:3*i+3] for i in t],'after',tried,'choices, det P =',det(p)%N); print('   P^-1 =',inverse(p),'\n   K = C x P^-1 =',k,'key found:',''.join(AL[x] for r in k for x in r))
    r=random.Random(5); need=[]
    for _ in range(1000):
        while True:
            q=[[r.randrange(N) for _ in range(3)] for _ in range(3)]
            if gcd(det(q)%N,N)==1: break
        recs=''
        while True:
            x=r.choice((f'PT{r.randint(10000,99999)}XX',r.choice(('AMOX','METF','ATOR','CETZ','LOSA','PANT'))+str(r.choice((250,500,850,650,125)))+'MG')); recs+=x
            if attack(recs,code(recs,q))[0] is not None: need.append(len(recs)//9); break
    need.sort(); print('   1000 random keys: records needed, middle value',need[500],', 95% of the keys fall with',need[950])
