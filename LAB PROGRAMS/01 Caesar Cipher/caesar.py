# Caesar cipher, key k from 1 to 25
# Vino Aldrin E, 192511481
def caesar(text, k):
    out = ''
    for c in text:
        if c.isascii() and c.isalpha():
            base = 65 if c.isupper() else 97
            c = chr((ord(c) - base + k) % 26 + base)
        out += c
    return out
plain = input('Enter the plaintext: ')
k = int(input('Enter the key k (1 to 25): '))
if not 1 <= k <= 25:
    print('Invalid key, k must be between 1 and 25')
else:
    enc = caesar(plain, k)
    print('\nCiphertext:', enc)
    print('Decrypted: ', caesar(enc, 26 - k))
    print('\nThe same text with every key:')
    for s in range(1, 26):
        print(f'k = {s:2}  {caesar(plain, s)}')
