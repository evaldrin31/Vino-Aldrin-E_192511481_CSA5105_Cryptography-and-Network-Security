# Vino Aldrin E, 192511481
# CSA5105 Assignment 1, design challenge: a report hidden in the word gaps of a clinic circular (1 space = 0, 2 spaces = 1)
from ciphers import RECORD,two_enc,two_dec
from stego import pack,unpack,marks
CIRCULAR=('ALL CLINICS ARE REMINDED THAT THE WINTER VACCINATION WEEK STARTS ON MONDAY. PLEASE KEEP THE COLD BOX CLOSED AND WRITE DOWN THE TEMPERATURE TWICE A DAY. '
'PATIENTS WITH FEVER SHOULD COME BACK AFTER THEY ARE WELL AGAIN. THE CENTRAL STORE SENDS NEW SYRINGES EVERY TUESDAY MORNING, SO ORDERS MUST ARRIVE BEFORE SUNDAY EVENING. '
'STAFF WHO NEED TRAINING ON THE NEW REGISTER CAN JOIN THE CLASS IN THE MAIN HALL. WASH YOUR HANDS BEFORE AND AFTER EVERY PATIENT AND PUT USED NEEDLES INTO THE YELLOW BOX ONLY. '
'THE LAB WILL BE CLOSED FOR CLEANING ON THE LAST FRIDAY OF THE MONTH. THANK YOU FOR YOUR WORK AND FOR THE GOOD CARE OF OUR PATIENTS IN ALL VILLAGES. ')
def hide(cover,secret):
    w=cover.split(); b=pack(secret); assert len(b)<=len(w)-1,f'{len(b)} bits do not fit into {len(w)-1} gaps'
    return ''.join(x+' '*(1+(b[i] if i<len(b) else 0)) for i,x in enumerate(w)).rstrip()
def find(text):
    g=[]; n=0
    for x in text:
        if x==' ': n+=1
        elif n: g.append(n-1); n=0
    return unpack(lambda i:g[i],len(g))
if __name__=='__main__':
    cover=CIRCULAR; gaps=len(cover.split())-1; print('Text steganography - Vino Aldrin E, 192511481\ncircular',len(' '.join(cover.split())),'letters,',gaps,'gaps, room for',(gaps-16)//6,'symbols')
    m='PT-20481 9MM'; s=two_enc(m,'MEDICS','LAB'); t=hide(cover,s); print('secret',m,'-> encrypted',s,'->',16+6*len(s),'bits')
    print(t[:150].replace('  ',' _')); print('read back:',two_dec(find(t),'MEDICS','LAB'))
    print('extra length',len(t)-len(' '.join(cover.split())),'spaces; double spaces found by a simple search:',t.count('  '))
    x=' '.join(t.split())
    print('after an e-mail program joins the spaces the hidden length is',len(find(x)),'- the report is lost')
