"""Setup's side picture (setup_art.png in the project root): one of the fighter pictures the game itself draws
on the versus screen (menu_art.cpp's cut-outs, SAMS64_2_DUMP_ART), on Setup's dark colour with a soft red sun
behind (our own drawing). 760x1160 = Setup's 380x580 column at 2x.

    SAMS64_2_DUMP_ART=<dir> sams64_2.exe --headless --no-sound --frames 30 ...   (writes picture_00..12.bmp)
    python tools/make_setup_art.py <dir>/picture_08.bmp setup_art.png 1000 0     (Nakoruru, as shipped)
"""
import sys
from PIL import Image, ImageDraw, ImageFilter
import numpy as np
import struct
d = open(sys.argv[1], 'rb').read()
bw, bh = struct.unpack_from('<ii', d, 18)
px = np.frombuffer(d, np.uint8, offset=54).reshape(abs(bh), bw, 4)      # B G R A, top row first
src = Image.fromarray(px[:, :, [2, 1, 0, 3]].copy(), 'RGBA')
print(sys.argv[1], 'alpha', np.unique(px[:, :, 3])[:4], (px[:, :, 3] == 0).mean())
cut = src
alpha = src.getchannel('A')
cut = cut.crop(alpha.getbbox())
W, H = 760, 1160
im = Image.new('RGBA', (W, H), (0x12, 0x13, 0x1A, 255))
cx, cy, r = 400, 440, 290
glow = Image.new('RGBA', (W, H), (0, 0, 0, 0))
ImageDraw.Draw(glow).ellipse((cx - r - 70, cy - r - 70, cx + r + 70, cy + r + 70), fill=(0x8A, 0x1A, 0x1A, 90))
im.alpha_composite(glow.filter(ImageFilter.GaussianBlur(55)))
sun = Image.new('RGBA', (W, H), (0, 0, 0, 0))
ImageDraw.Draw(sun).ellipse((cx - r, cy - r, cx + r, cy + r), fill=(0x8A, 0x1A, 0x1A, 255))
im.alpha_composite(sun.filter(ImageFilter.GaussianBlur(6)))
k = float(sys.argv[3]) / cut.height
# pixel art: doubled sharply first, then smoothed to size, so edges stay crisp but not blocky
s2 = cut.resize((cut.width * 2, cut.height * 2), Image.NEAREST).resize((round(cut.width * k), round(cut.height * k)), Image.LANCZOS)
x = (W - s2.width) // 2 + int(sys.argv[4]) if len(sys.argv) > 4 else (W - s2.width) // 2
y = H - s2.height - 60
sh = Image.new('RGBA', (W, H), (0, 0, 0, 0))
ImageDraw.Draw(sh).ellipse((x + 20, y + s2.height - 26, x + s2.width - 10, y + s2.height + 26), fill=(0, 0, 0, 170))
im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
im.alpha_composite(s2, (x, y))
im.convert('RGB').save(sys.argv[2])
