# Vino Aldrin E, 192511481
# do the tests notice mistakes? copies the programs, plants one typical mistake at a time and runs test_all.py
import os,shutil,subprocess,sys,tempfile
MISTAKES=[('no mistake','ciphers.py','',''),('Vigenere decryption adds the key','ciphers.py',"shift(s,[-x for x in nums(word,al)],al)","shift(s,[x for x in nums(word,al)],al)"),
('Hill inverse without the transpose','ciphers.py',"for a in r if a!=j])%n for j in r] for i in r]","for a in r if a!=i])%n for j in r] for i in r]"),
('Hill filled with X in real records','ciphers.py',"('#' if al==RECORD else 'X')*(-len(s)%n)","'X'*(-len(s)%n)"),
('punctuation deleted, not refused','ciphers.py',"if x not in pos: raise ValueError(f'{x!r} is not in the alphabet, nothing was encrypted')","if x not in pos: s=s.replace(x,'')"),
('two layers filled twice','ciphers.py',"return mix(shift(fill(s,len(k2),RECORD),nums(k1,RECORD),RECORD),k2)","return mix(fill(shift(s,nums(k1,RECORD),RECORD),len(k2),RECORD),k2)"),
('Hill key without inverse accepted','ciphers.py',"if gcd(d,n)!=1: raise ValueError(f'det K = {d} has no inverse mod {n}, choose another key')","if gcd(d,n)!=1: d=1"),
('hiding adds 1 instead of setting the bit','stego.py',"out[p]=out[p]//2*2+x","out[p]=min(255,out[p]+x)"),
('pixels taken from the whole scan','stego.py',"return hide(px,seal(report,k1,k2),border(px,size),key)","return hide(px,seal(report,k1,k2),list(range(len(px))),key)"),
('A counts as 0 in the check digits','stego.py',"v=[x+1 for x in nums(s,RECORD)]","v=nums(s,RECORD)"),
('check digits not compared','stego.py',"if marks(s[4:])!=s[:4]:","if False:"),
('Kasiski tool keeps the longest key','attacks.py',"w=best[1]; w=next(","w=best[1]*2; x=next(")]
here=os.path.dirname(os.path.abspath(__file__)); found=0
for name,file,old,new in MISTAKES:
    with tempfile.TemporaryDirectory() as d:
        t=os.path.join(d,'code'); shutil.copytree(here,t,ignore=shutil.ignore_patterns('__pycache__')); p=os.path.join(t,file); s=open(p).read(); assert old=='' or s.count(old)==1,name
        open(p,'w').write(s.replace(old,new)); o=subprocess.run([sys.executable,'test_all.py'],cwd=t,capture_output=True,text=True)
    bad=[x.split('FAILED: ')[1] for x in o.stdout.splitlines() if 'FAILED' in x]; found+=o.returncode!=0
    if not old: assert o.returncode==0; print(f'{name:<42}all tests pass'); continue
    print(f'{name:<42}{"found" if o.returncode else "NOT FOUND":<10}first failure: {bad[0] if bad else (o.stderr.strip().splitlines() or ["-"])[-1]}',flush=True)
print(found,'of',len(MISTAKES)-1,'planted mistakes found')
