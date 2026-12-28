# Vino Aldrin E, 192511481
# CSA5105 Assignment 1, Task 3: a small Bell-LaPadula reference monitor
from itertools import product
LEVEL=['PUBLIC','RESTRICTED','CONFIDENTIAL','SECRET','TOP SECRET']
ALL={'MED','PSY','HIV','BILL'}
S={'Medical Director':(4,ALL),'Psychiatrist':(3,{'MED','PSY'}),'Infection specialist':(3,{'MED','HIV'}),'Nurse':(2,{'MED'}),'Lab technician':(2,{'MED'}),'Billing clerk':(1,{'BILL'}),'Front desk':(1,set()),'Patient':(0,set())}
O={'O1 Audit report':(4,ALL),'O2 Psychiatric notes':(3,{'MED','PSY'}),'O3 HIV record':(3,{'MED','HIV'}),'O4 Allergy, history':(3,{'MED'}),'O5 Prescription':(2,{'MED'}),'O6 Lab sheet':(2,{'MED'}),'O7 Billing file':(1,{'BILL'}),'O8 Appointments':(1,set()),'O9 Public circular':(0,set())}
def dom(a,b): return a[0]>=b[0] and a[1]>=b[1]
def decide(s,op,o):   # s and o are labels
    if op=='READ': return ('GRANT','no read up kept') if dom(s,o) else ('DENY','read up' if s[0]<o[0] else 'category missing')
    return ('GRANT','no write down kept') if dom(o,s) else ('DENY','write down' if o[0]<s[0] else 'category missing')
REQ=[('Nurse','READ','O5 Prescription'),('Nurse','READ','O4 Allergy, history'),('Psychiatrist','READ','O2 Psychiatric notes'),('Psychiatrist','READ','O3 HIV record'),('Lab technician','WRITE','O6 Lab sheet'),('Lab technician','WRITE','O4 Allergy, history'),
('Infection specialist','WRITE','O7 Billing file'),('Billing clerk','READ','O5 Prescription'),('Billing clerk','WRITE','O7 Billing file'),('Patient','READ','O6 Lab sheet'),('Patient','READ','O9 Public circular'),('Medical Director','READ','O2 Psychiatric notes'),('Medical Director','WRITE','O5 Prescription'),('Front desk','WRITE','O3 HIV record')]
def flows(extra=()):   # which object can end up in which other object, over any number of steps
    step={o:{p for p in O for s in S.values() if decide(s,'READ',O[o])[0]=='GRANT' and decide(s,'WRITE',O[p])[0]=='GRANT'} for o in O}
    for a,b in extra: step[a].add(b)
    again=True
    while again:
        again=False
        for o in O:
            new=set().union(step[o],*[step[p] for p in step[o]])
            if new!=step[o]: step[o]=new; again=True
    return step
def leaks(step): return [(a,b) for a in O for b in step[a] if not dom(O[b],O[a])]
if __name__=='__main__':
    print('Bell-LaPadula monitor - Vino Aldrin E, 192511481\n')
    for i,(s,op,o) in enumerate(REQ,1):
        d,w=decide(S[s],op,O[o]); print(f'{i:>2} {s:<21}{op:<6}{o:<22}{d:<6} {w}')
    n=[(decide(S[s],op,O[o])[0]=='GRANT') for s,op,o in product(S,('READ','WRITE'),O)]
    print(f'\nall {len(n)} possible requests: {sum(n)} granted, {len(n)-sum(n)} denied')
    up=[(s,o) for s in S for o in O if decide(S[s],"WRITE",O[o])[0]=='GRANT' and not dom(S[s],O[o])]
    print(f'blind writes into a record the writer may not read: {len(up)}  (integrity hole)')
    print('information flow to a label that must not see it:')
    print('   the two rules alone:',len(leaks(flows())))
    l=leaks(flows([('O4 Allergy, history','O7 Billing file')])); print('   with the billing declassifier (R16):',len(l)); [print('     ',a,'->',b) for a,b in l]
