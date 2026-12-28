# Vino Aldrin E, 192511481
# CSA5105 Assignment 1, Task 8 and 9: hides an encrypted report in the black border of a scan
import math
from PIL import Image
from ciphers import RECORD,nums,two_enc,two_dec
def load(name): im=Image.open(name).convert('L'); return list(im.tobytes()),im.size
def save(px,size,name): Image.frombytes('L',size,bytes(px)).save(name)
def border(px,size):   # black pixels (0 or 1) joined to the corner; changing 0 to 1 never changes this list
    w,h=size; seen=bytearray(w*h); todo=[0]; seen[0]=px[0]<2
    while todo:
        p=todo.pop(); x,y=p%w,p//w
        for q,ok in ((p-1,x>0),(p+1,x<w-1),(p-w,y>0),(p+w,y<h-1)):
            if ok and not seen[q] and px[q]<2: seen[q]=1; todo.append(q)
    return [i for i in range(w*h) if seen[i]]
def places(n,key):   # the affine formula of Task 5 picks the pixels, gcd(a,n)=1 so none is used twice
    a,b=key
    while math.gcd(a,n)!=1: a+=1
    return a%n,b%n
def pack(s): return [int(x) for x in f'{len(s):016b}'+''.join(f'{v:06b}' for v in nums(s,RECORD))]
def unpack(bit,most):   # bit(i) gives the i-th hidden bit
    n=int(''.join(str(bit(i)) for i in range(16)),2)
    if 16+6*n>most: raise ValueError('no report found')
    v=[int(''.join(str(bit(16+6*k+j)) for j in range(6)),2) for k in range(n)]
    if n and max(v)>46: raise ValueError('no report found')
    return ''.join(RECORD[x] for x in v)
def hide(px,text,where,key):
    bits=pack(text); n=len(where)
    if len(bits)>n: raise ValueError('the report is too long for this scan')
    a,b=places(n,key); out=px[:]
    for i,x in enumerate(bits): p=where[(a*i+b)%n]; out[p]=out[p]//2*2+x
    return out
def find(px,where,key):
    n=len(where); a,b=places(n,key)
    return unpack(lambda i:px[where[(a*i+b)%n]]%2,n)
def marks(s): v=[x+1 for x in nums(s,RECORD)]; return f'{sum(v)%97:02d}{sum((i+1)*x for i,x in enumerate(v))%97:02d}'   # four check digits, A counts as 1 so an extra A is noticed
def seal(report,k1,k2): return two_enc(marks(report)+report,k1,k2)
def unseal(c,k1,k2):
    s=two_dec(c,k1,k2)
    if marks(s[4:])!=s[:4]: raise ValueError('report damaged or wrong key, do not use it')
    return s[4:]
def room(n): return (n-16)//6//6*6-4   # longest report for n pixels: 16 bits for the length, 6 per symbol, blocks of 6, 4 check digits
def embed(px,size,report,k1,k2,key): return hide(px,seal(report,k1,k2),border(px,size),key)   # encrypt, then embed
def extract(px,size,k1,k2,key): return unseal(find(px,border(px,size),key),k1,k2)
def clean(px,size):   # after reading: black border back to 0
    out=px[:]
    for i in border(px,size): out[i]=0
    return out
def psnr(a,b): e=sum((x-y)**2 for x,y in zip(a,b))/len(a); return math.inf if e==0 else 10*math.log10(255**2/e)
def chi2_tail(x,df):   # chance of a chi-square value this large
    a,x=df/2,x/2
    if x<=0: return 1.0
    if x<a+1:
        t=s=1/a; k=a
        while t>s*1e-12: k+=1; t*=x/k; s+=t
        return max(0.0,1-s*math.exp(-x+a*math.log(x)-math.lgamma(a)))
    b=x+1-a; c=1e300; d=1/b; h=d
    for i in range(1,500):
        an=-i*(i-a); b+=2; d=1/(an*d+b); c=b+an/c; h*=d*c
        if abs(d*c-1)<1e-12: break
    return h*math.exp(-x+a*math.log(x)-math.lgamma(a))
def chi_square(px):   # Westfeld and Pfitzmann: full LSB embedding makes the counts of 2k and 2k+1 equal; near 1 means hidden data
    h=[0]*256
    for x in px: h[x]+=1
    pairs=[(h[i],h[i+1]) for i in range(0,256,2) if h[i]+h[i+1]>9]
    if len(pairs)<2: return 0.0
    return chi2_tail(sum((a-b)**2/(2*(a+b)) for a,b in pairs),len(pairs)-1)
