# Vino Aldrin E, 192511481
# CSA5105 Assignment 1, Task 12: the insider with hundreds of ciphertexts, against the first and the new design
import itertools,random,re,sys,time
from collections import Counter
import numpy as np
from ciphers import *
from stego import marks
r=random.Random(12); rk=lambda n:''.join(r.choice(RECORD[:-1]) for _ in range(n)); ro=lambda n:''.join(r.sample(LETTERS,n)); HEAD='PATIENT ID PT-'
NOTES=re.findall(r'PATIENT ID .*?(?=PATIENT ID|$)',open('data/plain_100000.txt').read())
def old(m,k): return two_enc(m,*k)   # first design: one key per clinic for months
def attack_old(cs,n=9):   # known header, two messages: the right column order gives the same key letters twice
    P=np.array(list(itertools.permutations(range(n))),dtype=np.int16); pos=np.argsort(P,axis=1); h=np.array(nums(HEAD,RECORD)); K=[]
    for c in cs[:2]:
        v=np.array(nums(c,RECORD)); R=len(v)//n
        K.append((v[np.stack([pos[:,j%n]*R+j//n for j in range(len(h))],1)]-h)%47)
    hit=np.where((K[0]==K[1]).all(1))[0]
    return [(tuple(P[i]),K[0][i]) for i in hit]
def finish(cs,o,ks,n,m):   # the header gives the first 14 key letters, a key of 11 letters is known completely
    word=''.join(RECORD[x] for x in ks[:m]); col=''.join(LETTERS[o.index(j)] for j in range(n)); return [two_dec(c,word,col) for c in cs],word,col
def open_archive(cs,n=9,m=11):   # many orders fit the header, the right one also gives the word DIAGNOSIS in the next message
    f=attack_old(cs,n)
    for o,ks in f:
        if (ks[m:14]!=ks[:14-m]).any(): continue
        if 'DIAGNOSIS: ' in finish(cs[2:3],o,ks,n,m)[0][0]: return finish(cs,o,ks,n,m),len(f)
    return None,len(f)
FREQ=np.log10(np.array([Counter(open('data/plain_100000.txt').read())[x]+.5 for x in RECORD])/100000)
def free_order(L,m=23,N=200):   # a present for the attacker: the column order is already known, only the 23 key symbols are missing
    text=open('data/plain_100000.txt').read(); ok=0; z=[]
    for _ in range(N):
        i=r.randrange(len(text)-L); p=np.array(nums(text[i:i+L],RECORD)); k=np.array(nums(rk(m),RECORD)); c=(p+np.resize(k,L))%47; g=0; ic=0
        for j in range(m):
            q=c[j::m]; g+=max(range(47),key=lambda x:FREQ[(q-x)%47].sum())==k[j]; h=np.bincount(q,minlength=47); ic+=(h*(h-1)).sum()/(len(q)*(len(q)-1))/m
        ok+=g/m; z.append((ic-1/47)/((2*(1/47)*(46/47)/((L/m)*(L/m-1))/m)**.5))
    return ok/N,sorted(z)[N//2]
CODE={'PATIENT ID ':'','DIAGNOSIS: ':'/','PRESCRIPTION: ':'+'}
def new(m,serial,line):   # new design: short codes for the headers, random filling in front, check digits, one key line per message
    for a,b in CODE.items(): m=m.replace(a,b)
    pad=r.randint(6,15); body=f'{pad:02d}'+rk(pad)+f'{serial:04d}'+m; return two_enc(marks(body)+body,*line)
def read(c,line,expect):
    s=two_dec(c,*line)
    if marks(s[4:])!=s[:4]: raise ValueError('check digits wrong')
    s=s[4:]; p=int(s[:2]); s=s[2+p:]
    if int(s[:4])!=expect: raise ValueError('serial number wrong')
    return s[4:]
if __name__=='__main__':
    print('Insider test - Vino Aldrin E, 192511481\n'); k=(rk(11),ro(9)); msgs=NOTES[:300]; cs=[old(m,k) for m in msgs]
    print('1. first design: Vigenere 11 + columnar 9, one key,',len(cs),'copied messages'); print('   secret keys:',k[0],k[1])
    t=time.time(); (p,w,o),fit=open_archive(cs); print(f'   362,880 column orders tried on 2 messages, {fit} fit the header, message 3 decides: {time.time()-t:.1f} s')
    print('   key found:',w,'| messages read:',sum(a==b for a,b in zip(p,msgs)),'of',len(msgs)); print('  ',p[137][:90])
    print('\n2. other keys, 20 clinics:',end=' '); n=0
    for _ in range(20):
        k=(rk(11),ro(9)); q=r.sample(NOTES,3); a=open_archive([old(m,k) for m in q])[0]; n+=a is not None and a[0]==q
    print(n,'of 20 opened with three copied messages')
    print('\n3. new design: one key line per message (23 symbols + 11 columns), codes, random filling'); lines=[(rk(23),ro(11)) for _ in range(300)]; cs=[new(m,i,l) for i,(m,l) in enumerate(zip(msgs,lines))]
    ok=sum(read(c,l,i)==m.replace('PATIENT ID ','').replace('DIAGNOSIS: ','/').replace('PRESCRIPTION: ','+') for i,(c,l,m) in enumerate(zip(cs,lines,msgs))); print('   read by the hospital:',ok,'of 300')
    cut=[c for c in cs if len(c)%9==0]; f=0
    for i in range(0,40,2): f+=len(attack_old(cut[i:i+2]))>0 if i+1<len(cut) else 0
    print('   the same attack (header known, 9 columns):',f,'fits')
    def depth(cs,L=120):   # letters that stand at the same place in every message: skewed counts mean that one key was used again
        a=np.array([nums(c[:L],RECORD) for c in cs if len(c)>=L]); g=len(a); return sum((lambda h:(h*(h-1)).sum()/(g*(g-1)))(np.bincount(a[:,j],minlength=47)) for j in range(L))/L
    kk=(rk(11),ro(9)); print(f'   coincidence of the same place in all messages: first design {depth([old(m[:180],kk) for m in msgs]):.4f}, new design {depth(cs):.4f}, random {1/47:.4f}')
    print('\n4. changes on the line, new design'); T=20000; good=0
    for x in range(T):
        i=r.randrange(300); c=cs[i]; q=r.sample(range(len(c)),r.randint(1,3))
        d=list(c)
        for j in q: d[j]=r.choice(RECORD.replace(d[j],''))
        try: read(''.join(d),lines[i],i); good+=1
        except (ValueError,IndexError): pass
    print(f'   {T} random changes of 1 to 3 symbols: accepted {good}')
    n=0
    for i in range(300):
        try: read(cs[i],lines[(i+1)%300],i+1); n+=1
        except (ValueError,IndexError): pass
    print('   300 old messages sent again as the next one: accepted',n)
    i=7; bad=new('PT-20481. + AMOX 900MG, 3/DAY.',i,lines[i]); print('   the insider writes his own message with a stolen key line:',read(bad,lines[i],i),'-> ACCEPTED')
    print('\n5. one key line for one message: how long may the message be? (the attacker even gets the column order as a present)')
    for L in (72,96,120,144,240,480,960): g,z=free_order(L); print(f'   {L:>5} symbols: {g:6.1%} of the key symbols found, signal of the right order {z:5.1f} (chance alone reaches about 5 in 11! orders)')
    a,b='BIOPSY PT-20481: THE LESION IS HARMLESS, NO SURGERY.','BIOPSY PT-20481: THE LESION IS CANCER, OPERATE TODAY'; assert len(a)==len(b)
    k=rk(len(a)); c=vig_enc(a,k); k2=''.join(RECORD[(x-y)%47] for x,y in zip(nums(c,RECORD),nums(b,RECORD)))
    print('\n6. key as long as the message, used once (one-time key)\n   ciphertext      ',c,'\n   with the key    ',vig_dec(c,k),'\n   with another key',vig_dec(c,k2),'\n   both keys are equally likely, so the ciphertext gives nothing away')
    short,long=1350*(23+11),450*(500+11); print('\n7. key book of one clinic for 30 days: 1350 short messages',short,'symbols + 450 notes of 500 symbols',long,'symbols =',short+long,'; 25 clinics',25*(short+long))
