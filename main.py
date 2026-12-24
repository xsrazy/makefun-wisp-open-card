import os, struct, zlib
W = H = 1024
px = bytearray(W * H * 3)
GREEN = (16, 48, 35); DEEP = (10, 34, 25); IVORY = (246, 241, 226)
GOLD = (190, 158, 92); PALE = (216, 192, 138); SAGE = (232, 234, 216)
INK = (24, 54, 40); MUTED = (105, 112, 92); WHITE = (252, 250, 240)
F = {
'A':[14,17,17,31,17,17,17],'B':[30,17,17,30,17,17,30],'C':[14,17,16,16,16,17,14],
'D':[28,18,17,17,17,18,28],'E':[31,16,16,30,16,16,31],'F':[31,16,16,30,16,16,16],
'G':[14,17,16,23,17,17,15],'H':[17,17,17,31,17,17,17],'I':[14,4,4,4,4,4,14],
'J':[7,2,2,2,2,18,12],'K':[17,18,20,24,20,18,17],'L':[16,16,16,16,16,16,31],
'M':[17,27,21,21,17,17,17],'N':[17,25,21,19,17,17,17],'O':[14,17,17,17,17,17,14],
'P':[30,17,17,30,16,16,16],'Q':[14,17,17,17,21,18,13],'R':[30,17,17,30,20,18,17],
'S':[15,16,16,14,1,1,30],'T':[31,4,4,4,4,4,4],'U':[17,17,17,17,17,17,14],
'V':[17,17,17,17,17,10,4],'W':[17,17,17,21,21,27,17],'X':[17,10,4,4,4,10,17],
'Y':[17,10,4,4,4,4,4],'Z':[31,1,2,4,8,16,31],'0':[14,17,19,21,25,17,14],
'1':[4,12,4,4,4,4,14],'2':[14,17,1,2,4,8,31],'3':[31,2,4,2,1,17,14],
'4':[2,6,10,18,31,2,2],'5':[31,16,30,1,1,17,14],'6':[6,8,16,30,17,17,14],
'7':[31,1,2,4,4,4,4],'8':[14,17,17,14,17,17,14],'9':[14,17,17,15,1,2,12],
'/':[1,1,2,4,8,16,16],'.':[0,0,0,0,0,12,12],',':[0,0,0,0,12,4,8],
':':[0,12,12,0,12,12,0],'-':[0,0,0,31,0,0,0],"'":[4,4,8,0,0,0,0],
'+':[0,4,4,31,4,4,0],'#':[10,10,31,10,31,10,10],' ':[0,0,0,0,0,0,0]}
def rect(x, y, w, h, c):
    x0, y0 = max(0, int(round(x))), max(0, int(round(y)))
    x1, y1 = min(W, int(round(x + w))), min(H, int(round(y + h)))
    row = bytes(c) * max(0, x1 - x0)
    for yy in range(y0, y1):
        i = (yy * W + x0) * 3; px[i:i + len(row)] = row
def frame(x, y, w, h, c, t=2):
    rect(x, y, w, t, c); rect(x, y + h - t, w, t, c)
    rect(x, y, t, h, c); rect(x + w - t, y, t, h, c)
def circle(cx, cy, r, c, ring=0):
    for yy in range(int(cy - r), int(cy + r) + 1):
        for xx in range(int(cx - r), int(cx + r) + 1):
            d = (xx - cx) ** 2 + (yy - cy) ** 2
            if d <= r * r and (not ring or d >= (r - ring) ** 2): rect(xx, yy, 1, 1, c)
def diamond(cx, cy, r, c):
    for yy in range(-r, r + 1):
        w = r - abs(yy); rect(cx - w, cy + yy, 2 * w + 1, 1, c)
def dims(ch, s):
    if ch == ' ': return 3.6 * s, 7 * s
    return (4.1 * s, 5.1 * s) if ch.islower() else (5 * s, 7 * s)
def text_w(t, s, track=0):
    return sum(dims(c, s)[0] + s * 0.95 + track for c in t) - s * 0.95 - track
def text(x, y, t, s, c, align='l', track=0):
    if align == 'c': x -= text_w(t, s, track) / 2
    if align == 'r': x -= text_w(t, s, track)
    for ch in t:
        gw, gh = dims(ch, s); gy = y + (7 * s - gh)
        for r, bits in enumerate(F.get(ch.upper(), F[' '])):
            for col in range(5):
                if bits >> (4 - col) & 1:
                    rect(x + col * gw / 5, gy + r * gh / 7, gw / 5 + 0.6, gh / 7 + 0.6, c)
        x += gw + s * 0.95 + track
for yy in range(H):
    t = yy / H
    rect(0, yy, W, 1, tuple(int(DEEP[i] + (GREEN[i] - DEEP[i]) * (1 - abs(t - .45))) for i in range(3)))
circle(512, 512, 470, (22, 62, 45), 2); circle(512, 512, 438, (20, 56, 41), 1)
rect(48, 48, 928, 928, IVORY); frame(48, 48, 928, 928, GOLD, 3); frame(62, 62, 900, 900, PALE, 1)
for cx, cy in [(92, 92), (932, 92), (92, 932), (932, 932)]: diamond(cx, cy, 7, GOLD)
text(512, 84, 'WISP OPEN', 4, GOLD, 'c', 7)
text(512, 126, 'THE ART OF THE ROUND', 6.4, INK, 'c', 1)
text(512, 184, 'Every Stroke Has a Story', 3.3, MUTED, 'c', 1)
rect(190, 232, 280, 2, PALE); rect(554, 232, 280, 2, PALE); diamond(512, 233, 8, GOLD)
text(512, 252, 'OFFICIAL PLAYER SCORECARD', 2.7, GOLD, 'c', 4)
text(96, 296, 'PLAYER', 2.2, MUTED, 'l', 3)
text(96, 320, 'BabunyaXsrazy', 4.4, INK)
text(928, 296, 'DATE', 2.2, MUTED, 'r', 3)
text(928, 322, '24 December 2026', 3.2, INK, 'r')
rect(88, 376, 848, 66, GREEN); frame(88, 376, 848, 66, GOLD, 2)
text(512, 401, '10/10  -  3197 bytes  -  par 3540  -  343 under par  -  rank 12 of 21', 2.1, WHITE, 'c')
holes = [('Add what you can', 114, 170), ('Fizz by the rules', 270, 234),
('Letter count', 189, 227), ('Look and say', 192, 250), ('Roman sum', 368, 406),
('Number spiral', 397, 238), ('Game of life', 419, 511), ('Prime factors', 208, 315),
('The way out', 614, 596), ('The calculator', 426, 593)]
text(118, 466, '#', 2.5, GOLD); text(168, 466, 'CHALLENGE', 2.5, GOLD, 'l', 2)
text(718, 466, 'BYTES', 2.5, GOLD, 'r', 2); text(812, 466, 'PAR', 2.5, GOLD, 'r', 2)
text(916, 466, 'DIFF', 2.5, GOLD, 'r', 2); rect(88, 492, 848, 2, GOLD)
for i, (name, b, p) in enumerate(holes):
    y = 500 + i * 37
    if i % 2 == 0: rect(88, y, 848, 37, SAGE)
    text(132, y + 9, str(i + 1), 2.6, MUTED, 'r')
    text(168, y + 9, name, 2.8, INK)
    text(718, y + 9, str(b), 2.8, INK, 'r'); text(812, y + 9, str(p), 2.8, MUTED, 'r')
    d = b - p; text(916, y + 9, ('+' if d > 0 else '') + str(d), 2.8, GOLD if d > 0 else INK, 'r')
rect(88, 870, 848, 48, GREEN); frame(88, 870, 848, 48, GOLD, 2)
text(168, 883, 'TOTAL', 3, WHITE, 'l', 3)
text(718, 883, '3197', 3, WHITE, 'r'); text(812, 883, '3540', 3, PALE, 'r')
text(916, 883, '-343', 3, WHITE, 'r')
diamond(512, 932, 5, GOLD)
text(512, 942, 'WISP OPEN', 2, MUTED, 'c', 5)
raw = b''.join(b'\x00' + bytes(px[y * W * 3:(y + 1) * W * 3]) for y in range(H))
def chunk(kind, data):
    return struct.pack('>I', len(data)) + kind + data + struct.pack('>I', zlib.crc32(kind + data) & 0xffffffff)
png = (b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', struct.pack('>IIBBBBB', W, H, 8, 2, 0, 0, 0))
       + chunk(b'IDAT', zlib.compress(raw, 9)) + chunk(b'IEND', b''))
out = '/output/entry.png' if os.path.isdir('/output') else './entry.png'
with open(out, 'wb') as fh: fh.write(png)
os.chmod(out, 0o644)
