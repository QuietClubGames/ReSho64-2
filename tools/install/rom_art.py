"""The game's icon, made by Setup on the player's PC from their own ROMs (nothing here holds any artwork).

The new game is run once, headless, from power on with a coin put in at frame 1700, and saves frame 1800:
the title screen, the Warriors Rage logo over a painted background (build_from_rom.py, make_rom_icon). The
logo has a thin white outline all round, so everything outside that outline is taken away (a flood fill from
the edges of the logo's box), then the small enclosed bits of background between the letters, the TM and the
Samurai Shodown 64 badge. What is left is set in the middle of a black square and made into the icon of the
game (its exe, and so its shortcuts). Plain Python only: Setup's trimmed Python has no imaging library.
(From ReBusters 2nd's rom_art.py; the cut-out is ReSho 64 2's own.)

    rom_art.py <title.bmp> <out.ico>      (for trying it by hand)
"""
import struct
import sys
import zlib

ICON_SIZES = (256, 48, 32, 24, 16)
TITLE_FRAME = 1800
COIN_FRAME = 1700              # the title only shows once a coin is in
# The logo on the 512x448 title picture: x 0-424, y 8-391 holds "Warriors Rage", the badge and the TM; the
# painted face and the copyright line are to the right and below.
LOGO = (0, 8, 425, 384)        # x, y, w, h
BADGE = (0, 296, 100, 96)      # the Samurai Shodown 64 badge and its drips (left out)
TM = (92, 360, 30, 22)


def read_bmp(path):
    """(width, height, rows of (r, g, b) tuples, top row first) of a 24- or 32-bit BMP."""
    d = open(path, "rb").read()
    if d[:2] != b"BM":
        raise ValueError("not a BMP")
    off = struct.unpack_from("<I", d, 10)[0]
    w, h = struct.unpack_from("<ii", d, 18)
    bpp = struct.unpack_from("<H", d, 28)[0]
    if bpp not in (24, 32):
        raise ValueError("BMP is %d-bit" % bpp)
    step = bpp // 8
    stride = (w * step + 3) & ~3
    rows = []
    for y in range(abs(h)):
        src = y if h < 0 else abs(h) - 1 - y
        base = off + src * stride
        rows.append([(d[base + x * step + 2], d[base + x * step + 1], d[base + x * step]) for x in range(w)])
    return w, abs(h), rows


def crop(rows, x, y, w, h):
    return [r[x:x + w] for r in rows[y:y + h]]


def resize(rows, n):
    """Square picture -> n x n, averaging the source pixels under each new one (good for shrinking)."""
    src = len(rows)
    out = []
    for oy in range(n):
        y0, y1 = oy * src // n, max(oy * src // n + 1, (oy + 1) * src // n)
        line = []
        for ox in range(n):
            x0, x1 = ox * src // n, max(ox * src // n + 1, (ox + 1) * src // n)
            r = g = b = 0
            for yy in range(y0, y1):
                row = rows[yy]
                for xx in range(x0, x1):
                    p = row[xx]
                    r += p[0]; g += p[1]; b += p[2]
            c = (y1 - y0) * (x1 - x0)
            line.append((r // c, g // c, b // c))
        out.append(line)
    return out


def png_bytes(rows):
    """An RGBA PNG of the picture, with its corners rounded off (the icon's shape)."""
    n = len(rows)
    rad = max(2, n * 3 // 16)
    raw = bytearray()
    for y, row in enumerate(rows):
        raw.append(0)
        for x, (r, g, b) in enumerate(row):
            a = 255
            cx = rad - x if x < rad else x - (n - 1 - rad) if x > n - 1 - rad else 0
            cy = rad - y if y < rad else y - (n - 1 - rad) if y > n - 1 - rad else 0
            if cx > 0 and cy > 0:
                dist = (cx * cx + cy * cy) ** 0.5
                a = 0 if dist > rad + 0.5 else 255 if dist < rad - 0.5 else int(255 * (rad + 0.5 - dist))
            raw += bytes((r, g, b, a))

    def chunk(t, data):
        return struct.pack(">I", len(data)) + t + data + struct.pack(">I", zlib.crc32(t + data) & 0xFFFFFFFF)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", n, n, 8, 6, 0, 0, 0)) +
            chunk(b"IDAT", zlib.compress(bytes(raw), 9)) + chunk(b"IEND", b""))


def write_ico(pictures, path):
    """pictures: {size: PNG bytes}. Windows Vista and later read PNG images inside an .ico."""
    sizes = sorted(pictures, reverse=True)
    head = struct.pack("<HHH", 0, 1, len(sizes))
    off = 6 + 16 * len(sizes)
    entries, data = b"", b""
    for s in sizes:
        png = pictures[s]
        entries += struct.pack("<BBBBHHII", s % 256, s % 256, 0, 0, 1, 32, len(png), off + len(data))
        data += png
    with open(path, "wb") as f:
        f.write(head + entries + data)


def is_white(p):
    return min(p) >= 200 and max(p) - min(p) < 60


def regions(w, h, inside):
    """Connected areas (4-way) of the pixels where inside(x, y) is true, as lists of (x, y)."""
    seen = [[False] * w for _ in range(h)]
    for y0 in range(h):
        for x0 in range(w):
            if seen[y0][x0] or not inside(x0, y0):
                continue
            seen[y0][x0] = True
            area, todo = [], [(x0, y0)]
            while todo:
                x, y = todo.pop()
                area.append((x, y))
                for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                    if 0 <= nx < w and 0 <= ny < h and not seen[ny][nx] and inside(nx, ny):
                        seen[ny][nx] = True
                        todo.append((nx, ny))
            yield area


def cut_logo(rows):
    """The logo from the title picture on black: (w, h, rows)."""
    x0, y0, lw, lh = LOGO
    pic = crop(rows, x0, y0, lw, lh)
    back = [[False] * lw for _ in range(lh)]
    edge = lambda x, y: x in (0, lw - 1) or y in (0, lh - 1)
    for area in regions(lw, lh, lambda x, y: not is_white(pic[y][x])):
        if any(edge(x, y) for x, y in area):
            for x, y in area:
                back[y][x] = True
    seen = [pic[y][x] for y in range(0, lh, 3) for x in range(0, lw, 3) if back[y][x]]
    if len(seen) < lw * lh // 30:
        raise ValueError("no background found round the logo")
    mean = [sum(p[i] for p in seen) / len(seen) for i in range(3)]
    # what is left: the letters (fire inside a white outline) and small closed-in bits of background
    for area in regions(lw, lh, lambda x, y: not back[y][x] and not is_white(pic[y][x])):
        if len(area) >= 4000:
            continue
        m = [sum(pic[y][x][i] for x, y in area) / len(area) for i in range(3)]
        if sum(abs(m[i] - mean[i]) for i in range(3)) < 90 or len(area) < 12 or (m[2] > 90 and len(area) < 1000):
            for x, y in area:
                back[y][x] = True
    for bx, by, bw, bh in (BADGE, TM):
        for y in range(by - y0, min(lh, by - y0 + bh)):
            for x in range(bx - x0, min(lw, bx - x0 + bw)):
                back[y][x] = True
    out = [[(0, 0, 0) if back[y][x] else pic[y][x] for x in range(lw)] for y in range(lh)]
    lit = sum(1 for y in range(lh) for x in range(lw) if not back[y][x])
    if lit < lw * lh // 6:                     # not the title screen (the letters cover about a third of the box)
        raise ValueError("no logo in the title picture (%d pixels)" % lit)
    return lw, lh, out


def icon_from_title(title_bmp, ico_path):
    w, h, rows = read_bmp(title_bmp)
    if (w, h) != (512, 448):
        raise ValueError("the title picture is %dx%d" % (w, h))
    lw, lh, logo = cut_logo(rows)
    side = max(lw, lh) + 24                    # the logo in the middle of a black square, a little room round it
    square = [[(0, 0, 0)] * side for _ in range(side)]
    ox, oy = (side - lw) // 2, (side - lh) // 2
    for yy in range(lh):
        square[oy + yy][ox:ox + lw] = logo[yy]
    big = resize(square, 256)
    pictures = {256: png_bytes(big)}
    for n in ICON_SIZES[1:]:
        pictures[n] = png_bytes(resize(big, n))
    write_ico(pictures, ico_path)


if __name__ == "__main__":
    icon_from_title(sys.argv[1], sys.argv[2])
    print("wrote", sys.argv[2])
