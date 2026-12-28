# Decrypting a simple substitution cipher with letter frequencies
# Vino Aldrin E, 192511481
from collections import Counter
text = ('53‡‡†305))6*;4826)4‡.)4‡);806*;48†8¶60))85;;]8*;:‡*8†83'
        '(88)5*†;46(;88*96*?;8)*‡(;485);5*†2:*‡(;4956*2(5*—4)8¶8*'
        ';4069285);)6†8)4‡‡;1(‡9;48081;8:8‡1;48†85;4)485†528806*81'
        '(‡9;48;(88;4(‡?34;48)4‡;161;:188;‡?;')
def show(key):   # symbols that are not known yet are shown as .
    s = ''.join(key.get(c, '.') for c in text)
    for i in range(0, len(s), 70):
        print(s[i:i+70])
count = Counter(text)
print(f'Symbols in the message: {len(text)}, different symbols: {len(count)}')
print('Most frequent:', '  '.join(f'{c} = {n}' for c, n in count.most_common(6)))
e = count.most_common(1)[0][0]
pairs = sum(text[i:i+2] == e + e for i in range(len(text)))
print(f'\nStep 1: {e} is the most frequent and is doubled {pairs} times, so {e} = e')
three = Counter(text[i:i+3] for i in range(len(text) - 2) if text[i+2] == e and e not in text[i:i+2])
the, n = three.most_common(1)[0]
print(f'Step 2: {the} occurs {n} times, so it is "the": {the[0]} = t, {the[1]} = h\n')
key = {e: 'e', the[0]: 't', the[1]: 'h'}
show(key)
# step 3: letters found by completing words such as "the tree", "thirteen", "degrees"
key.update(zip('52—†13609*‡.()?¶]:', 'abcdfgilmnoprsuvwy'))
print('\nStep 3: the other letters are found by completing words')
print(' '.join(f'{c}={key[c]}' for c in sorted(key, key=key.get)))
print('\nPlaintext:')
show(key)
