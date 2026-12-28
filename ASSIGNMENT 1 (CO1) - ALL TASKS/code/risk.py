# Vino Aldrin E, 192511481
# CSA5105 Assignment 1, Task 1 and 12: how firm is the risk ranking if the ratings are a little wrong
import random
from collections import Counter
r=random.Random(1)
BEFORE={'A1 Dosage changed':(4,5),'A2 Insider copies, key found':(4,4),'A3 Masquerade':(3,5),'A4 Eavesdropping':(5,3),'A5 Replay':(3,4),'A6 Denial of service':(3,4),'A7 Traffic analysis':(4,2)}
AFTER ={'A1 Dosage changed':(5,5),'A2 Insider copies, key found':(5,5),'A3 Masquerade':(5,5),'A4 Eavesdropping':(5,4),'A5 Replay':(4,4),'A6 Denial of service':(3,4),'A7 Traffic analysis':(5,2)}
def test(t,n=20000):
    first,top3=Counter(),Counter()
    for _ in range(n):
        v={a:max(1,min(5,l+r.choice((-1,0,1))))*max(1,min(5,i+r.choice((-1,0,1))))+r.random()/1e3 for a,(l,i) in t.items()}
        o=sorted(v,key=lambda a:-v[a]); first[o[0]]+=1
        for a in o[:3]: top3[a]+=1
    return first,top3
for name,t in (('before the insider',BEFORE),('after the insider',AFTER)):
    f,p=test(t); print(name)
    for a,(l,i) in t.items(): print(f'   {a:<30}{l} x {i} = {l*i:<4} first place {f[a]/200:5.1f}%   in the top three {p[a]/200:5.1f}%')
