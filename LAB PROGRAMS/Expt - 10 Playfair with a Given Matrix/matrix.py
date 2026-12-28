# Playfair cipher with the matrix given in the question
# Vino Aldrin E, 192511481
m = 'MFHIKUNOPQZVWXYELARGDSTBC'   # I and J share one cell
text = 'Must see you over Cadogan West. Coming at once.'
def playfair(pairs, d):   # d = 1 to encrypt, -1 to decrypt
    out = []
    for a, b in pairs:
        r1, c1 = divmod(m.index(a), 5)
        r2, c2 = divmod(m.index(b), 5)
        if r1 == r2:
            out.append(m[r1*5 + (c1+d) % 5] + m[r2*5 + (c2+d) % 5])
        elif c1 == c2:
            out.append(m[(r1+d) % 5 * 5 + c1] + m[(r2+d) % 5 * 5 + c2])
        else:
            out.append(m[r1*5 + c2] + m[r2*5 + c1])
    return out
t = [c for c in text.upper().replace('J', 'I') if c.isalpha()]
pairs, i = [], 0
while i < len(t):   # X between equal letters or at the end
    if i + 1 < len(t) and t[i] != t[i+1]:
        pairs.append(t[i] + t[i+1])
        i += 2
    else:
        pairs.append(t[i] + 'X')
        i += 1
c = playfair(pairs, 1)
print('Key matrix:')
for i in range(0, 25, 5):
    print('', ' '.join(m[i:i+5]))
print('\nMessage:', text)
print('\nPairs:     ', ' '.join(pairs))
print('Ciphertext:', ' '.join(c))
print('Decrypted: ', ' '.join(playfair(c, -1)))
