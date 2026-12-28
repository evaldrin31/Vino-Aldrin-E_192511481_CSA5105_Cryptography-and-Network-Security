# Vino Aldrin E, 192511481
# CSA5105 Assignment I, section 5.4: index of coincidence of each scheme and the attack on the monoalphabetic one
# compile the attack first: gcc -O2 -o break_mono break_mono.c
import os,re,subprocess
from collections import Counter
from check_ciphers import mono,vig,hill,columnar
note=re.sub('[^A-Z]','',open('note.txt').read())
def ic(s): return sum(v*(v-1) for v in Counter(s).values())/(len(s)*(len(s)-1))
print('letters in the note:',len(note))
for name,s in (('Plaintext',note),('Monoalphabetic',mono(note)),('Vigenere',vig(note)),('Hill 3x3',hill(note)),('Columnar',columnar(note))):
    print(f'{name:<15}IC = {ic(s):.4f}   most common: '+' '.join(f'{a}{b}' for a,b in Counter(s).most_common(5)))
exe=os.path.abspath('break_mono.exe' if os.name=='nt' else 'break_mono')
r=subprocess.run([exe],input=mono(note),capture_output=True,text=True).stdout
print(r)
print('letters recovered:',sum(a==b for a,b in zip(r.split()[-1],note)),'of',len(note))
