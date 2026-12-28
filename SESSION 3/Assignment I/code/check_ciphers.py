# Vino Aldrin E, 192511481
# CSA5105 Assignment I, Task 4 and 5: checks the worked results of the report
import math
A='ABCDEFGHIJKLMNOPQRSTUVWXYZ'
def num(s): return [A.index(x) for x in s]
def let(v): return ''.join(A[x%26] for x in v)
# scheme 1, monoalphabetic: keyword first, then the letters that are left
table=''.join(dict.fromkeys('PHARMACY'+A))
def mono(s): return ''.join(table[A.index(x)] for x in s)
def mono_back(s): return ''.join(A[table.index(x)] for x in s)
# scheme 2, vigenere: sign is 1 to encrypt, -1 to decrypt
def vig(s,sign=1,key='MEDICS'): return let([a+sign*b for a,b in zip(num(s),num(key*len(s)))])
# scheme 3, hill: C = K x P mod 26
K=[num('HOS'),num('PIT'),num('ALS')]
def cof(m,i,j):
    a,b,c,d=(i+1)%3,(i+2)%3,(j+1)%3,(j+2)%3
    return m[a][c]*m[b][d]-m[a][d]*m[b][c]
def det(m): return sum(m[0][j]*cof(m,0,j) for j in range(3))
def inverse(m):
    d=pow(det(m)%26,-1,26)   # stops with an error if gcd(det K, 26) is not 1
    return [[d*cof(m,j,i)%26 for j in range(3)] for i in range(3)]
def hill(s,k=K):
    s+='X'*(-len(s)%3)
    out=''
    for i in range(0,len(s),3):
        p=num(s[i:i+3])
        out+=let([sum(k[r][c]*p[c] for c in range(3)) for r in range(3)])
    return out
# scheme 4, columnar: letter i goes to place rows*rank(column)+row
def places(size,key='TRIAGE'):
    n=len(key); rows=size//n; rank=[sorted(key).index(x) for x in key]
    return [rows*rank[i%n]+i//n for i in range(size)]
def columnar(s):
    s+='X'*(-len(s)%6)
    out=['']*len(s)
    for x,p in zip(s,places(len(s))): out[p]=x
    return ''.join(out)
def columnar_back(s): return ''.join(s[p] for p in places(len(s)))
# number of n x n matrices that have an inverse mod 26
def keys(n): return math.prod(2**n-2**i for i in range(n))*math.prod(13**n-13**i for i in range(n))
if __name__=='__main__':
    M='DIAGNOSISTYPETWODIABETES'
    KI=inverse(K)
    c1,c2,c3,c4=mono(M),vig(M),hill(M),columnar(M)
    for name,c,d in (('Monoalphabetic',c1,mono_back(c1)),('Vigenere',c2,vig(c2,-1)),('Hill 3x3',c3,hill(c3,KI)),('Columnar',c4,columnar_back(c4))):
        print(f'{name:<15}{c}  decrypts back: {d==M}')
    print('det K =',det(K),'=',det(K)%26,'(mod 26)   gcd =',math.gcd(det(K)%26,26),'  K inverse =',KI)
    print('K x K inverse mod 26 =',[[sum(K[i][k]*KI[k][j] for k in range(3))%26 for j in range(3)] for i in range(3)])
    found=sum(math.gcd(a*d-b*c,26)==1 for a in range(26) for b in range(26) for c in range(26) for d in range(26))
    print(f'2x2 keys: formula {keys(2):,}   counted by testing all {26**4:,} matrices {found:,}')
    print(f'3x3 keys: {keys(3):,}   26! = {math.factorial(26):,}   26^6 = {26**6:,}   6! = {math.factorial(6)}')
