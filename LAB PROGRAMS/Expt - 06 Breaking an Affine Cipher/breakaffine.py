# Breaking an affine cipher with letter frequencies
# Vino Aldrin E, 192511481
A = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
text = input('Enter the ciphertext: ').upper()
order = sorted(A, key=lambda x: -text.count(x))
x, y = order[0], order[1]
print(f'\nMost frequent letter:  {x} ({text.count(x)} times), so E -> {x}')
print(f'Second most frequent:  {y} ({text.count(y)} times), so T -> {y}')
# 4a + b = first and 19a + b = second, so 15a = second - first, inverse of 15 is 7
a = 7 * (A.index(y) - A.index(x)) % 26
b = (A.index(x) - 4 * a) % 26
print(f'a = {a}, b = {b}')
if a % 2 == 0 or a == 13:
    print('This a is not allowed, so the guess E and T is wrong for this text')
else:
    inv = pow(a, -1, 26)
    print(f'Inverse of a = {inv}, so p = {inv}(C - {b}) mod 26')
    print('\nPlaintext:', ''.join(A[inv * (A.index(c) - b) % 26] if c in A else c for c in text))
