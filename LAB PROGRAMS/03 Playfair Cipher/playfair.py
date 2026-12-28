# Playfair cipher using a 5 x 5 key matrix
# Vino Aldrin E, 192511481
def clean(s):
    return [c for c in s.upper().replace('J', 'I') if 'A' <= c <= 'Z']
def pairs(text):
    t, out, i = clean(text), [], 0
    while i < len(t):
        if i + 1 < len(t) and t[i] != t[i+1]:
            out.append(t[i] + t[i+1])
            i += 2
        else:   # same letters or one letter left
            out.append(t[i] + ('Q' if t[i] == 'X' else 'X'))
            i += 1
    return out
def playfair(p, m, d):   # d = 1 to encrypt, -1 to decrypt
    out = []
    for a, b in p:
        r1, c1 = divmod(m.index(a), 5)
        r2, c2 = divmod(m.index(b), 5)
        if r1 == r2:
            out.append(m[r1*5 + (c1+d) % 5] + m[r2*5 + (c2+d) % 5])
        elif c1 == c2:
            out.append(m[(r1+d) % 5 * 5 + c1] + m[(r2+d) % 5 * 5 + c2])
        else:
            out.append(m[r1*5 + c2] + m[r2*5 + c1])
    return out
key = input('Enter the keyword: ')
text = input('Enter the plaintext: ')
m = ''.join(dict.fromkeys(clean(key) + clean('ABCDEFGHIKLMNOPQRSTUVWXYZ')))
p = pairs(text)
c = playfair(p, m, 1)
print('\n5 x 5 key matrix:')
for i in range(0, 25, 5):
    print('', ' '.join(m[i:i+5]))
print('\nPairs:     ', ' '.join(p))
print('Ciphertext:', ' '.join(c))
print('Decrypted: ', ' '.join(playfair(c, m, -1)))
