# Affine Caesar cipher, C = (a*p + b) mod 26
# Vino Aldrin E, 192511481
from math import gcd
def affine(text, m, c):
    out = ''
    for x in text:
        if x.isascii() and x.isalpha():
            base = 65 if x.isupper() else 97
            x = chr((m * (ord(x) - base) + c) % 26 + base)
        out += x
    return out
plain = input('Enter the plaintext: ')
a = int(input('Enter a: ')) % 26
b = int(input('Enter b: ')) % 26
if gcd(a, 26) != 1:
    d = 26 // gcd(a, 26)   # p and p + d get the same letter
    print(f'\na = {a} is not allowed, gcd(a, 26) = {gcd(a, 26)}')
    print(f'E(0) = {b} and E({d % 26}) = {(a * d + b) % 26}, so it is not one-to-one')
    print('(a) Limits on b: none, every b from 0 to 25 works')
    print('(b) Values of a not allowed:', *[i for i in range(26) if gcd(i, 26) != 1])
else:
    inv = pow(a, -1, 26)
    enc = affine(plain, a, b)
    print('\nInverse of a:', inv)
    print('Ciphertext:', enc)
    print('Decrypted: ', affine(enc, inv, -inv * b))
