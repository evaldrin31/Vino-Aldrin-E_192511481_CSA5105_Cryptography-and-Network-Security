# Monoalphabetic cipher with the cipher sequence made from a keyword
# Vino Aldrin E, 192511481
A = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
word = input('Enter the keyword: ').upper()
key = ''.join(dict.fromkeys([c for c in word if c in A] + list(A)))   # keyword, then the unused letters
text = input('Enter the plaintext: ').lower()
enc = text.translate(str.maketrans(A.lower(), key))
print('\nplain: ', ' '.join(A.lower()))
print('cipher:', ' '.join(key))
print('\nCiphertext:', enc)
print('Decrypted: ', enc.translate(str.maketrans(key, A.lower())))
