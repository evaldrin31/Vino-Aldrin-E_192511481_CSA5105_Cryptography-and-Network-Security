# Polyalphabetic substitution cipher (Vigenere)
# Vino Aldrin E, 192511481
A = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
def cipher(text, key, sign):   # sign = 1 encrypt, -1 decrypt
    out, j = '', 0
    for c in text:
        if c.upper() in A:
            x = A[(A.index(c.upper()) + sign * A.index(key[j % len(key)])) % 26]
            c = x if c.isupper() else x.lower()
            j += 1   # spaces do not use up a key letter
        out += c
    return out
text = input('Enter the plaintext: ')
key = ''.join(c for c in input('Enter the key: ').upper() if c in A)
if not key:
    print('The key must have at least one letter')
else:
    print('\nOne alphabet for each key letter:')
    print('plain ', A)
    for k in key:
        i = A.index(k)
        print(f'key {k} ', A[i:] + A[:i])
    enc = cipher(text, key, 1)
    print('\nPlaintext: ', text)
    print('Ciphertext:', enc)
    print('Decrypted: ', cipher(enc, key, -1))
