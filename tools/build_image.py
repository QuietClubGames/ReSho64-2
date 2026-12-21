"""Build the Samurai Shodown 64: Warriors Rage program images from the ROM set.

Usage: build_image.py <roms dir> <work dir>

Writes into <work dir>:
  sams64_2_program_be.bin     the 32 MB cart program (005pr01a..08a), big-endian
  sams64_2_ram_80000000.bin   main RAM 0x80000000-0x802FFFFF as the game's own loader leaves it:
                            this is what gets recompiled (code) and searched for jump tables

How the game gets into RAM (like Samurai Shodown 64, a loader of the game's own, but a new layout):
  - The BIOS copies only a 4 KB loader: cart 0x200 -> RAM 0x1000 (header +0x50/+0x54/+0x58),
    and jumps to header +0x5C = 0x80001000 (sp = 0x80008000, gp = 0x802F7FD8).
  - The loader tests RAM, then copies two blocks from the cart (through 0xA4000000):
        cart 0x000510 -> 0x802F2B10   0x00B040 bytes   small data (gp-relative)
        cart 0x00B550 -> 0x80100000   0x0C7130 bytes   the game's code (0x80100000-~0x8019ED00), then data
    writes "lui k0,0x8010; ori; jr k0" stubs at the CPU's vectors 0x80000000/0x80/0x180 and 0x80000800
    (every exception goes to the game's handler at 0x80100000), clears 0x80200000-0x802F2B03 and
    calls main through the pointer at gp+0x3248 (0x8011D130).
The block list is read out of the loader's own instructions and checked against the list
above, so a different revision of the game fails here instead of producing a wrong image.
"""
import os, struct, sys

roms, work = sys.argv[1], sys.argv[2]
EXPECT = [(0x000510, 0x802F2B10, 0x00B040), (0x00B550, 0x80100000, 0x0C7130)]
RAM_IMAGE_SIZE = 0x300000


def interleave(lo_path, hi_path):
    a = open(lo_path, 'rb').read()
    b = open(hi_path, 'rb').read()
    il = bytearray(len(a) * 2)
    for i in range(0, len(a), 2):
        il[i * 2:i * 2 + 2] = a[i:i + 2]
        il[i * 2 + 2:i * 2 + 4] = b[i:i + 2]
    n = len(il) // 4
    return struct.pack('>%dI' % n, *struct.unpack('<%dI' % n, il))


d = os.path.join(roms, 'sams64_2')
be = b''.join(interleave(os.path.join(d, '005pr%02da.%d' % (p, 80 + p)), os.path.join(d, '005pr%02da.%d' % (p + 1, 81 + p)))
             for p in (1, 3, 5, 7))
if be[0x60:0x6E] != b'HYPER NEOGEO64':
    sys.exit('this does not look like a Hyper Neo Geo 64 program')
src, dst, words, entry = struct.unpack('>4I', be[0x50:0x60])
if (src, dst, words, entry) != (0x04000200, 0x00001000, 0x400, 0x80001000):
    sys.exit('unexpected cart header: %08X %08X %08X %08X' % (src, dst, words, entry))

# Read the loader's copies: each is "lui/ori a1 = 0xA4xxxxxx (source); lui/ori a0 = dest; lui/ori v1 = bytes".
loader = be[0x200:0x1200]
reg, found, cur = {}, [], {}
for i in range(0, 0x230, 4):
    x = struct.unpack('>I', loader[i:i + 4])[0]
    op, rs, rt, imm = x >> 26, (x >> 21) & 31, (x >> 16) & 31, x & 0xFFFF
    if op == 15:
        reg[rt] = imm << 16
    elif op in (9, 13) and rs == rt and rs in reg:
        v = (reg.pop(rs) + (imm - 0x10000 if (op == 9 and imm & 0x8000) else imm)) & 0xFFFFFFFF if op == 9 else reg.pop(rs) | imm
        if (v >> 24) == 0xA4:
            cur = {'src': v & 0x00FFFFFF}
        elif 'src' in cur and 'dst' not in cur and (v >> 28) == 8:
            cur['dst'] = v
        elif 'dst' in cur and v < 0x01000000:
            found.append((cur['src'], cur['dst'], v))
            cur = {}
blocks = []
for s, a, n in found:
    # the first copy is written "a2 = source, a1 = dest, a0 = bytes"; put it in the same order
    blocks.append((s, a, n))
if sorted(blocks) != sorted(EXPECT):
    print('loader copies found:', ['%06X->%08X+%X' % b for b in blocks])
    if set(EXPECT) - set(blocks):
        sys.exit('the loader does not match the revision this project was made for')
blocks = EXPECT

ram = bytearray(RAM_IMAGE_SIZE)
ram[0x1000:0x2000] = be[0x200:0x1200]                      # the BIOS's copy of the loader
for s, a, n in blocks:
    ram[a - 0x80000000:a - 0x80000000 + n] = be[s:s + n]
# The loader's exception stubs: 5 words from loader+0x2E0 at 0x0/0x80/0x180, and 10 halfwords from
# loader+0x2F8 at 0x800 with the handler's address put into its lui/ori.
stub = be[0x200 + 0x2E0:0x200 + 0x2E0 + 20]
for v in (0x000, 0x080, 0x180):
    ram[v:v + 20] = stub
ram[0x800:0x814] = be[0x200 + 0x2F8:0x200 + 0x2F8 + 20]
ram[0x806:0x808] = b'\x80\x10'
ram[0x80A:0x80C] = b'\x00\x00'

os.makedirs(work, exist_ok=True)
open(os.path.join(work, 'sams64_2_program_be.bin'), 'wb').write(be)
open(os.path.join(work, 'sams64_2_ram_80000000.bin'), 'wb').write(ram)
print('program %d MB; RAM image %d MB; blocks: %s' % (len(be) >> 20, len(ram) >> 20,
      ', '.join('%06X->%08X+%X' % b for b in blocks)))
