# Vino Aldrin E, 192511481
# CSA5105 Assignment 1, Task 9: the ciphers
from math import gcd,isqrt
LETTERS='ABCDEFGHIJKLMNOPQRSTUVWXYZ'
RECORD=LETTERS+'0123456789 .,:-/()%+#'   # 47 symbols for real records, # only fills the last block
def nums(s,al):
    pos={x:i for i,x in enumerate(al)}
    for x in s:
        if x not in pos: raise ValueError(f'{x!r} is not in the alphabet, nothing was encrypted')
    return [pos[x] for x in s]
def check(s,al):   # called before every encryption: refuse, never delete a symbol
    if al==RECORD and '#' in s: raise ValueError("'#' is reserved for filling")
    nums(s,al)
def fill(s,n,al): return s+('#' if al==RECORD else 'X')*(-len(s)%n)
def unfill(s,al): return s.rstrip('#') if al==RECORD else s
def shift(s,ks,al):
    n,m=len(al),len(ks)
    if m==0: raise ValueError('the key is empty')
    return ''.join([al[(x+ks[i%m])%n] for i,x in enumerate(nums(s,al))])
# caesar, key = a number
def caesar_enc(s,k,al=RECORD): check(s,al); return shift(s,[k],al)
def caesar_dec(s,k,al=RECORD): return shift(s,[-k],al)
# monoalphabetic, key = the whole alphabet in another order
def keyword_table(word,al=LETTERS): return ''.join(dict.fromkeys(word+al))
def mono_enc(s,t,al=RECORD):
    check(s,al)
    if sorted(t)!=sorted(al): raise ValueError('the table must contain every symbol exactly once')
    return ''.join([t[x] for x in nums(s,al)])
def mono_dec(s,t,al=RECORD): return ''.join([al[x] for x in nums(s,t)])
# vigenere, key = a word
def vig_enc(s,word,al=RECORD): check(s,al); return shift(s,nums(word,al),al)
def vig_dec(s,word,al=RECORD): return shift(s,[-x for x in nums(word,al)],al)
# hill, key = a word of 4 or 9 symbols written into the matrix row by row
def det(m):
    if len(m)==1: return m[0][0]
    return sum((-1)**j*m[0][j]*det([r[:j]+r[j+1:] for r in m[1:]]) for j in range(len(m)))
def inverse(m,n):
    d=det(m)%n; r=range(len(m))
    if gcd(d,n)!=1: raise ValueError(f'det K = {d} has no inverse mod {n}, choose another key')
    d=pow(d,-1,n)
    return [[d*(-1)**(i+j)*det([[m[a][b] for b in r if b!=i] for a in r if a!=j])%n for j in r] for i in r]
def matrix(word,al):
    n=isqrt(len(word))
    if n<2 or n*n!=len(word): raise ValueError('a Hill key needs 4 or 9 symbols')
    return [nums(word[i*n:i*n+n],al) for i in range(n)]
def times(k,s,al):
    v,n,N=nums(s,al),len(k),len(al); out=[]
    if len(v)%n: raise ValueError(f'the length must be a multiple of {n}')
    for i in range(0,len(v),n):
        p=v[i:i+n]
        for row in k: out.append(al[sum([a*b for a,b in zip(row,p)])%N])
    return ''.join(out)
def hill_enc(s,word,al=RECORD):
    check(s,al); k=matrix(word,al); inverse(k,len(al))   # a key without inverse is refused here
    return times(k,fill(s,len(k),al),al)
def hill_dec(s,word,al=RECORD): return unfill(times(inverse(matrix(word,al),len(al)),s,al),al)
# columnar transposition, key = a word, columns are read in alphabetical order
def order(word): return sorted(range(len(word)),key=lambda j:(word[j],j))
def mix(s,word): return ''.join([s[j::len(word)] for j in order(word)])
def unmix(s,word):
    n=len(word); r=len(s)//n; cols=['']*n
    if len(s)%n: raise ValueError(f'the length must be a multiple of {n}')
    for i,j in enumerate(order(word)): cols[j]=s[i*r:i*r+r]
    return ''.join(map(''.join,zip(*cols)))
def col_enc(s,word,al=RECORD): check(s,al); return mix(fill(s,len(word),al),word)
def col_dec(s,word,al=RECORD): return unfill(unmix(s,word),al)
# two layers: vigenere, then columnar. the filling is added once, before the first cipher
def two_enc(s,k1,k2): check(s,RECORD); return mix(shift(fill(s,len(k2),RECORD),nums(k1,RECORD),RECORD),k2)
def two_dec(s,k1,k2): return unfill(shift(unmix(s,k2),[-x for x in nums(k1,RECORD)],RECORD),RECORD)
