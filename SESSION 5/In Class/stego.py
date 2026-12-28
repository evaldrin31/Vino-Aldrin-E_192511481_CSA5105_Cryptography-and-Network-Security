# hides a message in the last bit of the blue values
# Vino Aldrin E, 192511481
from PIL import Image

def hide(src, dst, msg):
    img = Image.open(src).convert('RGB')
    px = img.load()
    bits = ''.join(f'{c:08b}' for c in msg.encode()) + '0' * 8
    for i, b in enumerate(bits):
        x, y = i % img.width, i // img.width
        r, g, bl = px[x, y]
        px[x, y] = (r, g, (bl & 254) | int(b))
    img.save(dst)

def read(src):
    img = Image.open(src).convert('RGB')
    px = img.load()
    out, i = b'', 0
    while True:
        v = 0
        for _ in range(8):
            v = v * 2 + (px[i % img.width, i // img.width][2] & 1)
            i += 1
        if v == 0:
            return out.decode()
        out += bytes([v])

hide('original.png', 'hidden.png', 'Meet in the lab at 5 PM')
print('Hidden message:', read('hidden.png'))
