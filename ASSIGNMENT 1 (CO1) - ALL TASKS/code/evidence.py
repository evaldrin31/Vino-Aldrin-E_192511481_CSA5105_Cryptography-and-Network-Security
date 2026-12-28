# Vino Aldrin E, 192511481
# CSA5105 Assignment 1, Task 10: letter counts, index of coincidence and attacks on notes of 200, 1000 and 10000 letters
import json,random,time
from collections import Counter
from ciphers import *
import attacks as at
from product import two,break_vig_col,right
text=''.join(x for x in open('data/plain_100000.txt').read() if x in LETTERS); T=keyword_table('PHARMACY'); X=text[:10080]
E={'Plain text':lambda m:m,'Caesar':lambda m:caesar_enc(m,3,LETTERS),'Monoalphabetic':lambda m:mono_enc(m,T,LETTERS),'Vigenere':lambda m:vig_enc(m,'MEDICS',LETTERS),'Hill 3x3':lambda m:hill_enc(m,'HOSPITALS',LETTERS),'Columnar':lambda m:col_enc(m,'THERAPY',LETTERS),'Vigenere + columnar':lambda m:two(m,'MEDICS','THERAPY')}
print('10,080 letters of clinical notes\n'+f'{"":<21}{"IC":>7}{"commonest":>11}{"rarest":>8}{"distance from flat":>20}{"from English":>14}'); J={}
p=[Counter(X)[a]/len(X) for a in LETTERS]
for n,f in E.items():
    q=[Counter(f(X))[a]/len(X) for a in LETTERS]; J[n]=[round(100*v,2) for v in q]
    print(f'{n:<21}{at.ic(f(X)):7.4f}{max(q):11.1%}{min(q):8.1%}{sum(abs(v-1/26) for v in q)/2:20.1%}{sum(abs(a-b) for a,b in zip(q,p))/2:14.1%}')
json.dump(J,open('data/histogram.json','w'))
print('\nattack made for each cipher, letters recovered / seconds')
A={'Caesar':lambda c:at.crack_caesar(c)[1],'Monoalphabetic':lambda c:at.crack_mono(c)[1],'Vigenere':lambda c:at.crack_vigenere(c)[1],'Hill 3x3':lambda c:at.crack_hill_rows(c)[1],'Columnar':lambda c:at.crack_columnar(c,7)[1],'Vigenere + columnar':break_vig_col}
S=(210,1050,10080); print(f'{"letters":<21}'+''.join(f'{s:>18}' for s in S))
for n,f in A.items():
    line=f'{n:<21}'
    for s in S:
        m=text[3000:3000+s]; t=time.time(); g=f(E[n](m)); line+=f'{right(g,m):10.1%}{time.time()-t:6.2f} s'
    print(line,flush=True)
