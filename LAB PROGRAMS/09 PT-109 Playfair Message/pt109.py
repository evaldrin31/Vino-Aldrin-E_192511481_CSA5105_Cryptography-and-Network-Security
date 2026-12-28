# PT-109 message in Playfair code, key ROYAL NEW ZEALAND NAVY
# Vino Aldrin E, 192511481
msg = ('KXJEY UREBE ZWEHE WRYTU HEYFS KREHE GOYFI WTTTU OLKSY CAJPO '
       'BOTEI ZONTX BYBNT GONEY CUZWR GDSON SXBOU YWRHE BAAHY USEDQ')
word = 'ROYAL NEW ZEALAND NAVY'.replace(' ', '')
m = ''.join(dict.fromkeys(word + 'ABCDEFGHIKLMNOPQRSTUVWXYZ'))
print('Key matrix (ROYAL NEW ZEALAND NAVY):')
for i in range(0, 25, 5):
    print('', ' '.join(m[i:i+5]))
c = msg.replace(' ', '').replace('J', 'I')
out = ''
for i in range(0, len(c), 2):
    r1, c1 = divmod(m.index(c[i]), 5)
    r2, c2 = divmod(m.index(c[i+1]), 5)
    if c[i] == c[i+1]:   # the sender left the double letter TT as it is
        out += c[i] * 2
    elif r1 == r2:   # same row: letter to the left
        out += m[r1*5 + (c1-1) % 5] + m[r2*5 + (c2-1) % 5]
    elif c1 == c2:   # same column: letter above
        out += m[(r1-1) % 5 * 5 + c1] + m[(r2-1) % 5 * 5 + c2]
    else:            # rectangle: other corner
        out += m[r1*5 + c2] + m[r2*5 + c1]
print(f'\nCiphertext:\n{msg}\n\nPlaintext:\n{out}')
