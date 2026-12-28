# Vino Aldrin E, 192511481
# makes quad.bin, the table of four-letter groups in general English (nothing from note.txt goes into it)
# needs the wordfreq word list: pip install wordfreq
import array,math,random
from wordfreq import top_n_list,word_frequency
random.seed(7)
words=[w for w in top_n_list('en',40000) if w.isascii() and w.isalpha()]
text=''.join(random.choices(words,[word_frequency(w,'en') for w in words],k=1500000)).upper()
v=[ord(x)-65 for x in text]
count=[0]*26**4
q=v[0]*676+v[1]*26+v[2]
for x in v[3:]:
    q=(q%17576)*26+x
    count[q]+=1
with open('quad.bin','wb') as f: array.array('f',[math.log10((x+0.1)/(len(v)-3)) for x in count]).tofile(f)
print(len(words),'words',len(text),'letters')
