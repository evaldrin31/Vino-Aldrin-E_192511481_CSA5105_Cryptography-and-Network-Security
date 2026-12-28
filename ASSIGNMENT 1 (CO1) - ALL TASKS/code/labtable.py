# Vino Aldrin E, 192511481
# CSA5105 Assignment 1, design challenge: a lab table under columnar transposition, and a classical checksum
import random
from ciphers import *
r=random.Random(24); TEST=[('K',30,58,10),('HB',75,160,10),('GLU',80,290,1),('CREA',6,30,10),('NA',128,148,1)]
ROWS=[]
for i in range(24): t,a,b,d=TEST[i%5]; v=r.randint(a,b); ROWS.append(f'{i+1:02d} PT-{r.randint(10000,99999)} {t:<4} {str(v/d if d>1 else v):<5}')
W=len(ROWS[0]); KEY='LABREPO'   # 7 columns, all letters different
def table(s): return [s[i:i+W] for i in range(0,len(s),W)]
def val(x): return RECORD.index(x)+1
def plain_sum(rows): return sum(val(x) for q in rows for x in q)%97
def weighted(rows): return [sum((j+1)*val(x) for j,x in enumerate(q))%97 for q in rows],sum((i+1)*(j+1)*val(x) for i,q in enumerate(rows) for j,x in enumerate(q))%97
if __name__=='__main__':
    print('Lab table - Vino Aldrin E, 192511481\n'); print('\n'.join(ROWS[:6])+'\n...',len(ROWS),'rows of',W,'symbols')
    s=''.join(ROWS); c=col_enc(s,KEY); print('ciphertext',c[:60]+'...'); assert col_dec(c,KEY)==s
    a,b=plain_sum(ROWS),weighted(ROWS); print('plain sum mod 97 =',a,'  table sum mod 97 =',b[1],'  row 1 to 4:',b[0][:4])
    def show(name,rows): print(f'{name:<42} transposition: not noticed   plain sum: {"noticed" if plain_sum(rows)!=a else "NOT noticed":<13} weighted sums: {"noticed" if weighted(rows)!=b else "NOT noticed"}')
    print(); cell=ROWS[:]; cell[0]=cell[0][:17]+'9.9  '; print('row 1 was',ROWS[0],'-> now',cell[0]); show('one cell changed',cell)
    sw=ROWS[:]; sw[2],sw[7]=sw[7],sw[2]; show('rows 3 and 8 swapped',sw)
    d=[x for x in range(24) for y in range(x) if 0]; two=ROWS[:]; q=list(two[0]); i,j=[k for k in range(17,22) if q[k].isdigit()][:2]; q[i],q[j]=q[j],q[i]; two[0]=''.join(q); show(f'two digits swapped, {two[0][17:].strip()}',two)
    n=[0,0]; T=4000
    for _ in range(T):
        x=ROWS[:]; i=r.randrange(24); p=r.randrange(W); y=x[i]; new=r.choice(RECORD.replace(y[p],'')); x[i]=y[:p]+new+y[p+1:]; n[0]+=plain_sum(x)!=a; n[1]+=weighted(x)!=b
    print(f'\n{T} random changes of one symbol: plain sum notices {n[0]/T:.1%}, weighted sums {n[1]/T:.1%}')
    n=[0,0]
    for _ in range(T):
        x=ROWS[:]; i,j=r.sample(range(24),2); x[i],x[j]=x[j],x[i]; n[0]+=plain_sum(x)!=a; n[1]+=weighted(x)!=b
    print(f'{T} random swaps of two rows:     plain sum notices {n[0]/T:.1%}, weighted sums {n[1]/T:.1%}')
    print('\nthe attacker: the sums are sent under a Vigenere key he does not have'); K='MEDICS'
    row=ROWS[0]; body=row+'%02d'%weighted(ROWS)[0][0]; c=vig_enc(body,K); print('   sent      ',body,'  sum of the row',weighted([row])[0][0])
    p=next(k for k in range(17,22) if row[k].isdigit()); add=next(z for z in range(1,10) if row[p]!=str(9) and int(row[p])+z==9)
    def ch(c,i,z): return c[:i]+RECORD[(RECORD.index(c[i])+z)%47]+c[i+1:]
    old=weighted([row])[0][0]; new=(old+(p+1)*add)%97; c2=ch(c,p,add); c2=ch(c2,W,new//10-old//10); c2=ch(c2,W+1,new%10-old%10); got=vig_dec(c2,K); print('   received  ',got,'  sum of the row',weighted([got[:W]])[0][0],'-> accepted:',weighted([got[:W]])[0][0]==int(got[W:]))
