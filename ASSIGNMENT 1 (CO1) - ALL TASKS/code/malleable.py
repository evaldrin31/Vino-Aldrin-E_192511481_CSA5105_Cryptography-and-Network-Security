# Vino Aldrin E, 192511481
# CSA5105 Assignment 1, Task 2: one ciphertext change against every cipher, does the receiver notice?
from ciphers import *
M='PT-20481 AMOX 500MG 2/DAY   '; T='0LOU7PDFQ-Y(:.9,BJNC12G)#6 8%+T4VMSI5/HREZXAKW3'
P=M.index('5'); al=RECORD; d=(al.index('9')-al.index('5'))%47
print('sent    ',M); print('goal    ',M.replace('500','900'))
def add(c,i,x): return c[:i]+al[(al.index(c[i])+x)%47]+c[i+1:]
c=caesar_enc(M,3); print('Caesar          ',caesar_dec(add(c,P,d),3))
c=vig_enc(M,'MEDICS'); print('Vigenere        ',vig_dec(add(c,P,d),'MEDICS'))
c=mono_enc(M,T); print('Monoalphabetic  ',mono_dec(add(c,P,d),T),' (blind change: a random symbol)')
seen=mono_enc('GLUCOSE 190',T)[-2]   # the attacker has seen a 9 in another message of the same key
print('  with a known 9',mono_dec(c[:P]+seen+c[P+1:],T))
K=matrix('HOSPITALS',al); c=hill_enc(M,'HOSPITALS'); b=P//3*3; e=[0,0,0]; e[P%3]=d
q=[al[(al.index(x)+sum(k*v for k,v in zip(row,e)))%47] for x,row in zip(c[b:b+3],K)]
print('Hill, blind     ',hill_dec(add(c,P,d),'HOSPITALS')); print('Hill, key known ',hill_dec(c[:b]+''.join(q)+c[b+3:],'HOSPITALS'))
c=col_enc(M,'TRIAGE'); i=[k for k in range(len(c)) if c[k]=='5'][0]; print('Columnar        ',col_dec(c[:i]+'9'+c[i+1:],'TRIAGE'))
