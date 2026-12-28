# Vino Aldrin E, 192511481
# CSA5105 Assignment 1, Task 9: tests every program in this folder. run it with: python3 test_all.py
import hashlib,os,platform,random,sys,time
import attacks
from ciphers import *
from stego import *
r=random.Random(9)   # fixed start, so everybody gets the same random tests
total=failed=0
def test(ok,name):
    global total,failed
    total+=1
    if not ok:
        failed+=1
        if failed<20: print('   FAILED:',name)
    return bool(ok)
def refused(f,*a):
    try: f(*a)
    except ValueError as e: return str(e)
    return ''
TABLE='0LOU7PDFQ-Y(:.9,BJNC12G)#6 8%+T4VMSI5/HREZXAKW3'   # a random order of the 47 symbols
CIPHERS=[('Caesar',caesar_enc,caesar_dec,3),('Monoalphabetic',mono_enc,mono_dec,TABLE),('Vigenere',vig_enc,vig_dec,'MEDICS'),('Hill 3x3',hill_enc,hill_dec,'HOSPITALS'),('Columnar',col_enc,col_dec,'TRIAGE'),
         ('Two layers',lambda s,k:two_enc(s,*k),lambda s,k:two_dec(s,*k),('MEDICS','TRIAGE'))]
def random_key(name):
    w=lambda n,al=RECORD:''.join(r.choice(al) for _ in range(n))
    if name=='Caesar': return r.randrange(1,47)
    if name=='Monoalphabetic': return ''.join(r.sample(RECORD,47))
    if name=='Vigenere': return w(r.randint(1,12))
    if name=='Hill 3x3':
        while True:
            k=w(r.choice((4,9)))
            if gcd(det(matrix(k,RECORD)),47)==1: return k
    if name=='Columnar': return w(r.randint(2,10))
    return w(r.randint(1,12)),w(r.randint(2,10))
print('Python',platform.python_version(),'on',platform.system(),'\n1. known answers')
D='DIAGNOSISTYPETWODIABETES'
for name,enc,dec,key,plain,cipher in [('Caesar, textbook',caesar_enc,caesar_dec,3,'MEETMEAFTERTHETOGAPARTY','PHHWPHDIWHUWKHWRJDSDUWB'),('Vigenere, textbook',vig_enc,vig_dec,'DECEPTIVE','WEAREDISCOVEREDSAVEYOURSELF','ZICVTWQNGRZGVTWAVZHCQYGLMGJ'),
        ('Hill, textbook',hill_enc,hill_dec,'RRFVSVCCT','PAYMOREMONEY','LNSHDLEWMTRW'),('Columnar, textbook',col_enc,col_dec,'4312567','ATTACKPOSTPONEDUNTILTWOAMXYZ','TTNAAPTMTSUOAODWCOIXKNLYPETZ'),
        ('Monoalphabetic, Task 4',mono_enc,mono_dec,keyword_table('PHARMACY'),D,'RDPYJKQDQSXLMSVKRDPHMSMQ'),('Vigenere, Task 4',vig_enc,vig_dec,'MEDICS',D,'PMDOPGEMVBAHQXZWFAMFHBGK'),
        ('Hill, Task 4',hill_enc,hill_dec,'HOSPITALS',D,'DFKISFQAWLIOOGHYWVIGFTJE'),('Columnar, Task 4',col_enc,col_dec,'TRIAGE',D,'GTOTOPISNYDEASWEIITBDSEA')]:
    ok=test(enc(plain,key,LETTERS)==cipher and dec(cipher,key,LETTERS)==plain,name)
    print(f'   {name:<24}{cipher:<30}{"ok" if ok else "WRONG"}')
print('\n2. edge cases: decrypt(encrypt(m)) = m for',len(CIPHERS),'ciphers')
EDGE=[('empty message',''),('one symbol','A'),('two symbols, Hill block not full','7B'),('patient ID with digits','PT-20481'),('digits only','000123450'),('punctuation','3/DAY (7 DAYS).'),('decimal point','2.5MG'),('dose','AMOX 500MG'),
      ('message that ends in X','LOW FACTOR X'),('same symbol again and again','AAAAAAAAAAAAAA'),('only spaces','     '),('every symbol once',RECORD[:-1])]
for name,m in EDGE:
    ok=all([test(dec(enc(m,k),k)==m,f'{c}, {name}') for c,enc,dec,k in CIPHERS])
    show=m if len(m)<17 else m[:14]+'...'
    print(f'   {name:<36}{"["+show+"]":<21}{len(m):>3} symbols  {"ok" if ok else "WRONG"}')
print('\n3. wrong input is refused, never changed silently')
for name,f,a in [('small letters',vig_enc,('Dose 5',"MEDICS")),('a sign outside the alphabet',vig_enc,('5 \u00b5G','MEDICS')),('# in the message',hill_enc,('BED #4','HOSPITALS')),('Hill key without inverse',hill_enc,('PATIENT','MEDICINES',LETTERS)),
        ('Hill key of 8 symbols',hill_enc,('PATIENT','HOSPITAL')),('table with a repeated symbol',mono_enc,('PATIENT','A'+TABLE[1:])),('empty key',vig_enc,('PATIENT','')),('damaged length',col_dec,('ABCDEFG','TRIAGE'))]:
    e=refused(f,*a); test(e,name); print(f'   {name:<30}{e or "ACCEPTED"}')
print('\n4. random messages (0 to 80 symbols) with random keys, and with a wrong key')
long=''.join(r.choice(RECORD[:-1]) for _ in range(100))
for c,enc,dec,k in CIPHERS:
    n=0
    for _ in range(1000):
        m=''.join(r.choice(RECORD[:-1]) for _ in range(r.randint(0,80))); k=random_key(c); n+=test(dec(enc(m,k),k)==m,c+' random')
    w=0
    for _ in range(200):
        k,k2=random_key(c),random_key(c); s=enc(long,k)
        if enc(long,k2)==s: w+=1; continue   # the same key by chance
        try: wrong=dec(s,k2)!=long
        except ValueError: wrong=True
        w+=test(wrong,c+' wrong key')
    print(f'   {c:<16}{n} of 1000 come back right   wrong key gives another text {w} of 200')
print('\n5. the same texts for every cipher, time in milliseconds (encrypt / decrypt, best of 5)')
SUM={100:'887e97ecbb9e8116',1000:'aa825d63a7f17a9f',10000:'ab42814ae6493412',100000:'f13ccd0bca091c53'}
print('   symbols   '+''.join(f'{c:>16}' for c,*_ in CIPHERS)); times={}
for size,h in SUM.items():
    m=open(f'data/plain_{size}.txt',newline='').read(); test(len(m)==size and hashlib.sha256(m.encode()).hexdigest()[:16]==h,'text file changed'); line=f'   {size:<10}'
    for c,enc,dec,k in CIPHERS:
        a=b=9e9
        for _ in range(5):
            t=time.perf_counter(); s=enc(m,k); a=min(a,time.perf_counter()-t)
            t=time.perf_counter(); p=dec(s,k); b=min(b,time.perf_counter()-t)
        test(p==m,f'{c} {size}'); times[c,size]=(a*1000,b*1000); line+=f'{a*1000:>8.2f} /{b*1000:>6.2f}'
    print(line)
print('\n6. attack tools: 10 new notes of 450 letters, a new random key every time')
text=''.join(x for x in open('data/plain_100000.txt').read() if x in LETTERS)
def key26(n): return ''.join(r.choice(LETTERS) for _ in range(n))
def right(a,b): return sum(x==y for x,y in zip(a,b))/len(b)
def hill26():
    while True:
        k=key26(9)
        if gcd(det(matrix(k,LETTERS)),26)==1: return k
def vigenere(c,m,k): word,plain,*_=attacks.crack_vigenere(c); return plain if word==k else ''   # the key must be right too
def known(c,m,k): word,n=attacks.crack_hill(c,m[:30]); return hill_dec(c,word,LETTERS) if word==k else ''
for name,enc,key,attack,need in [('brute force on Caesar',caesar_enc,lambda:r.randrange(1,26),lambda c,m,k:attacks.crack_caesar(c)[1],1),('letter frequency on monoalphabetic',mono_enc,lambda:''.join(r.sample(LETTERS,26)),lambda c,m,k:attacks.crack_mono(c)[1],.95),
        ('Kasiski and IC on Vigenere',vig_enc,lambda:key26(6),vigenere,1),('30 known letters on Hill',hill_enc,hill26,known,1),('row by row on Hill',hill_enc,hill26,lambda c,m,k:attacks.crack_hill_rows(c)[1],1),
        ('digrams on columnar',col_enc,lambda:''.join(r.sample(LETTERS,6)),lambda c,m,k:attacks.crack_columnar(c)[1],1)]:
    got=[]; t=time.time()
    for i in range(10): m=text[5000*i:5000*i+450]; k=key(); c=enc(m,k,LETTERS); got.append(right(attack(c,m,k),m))
    n=sum(x>=need for x in got); test(n>=9,name)
    print(f'   {name:<38}{n:>2} of 10 broken   letters right: worst {min(got):.1%}   {(time.time()-t)/10:.2f} s each')
print('\n7. steganography')
scan,size=load('data/scan.png'); black=border(scan,size); K=('MEDICS','TRIAGE',(20481,1226))
for name,report in (('short report','PATIENT ID PT-20481. MRI BRAIN. LESION OF 9 MM, LEFT FRONTAL LOBE. LEVETIRACETAM 500MG, 2/DAY.'),('empty report',''),('longest report',open('data/plain_10000.txt').read()[:room(len(black))])):
    st=embed(scan,size,report,*K); save(st,size,'data/test.png'); back,_=load('data/test.png')
    ok=test(extract(back,size,*K)==report,name+' read back'),test(clean(back,size)==scan,name+' restore'),test(all(x==y or x+y==1 for x,y in zip(scan,back)),name+' touched the head')
    print(f'   {name:<16}{len(report):>5} symbols   read back {ok[0]}   scan restored {ok[1]}   only black pixels changed {ok[2]}')
noisy=scan[:]
for i in black: noisy[i]=r.randrange(2)
st=embed(noisy,size,EDGE[7][1],*K); ok=test(extract(st,size,*K)==EDGE[7][1],'noisy border read back'),test(all(x==y or max(x,y)==1 for x,y in zip(noisy,st)),'noisy border')
print(f'   border with noise (0 and 1)      read back {ok[0]}   only black pixels changed {ok[1]}')
e=refused(embed,scan,size,open('data/plain_10000.txt').read()[:room(len(black))+1],*K); test(e,'too long'); print('   one symbol more:',e)
st=embed(scan,size,EDGE[3][1]+' LESION 9 MM',*K); a,b=places(len(black),K[2]); bits=16+6*len(seal(EDGE[3][1]+' LESION 9 MM',*K[:2])); n=0
for i in range(bits):
    p=black[(a*i+b)%len(black)]; st[p]^=1; n+=test(refused(lambda:unseal(find(st,black,K[2]),*K[:2])),f'bit {i}'); st[p]^=1
print(f'   one hidden bit changed: refused {n} of {bits}')
n=m=0
for report in ('AMOX 500MG','2.5MG A'):
    c=seal(report,*K[:2]); m+=46*len(c)
    for i in range(len(c)):
        for x in RECORD.replace(c[i],''): n+=test(refused(unseal,c[:i]+x+c[i+1:],*K[:2]),f'{report}, symbol {i} changed to {x}')
print(f'   one symbol of the ciphertext changed: refused {n} of {m}')
n=sum(test(refused(extract,st,size,*k),'wrong key') for k in [('MEDICT',*K[1:]),('MEDICS','TRIAEG',K[2]),('MEDICS','GRIATE',K[2]),(*K[:2],(20482,1226)),(*K[:2],(20481,1227))])
print(f'   wrong cipher key or wrong pixel key: refused {n} of 5')
os.remove('data/test.png')
print(f'\n{total-failed} of {total} tests passed'); sys.exit(failed>0)
