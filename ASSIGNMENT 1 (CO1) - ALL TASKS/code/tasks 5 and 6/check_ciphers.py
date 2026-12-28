# Vino Aldrin E, 192511481
# CSA5105 Assignment 1, Task 4 and 5: checks every worked result in the report
import math
A='ABCDEFGHIJKLMNOPQRSTUVWXYZ'
num=lambda s:[A.index(c) for c in s]
let=lambda v:''.join(A[x%26] for x in v)
M='DIAGNOSISTYPETWODIABETES'
# 1 monoalphabetic: keyword, then the letters that are left
table=''.join(dict.fromkeys('PHARMACY'+A))
c1=''.join(table[A.index(x)] for x in M)
d1=''.join(A[table.index(x)] for x in c1)
# 2 vigenere
def vig(s,key,sign): return let([a+sign*b for a,b in zip(num(s),num(key*len(s)))])
c2=vig(M,'MEDICS',1); d2=vig(c2,'MEDICS',-1)
# 3 hill, C = K x P mod 26
K=[num(r) for r in ('HOS','PIT','ALS')]
def det(m): return sum(m[0][j]*(m[1][(j+1)%3]*m[2][(j+2)%3]-m[1][(j+2)%3]*m[2][(j+1)%3]) for j in range(3))
def inverse(m):
    d=pow(det(m)%26,-1,26)
    return [[d*(m[(j+1)%3][(i+1)%3]*m[(j+2)%3][(i+2)%3]-m[(j+1)%3][(i+2)%3]*m[(j+2)%3][(i+1)%3])%26 for j in range(3)] for i in range(3)]
def hill(s,k): return ''.join(let([sum(k[r][j]*num(s[i:i+3])[j] for j in range(3)) for r in range(3)]) for i in range(0,len(s),3))
KI=inverse(K); c3=hill(M,K); d3=hill(c3,KI)
# 4 columnar: letter i goes to position r*rank(column)+row
n=6; r=len(M)//n; rank=[sorted('TRIAGE').index(x) for x in 'TRIAGE']
pos=[r*rank[i%n]+i//n for i in range(len(M))]; c4=[''] * len(M)
for i,p in enumerate(pos): c4[p]=M[i]
c4=''.join(c4); d4=''.join(c4[p] for p in pos)
for name,c,d in (('Monoalphabetic',c1,d1),('Vigenere',c2,d2),('Hill 3x3',c3,d3),('Columnar',c4,d4)): print(f'{name:<15}{c}  decrypts back: {d==M}')
print('det K =',det(K),'=',det(K)%26,'(mod 26)   gcd =',math.gcd(det(K)%26,26),'  K inverse =',KI)
print('K x K inverse mod 26 =',[[sum(K[i][k]*KI[k][j] for k in range(3))%26 for j in range(3)] for i in range(3)])
found=sum(math.gcd(a*d-b*c,26)==1 for a in range(26) for b in range(26) for c in range(26) for d in range(26))
size=lambda n:math.prod(2**n-2**i for i in range(n))*math.prod(13**n-13**i for i in range(n))
print(f'2x2 keys: formula {size(2):,}   counted by testing all {26**4:,} matrices {found:,}')
print(f'3x3 keys: {size(3):,}   26! = {math.factorial(26):,}   26^6 = {26**6:,}   6! = {math.factorial(6)}')
