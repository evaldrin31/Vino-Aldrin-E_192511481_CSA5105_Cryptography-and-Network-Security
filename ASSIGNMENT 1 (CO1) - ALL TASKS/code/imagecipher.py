# Vino Aldrin E, 192511481
# CSA5105 Assignment 1, design challenge: a 256 x 256 scan encrypted by intensity shift and by pixel permutation
import math,sys
import numpy as np
from PIL import Image
scan=np.array(Image.open('data/scan.png').convert('L')); H,W=scan.shape; Y,X=np.mgrid[0:H,0:W]
WORD=np.array([ord(x)*7%256 for x in 'HOSPITAL9'])   # nine shifts from a key word
def shift1(p,k): return ((p.astype(int)+k)%256).astype(np.uint8)          # Caesar on grey levels
def shiftk(p,s=1): i=np.arange(p.size).reshape(p.shape); return ((p.astype(int)+s*WORD[i%9])%256).astype(np.uint8)   # Vigenere on grey levels
def places(n,a=20481,b=1226):   # pixel i goes to place a*i+b, the affine formula of Task 5
    assert math.gcd(a,n)==1; return (a*np.arange(n)+b)%n
def perm(p): q=np.empty(p.size,np.uint8); q[places(p.size)]=p.ravel(); return q.reshape(p.shape)
def unperm(q): return q.ravel()[places(q.size)].reshape(q.shape)
def lines(p,key=5105): r=np.random.RandomState(key); return p[r.permutation(p.shape[0])][:,r.permutation(p.shape[1])]   # columnar idea: whole rows and columns
def unlines(q,key=5105): r=np.random.RandomState(key); a,b=r.permutation(q.shape[0]),r.permutation(q.shape[1]); o=np.empty_like(q); o[np.ix_(a,b)]=q; return o
def entropy(p): h=np.bincount(p.ravel(),minlength=256)/p.size; h=h[h>0]; return float(-(h*np.log2(h)).sum())
def neighbour(p): a,b=p[:,:-1].ravel().astype(float),p[:,1:].ravel().astype(float); return float(np.corrcoef(a,b)[0,1])
def psnr(a,b): e=((a.astype(float)-b)**2).mean(); return math.inf if e==0 else 10*math.log10(255**2/e)
if __name__=='__main__':
    print('Image encryption - Vino Aldrin E, 192511481\nscan',W,'x',H); K=100
    V=[('original',scan,scan),('shift by 100',shift1(scan,K),None),('shift, 9-letter key',shiftk(scan),None),('rows and columns mixed',lines(scan),None),('pixel permutation',perm(scan),None),('shift + permutation',perm(shiftk(scan)),None)]
    back=[scan,shift1(V[1][1],-K),shiftk(V[2][1],-1),unlines(V[3][1]),unperm(V[4][1]),shiftk(unperm(V[5][1]),-1)]
    print(f'{"":<26}{"entropy":>8}{"levels used":>13}{"same histogram":>16}{"neighbours":>12}{"decrypted":>11}')
    h0=np.sort(np.bincount(scan.ravel(),minlength=256))
    for (n,e,_),b in zip(V,back):
        h=np.bincount(e.ravel(),minlength=256); same='yes' if (h==np.bincount(scan.ravel(),minlength=256)).all() else 'moved' if (np.sort(h)==h0).all() else 'no'
        print(f'{n:<26}{entropy(e):8.3f}{(h>0).sum():13d}{same:>16}{neighbour(e):12.3f}{"exact" if (b==scan).all() else "WRONG":>11}'); Image.fromarray(e).save('../img/'+n.replace(' ','_').replace(',','').replace('+','and')+'.png')
    e=V[1][1]; k=int(np.bincount(e.ravel()).argmax()); print('\nattack on the shift: the commonest grey level is',k,'and must be black (0), so the key is',k,'->',(shift1(e,-k)==scan).all())
    e=V[2][1].ravel(); f=[int(np.bincount(e[i::9]).argmax()) for i in range(9)]; print('attack on the 9-letter key: commonest level of every 9th pixel',f,'= key',f==list(WORD))
    p=np.zeros_like(scan); q=[perm(((np.arange(p.size)>>s)&255).astype(np.uint8).reshape(p.shape)) for s in (0,8)]
    order=(q[0].astype(int)+256*q[1].astype(int)).ravel(); o=np.empty(p.size,np.uint8); o[order]=V[4][1].ravel(); print('attack on the permutation: two chosen pictures give the place of all',p.size,'pixels ->',(o.reshape(p.shape)==scan).all())
