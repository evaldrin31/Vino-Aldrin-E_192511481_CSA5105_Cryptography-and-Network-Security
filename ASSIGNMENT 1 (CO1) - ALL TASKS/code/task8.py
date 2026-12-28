# Vino Aldrin E, 192511481
# CSA5105 Assignment 1, Task 8: the measurements behind the steganography section
import io,math,random,time
from PIL import Image
from ciphers import RECORD,nums
from stego import *
REPORT='PATIENT ID PT-20481. MRI BRAIN. DIAGNOSIS: LESION OF 9 MM IN THE LEFT FRONTAL LOBE, NO BLEEDING. PRESCRIPTION: LEVETIRACETAM 500MG, 2/DAY. REPEAT THE SCAN IN 6 WEEKS (DR. ON CALL).'
K1,K2,KEY='MEDICS','TRIAGE',(20481,1226)
scan,size=load('data/scan.png'); W,H=size
black=border(scan,size); s=set(black); head=[i for i in range(W*H) if i not in s]
SEALED=seal(REPORT,K1,K2); BITS=16+6*len(SEALED)
def changed(a,b,where): return sum(a[i]!=b[i] for i in where)
def filled(px,where,bits=1,seed=1):   # a full load: the lowest bits of every listed pixel become random
    r=random.Random(seed); out=px[:]; m=1<<bits
    for i in where: out[i]=out[i]//m*m+r.randrange(m)
    return out
def in_order(px,where,text):   # the simple textbook way: first pixels first
    out=px[:]
    for i,x in zip(where,pack(text)): out[i]=out[i]//2*2+x
    return out
def picture(px): return Image.frombytes('L',size,bytes(px))
def jpeg(px,q): b=io.BytesIO(); picture(px).save(b,'JPEG',quality=q); return list(Image.open(b).tobytes())
def share(px,where):   # share of the hidden symbols that is still right
    n=len(where); a,b=places(n,KEY)
    v=[sum((px[where[(a*(16+6*k+j)+b)%n]]&1)<<(5-j) for j in range(6)) for k in range(len(SEALED))]
    return sum(x<47 and RECORD[x]==y for x,y in zip(v,SEALED))/len(SEALED)
def answer(px):
    try: return 'report read' if extract(px,size,K1,K2,KEY)==REPORT else 'WRONG REPORT ACCEPTED'
    except ValueError as e: return 'refused: '+str(e)
def lesion(px):   # contrast against the tissue around it, contrast-to-noise ratio, measured size in mm2
    at=lambda lo,hi:[px[y*W+x] for y in range(72,97) for x in range(141,166) if lo<=math.hypot(x-153,y-84)<=hi]
    core,ring=at(0,3),at(6,8); m,c=sum(ring)/len(ring),sum(core)/len(core); sd=math.sqrt(sum((x-m)**2 for x in ring)/len(ring))
    return m-c,(m-c)/sd,sum(x<(m+c)/2 for x in at(0,6))
def spot(px):   # a harmless place, 3 grey levels darker than the tissue around it
    at=lambda lo,hi:[px[y*W+x] for y in range(88,105) for x in range(146,163) if lo<=math.hypot(x-154,y-96)<=hi]
    a,b=at(0,1.5),at(4,5.5); return sum(b)/len(b)-sum(a)/len(a)
def search(px):   # an attacker who knows the method but not the key looks for the header PATIENT ID in every pixel order
    n=len(black); bit=[px[i]&1 for i in black]; ones=[i for i,x in enumerate(bit) if x]; tried=0
    want=[int(x) for v in nums('PATIENT ID',RECORD) for x in f'{v:06b}']   # P = 001111, so bits 2 to 5 are 1
    for a in range(1,n):
        if math.gcd(a,n)>1: continue
        for q in ones:
            tried+=1
            if bit[(q+a)%n] and bit[(q+2*a)%n] and bit[(q+3*a)%n]:
                b=(q-18*a)%n
                if all(bit[(a*(16+i)+b)%n]==x for i,x in enumerate(want)):
                    return unpack(lambda i:bit[(a*i+b)%n],n),tried,(a,b)
    return None,tried,None
if __name__=='__main__':
    print('report',len(REPORT),'symbols, sealed',len(SEALED),'symbols,',BITS,'bits'); print('  ',SEALED[:93]+'\n  ',SEALED[93:])
    print('pixels',W*H,'black border',len(black),'head',len(head),'| longest report: border',room(len(black)),'symbols, whole scan',room(W*H))
    st=embed(scan,size,REPORT,K1,K2,KEY); save(st,size,'data/scan_report.png'); back,_=load('data/scan_report.png')
    print('saved PNG:',answer(back),'| changed pixels: border',changed(scan,st,black),'head',changed(scan,st,head),'| PSNR %.1f dB'%psnr(scan,st),'| scan restored exactly:',clean(back,size)==scan)
    print('\n1. effect on the lesion, lowest bits of the whole scan filled (average of 20 fillings)')
    print('bits          PSNR  largest change  contrast  CNR  size mm2 (from, to)  false spot below the lesion')
    row=lambda name,p,most,l,mm,s: print(f'{name:<12}{p:>6}  {most:<14}{l[0]:>10.1f}{l[1]:>5.1f}  {mm:<21}{s:>5.1f}')
    row('0','-',0,lesion(scan),lesion(scan)[2],spot(scan))
    for b in range(1,6):
        q=[filled(scan,range(W*H),b,k) for k in range(20)]; v=[lesion(x) for x in q]; mean=[sum(x[i] for x in v)/20 for i in range(3)]; mm=[x[2] for x in v]
        row(str(b),f'{psnr(scan,q[0]):.1f}',2**b-1,mean,f'{mean[2]:.0f} ({min(mm)} to {max(mm)})',sum(spot(x) for x in q)/20)
    row('our design',f'{psnr(scan,st):.1f}',1,lesion(st),lesion(st)[2],spot(st))
    print('\n2. where the report is hidden (chi-square near 1 means: hidden data)\n'+' '*33+'PSNR  head pixels changed  chi2 used part  chi2 head  odd border pixels')
    first=head[:BITS]
    for t,p in (('original scan',scan),('first head pixels, in order',in_order(scan,head,SEALED)),('spread over the head',hide(scan,SEALED,head,KEY)),('head completely filled',filled(scan,head)),('our design: border',st)):
        print(f'{t:<30}{psnr(scan,p):7.1f}{changed(scan,p,head):21d}{chi_square([p[i] for i in first]):16.3f}{chi_square([p[i] for i in head]):11.3f}{sum(p[i] for i in black):19d}')
    r=random.Random(3); mixed=head[:]; r.shuffle(mixed)
    print('head filled by',' '.join(f'{10*k}%:{chi_square([x[i] for i in head]):.3f}' for k in range(0,11) for x in [filled(scan,mixed[:len(mixed)*k//10])]))
    print('\n3. robustness: symbols still right, hidden in the border and in the head, and the answer of our program')
    hd=hide(scan,SEALED,head,KEY)
    for t,f in [('no change (PNG)',lambda p:p)]+[(f'JPEG quality {q}',lambda p,q=q:jpeg(p,q)) for q in (100,95,90,75)]+[('one grey level brighter',lambda p:[min(255,x+1) for x in p]),('half size and back',lambda p:list(picture(p).resize((W//2,H//2),Image.BILINEAR).resize(size,Image.BILINEAR).tobytes())),('turned by 1 degree',lambda p:list(picture(p).rotate(1,Image.BILINEAR).tobytes())),('moved by 1 row',lambda p:p[W:]+[0]*W)]:
        print(f'{t:<26}{share(f(st),black):7.1%}{share(f(hd),head):7.1%}   {answer(f(st))}')
    n=len(black); a,b=places(n,KEY); bad=0
    for i in range(BITS):
        p=black[(a*i+b)%n]; st[p]^=1
        try: unseal(find(st,black,KEY),K1,K2); bad+=1
        except ValueError: pass
        st[p]^=1
    print('one hidden bit changed, all',BITS,'cases: not noticed',bad)
    print('\n4. hiding without encryption'); plain=hide(scan,REPORT,black,KEY)
    t=time.time(); text,tried,k=search(plain); print('pixel orders possible: %d x %d = %.2e'%(sum(math.gcd(x,n)==1 for x in range(1,n)),n,sum(math.gcd(x,n)==1 for x in range(1,n))*n)); print('hidden only: found after',tried,'tests, %.1f s\n   %s\n   %s'%(time.time()-t,text[:92],text[92:]))
    t=time.time(); text,tried,k=search(st); print('encrypted, then hidden: nothing readable after all',tried,'tests, %.1f s'%(time.time()-t) if text is None else text)
