# Monoalphabetic substitution cipher
# Vino Aldrin E, 192511481
A = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
def substitute(text, a, b):   # letter a[i] becomes b[i]
    return text.translate(str.maketrans(a + a.lower(), b + b.lower()))
key = input('Enter the cipher alphabet (26 letters): ').upper()
if sorted(key) != list(A):
    print('Invalid key, every letter from A to Z is needed exactly once')
else:
    text = input('Enter the plaintext: ')
    enc = substitute(text, A, key)
    print('\nPlain: ', A)
    print('Cipher:', key)
    print('\nPlaintext: ', text)
    print('Ciphertext:', enc)
    print('Decrypted: ', substitute(enc, key, A))
