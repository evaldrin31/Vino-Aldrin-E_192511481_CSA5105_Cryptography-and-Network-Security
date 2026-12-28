# Vino Aldrin E, 192511481
# CSA5105 Assignment 1, Task 7: substitution followed by transposition, tested against its parts
import itertools,math,random,sys,time
import numpy as np
from ciphers import *
import attacks as at
def two(m,k1,k2): return col_enc(vig_enc(fill(m,len(k2),LETTERS),k1,LETTERS),k2,LETTERS)
def undo(v,n,o): return v.reshape(n,-1)[np.argsort(o)].T.ravel()   # o = columns in the order in which they were read
def right(a,b): return sum(x==y for x,y in zip(a,b))/len(b)
def break_mono_col(c,most=7):   # pairs repeat more often when the columns are in the right order, whatever the letters are called
    v=np.array(nums(c,LETTERS)); best=[]
    for n in range(2,most+1):
        if len(v)%n: continue
        for o in itertools.permutations(range(n)):
            u=undo(v,n,o); h=np.bincount(u[:-1]*26+u[1:],minlength=676); best.append(((h*(h-1)).sum(),n,o))
    best.sort(reverse=True); res=[]
    for _,n,o in best[:3]:
        t=''.join(LETTERS[x] for x in undo(v,n,o)); p=at.crack_mono(t,runs=4)[1]; res.append((at.english(nums(p,LETTERS)),p))
    return max(res)[1]
def break_vig_col(c,most=7,longest=12,keep=150):   # try every column order, the right one brings back the repeating key
    v=np.array(nums(c,LETTERS)); L=len(v); cand=[]
    for n in range(2,most+1):
        if L%n: continue
        P=np.array(list(itertools.permutations(range(n)))); inv=np.argsort(P,axis=1)
        U=v.reshape(n,-1)[inv].transpose(0,2,1).reshape(len(P),L)
        for m in range(1,longest+1):
            g=np.arange(L)%m; idx=(np.arange(len(P))[:,None]*m+g)*26+U
            h=np.bincount(idx.ravel(),minlength=len(P)*m*26).reshape(len(P),m,26); s=np.bincount(g)
            ic=((h*(h-1)).sum(2)/(s*(s-1))).mean(1); sd=math.sqrt(2*.0385/((L/m)*(L/m-1))/m)
            for i in np.argsort(-ic)[:keep]: cand.append(((ic[i]-.0385)/sd,n,m,tuple(P[i])))
    cand.sort(reverse=True); best=(-1e9,'')
    for _,n,m,o in cand[:keep]:
        t=''.join(LETTERS[x] for x in undo(v,n,o)); w=at.column_key(t,m); p=vig_dec(t,w,LETTERS); s=at.english(nums(p,LETTERS))
        if s>best[0]: best=(s,p,w,n)
    return best[1]
def break_equal(c,n):   # both keys have the same length: every column is one Caesar cipher
    r=len(c)//n; pieces=[c[i*r:i*r+r] for i in range(n)]; p=''.join(caesar_dec(x,LETTERS.index(at.column_key(x,1)),LETTERS) for x in pieces)
    return at.crack_columnar(p,n)[1]
if __name__=='__main__':
    note=''.join(x for x in open('data/note.txt').read() if x in LETTERS); T=keyword_table('PHARMACY'); X=note[:420]
    V={'plain text':X,'monoalphabetic':mono_enc(X,T,LETTERS),'Vigenere':vig_enc(X,'MEDICS',LETTERS)}
    V['mono + columnar']=col_enc(V['monoalphabetic'],'THERAPY',LETTERS); V['columnar']=col_enc(X,'THERAPY',LETTERS); V['Vigenere + columnar']=col_enc(V['Vigenere'],'THERAPY',LETTERS)
    print('420 letters, keys PHARMACY, MEDICS and THERAPY'); print(f'{"":<22}{"IC":>7}{"IC every 6th":>14}   attack for one layer: brute  frequency  Kasiski  rows  digrams')
    for k,c in V.items():
        a=[at.crack_caesar(c)[1],at.crack_mono(c,runs=3)[1],at.crack_vigenere(c)[1],at.crack_hill_rows(c)[1],at.crack_columnar(c)[1]]
        print(f'{k:<22}{at.ic(c):7.4f}{sum(at.ic(c[i::6]) for i in range(6))/6:14.4f}'+' '*27+''.join(f'{right(x,X):9.1%}' for x in a))
    print('letter E goes to',{k:len({y for x,y in zip(X,c) if x=="E"}) for k,c in V.items() if 'col' not in k})
    t=time.time(); print('\nboth layers attacked together\n   mono + columnar     ',f'{right(break_mono_col(V["mono + columnar"]),X):.1%}  {time.time()-t:.1f} s')
    t=time.time(); print('   Vigenere + columnar ',f'{right(break_vig_col(V["Vigenere + columnar"]),X):.1%}  {time.time()-t:.1f} s')
    e=two(X,'MEDICS','TRIAGE'); t=time.time(); print('   key lengths 6 and 6 ',f'{right(break_equal(e,6),X):.1%}  {time.time()-t:.2f} s   IC of the six pieces: {sum(at.ic(e[i*70:i*70+70]) for i in range(6))/6:.4f}')
    if 'fast' in sys.argv: sys.exit()
    text=''.join(x for x in open('data/plain_100000.txt').read() if x in LETTERS); r=random.Random(7); w=lambda n:''.join(r.choice(LETTERS) for _ in range(n)); o=lambda n:''.join(r.sample(LETTERS,n)); N=20
    print('\nsuccess rate (at least 90% of the letters right),',N,'random texts and keys for each number'); size=[70,140,210,280,420,560,840,1400]
    print('letters'.ljust(34)+''.join(f'{n:>6}' for n in size))
    for name,enc,atk in (('Vigenere 6',lambda m:vig_enc(m,w(6),LETTERS),lambda c:at.crack_vigenere(c)[1]),('columnar 7',lambda m:col_enc(m,o(7),LETTERS),lambda c:at.crack_columnar(c,7)[1]),('mono + columnar 7',lambda m:col_enc(mono_enc(m,o(26),LETTERS),o(7),LETTERS),break_mono_col),('Vigenere 6 + columnar 7',lambda m:two(m,w(6),o(7)),break_vig_col),('Vigenere 11 + columnar 7',lambda m:two(m,w(11),o(7)),break_vig_col)):
        line=[]
        for n in size:
            k=0
            for _ in range(N): i=r.randrange(len(text)-n); m=text[i:i+n]; k+=right(atk(enc(m)),m)>=.9
            line.append(100*k//N)
        print(name.ljust(34)+''.join(f'{x:>6}' for x in line),flush=True)
