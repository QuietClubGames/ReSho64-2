# ReSho 64 2: working notes

The project diary for the Samurai Shodown 64: Warriors Rage recomp: what was found, how, and what is still
open. The board-level background is in the sister projects' diaries: `D:\Buriki\NOTES.md` (most of the
hardware), `D:\SamSho 64\NOTES.md` (the first Samurai Shodown 64, which this tree is copied from) and
`D:\Fatal Fury Wild Ambition\NOTES.md` (the 64 MB tile layout, and the newest fixes).

## 2026-12-15: start

### What the project is

Same kind of PC version as ReBuriki, ReSho 64 and ReFury: N64Recomp translates the game's VR4300 code, the
runtime stands in for the HNG64 board (ports of MAME's driver), the D3D11 front end gives the pause menu,
enhanced 3D, widescreen, controls, save states and rollback netplay, and `Setup.exe` builds the game on the
player's PC from their own `sams64_2.zip` and `hng64.zip`. The owner named it **ReSho 64 2** (file names
`ReSho64-2`) and wants the same features as ReFury and ReSho 64. This is the Warriors Rage recomp promised
on GitHub (ReSho64 #5).

Owner's rule for now: **test runs are silent** (headless, no sound, no window).

### How the tree was made

Copied from `D:\SamSho 64` (the files `git ls-files` lists, minus its `mash*.txt` test scripts): the same
series, the same loader design and the same 3D vertex layout. `third_party` is a folder link to
`D:\Buriki\third_party`.

- Names: `product.h` and `tools/install/product.py` say ReSho 64 2 / Samurai Shodown 64: Warriors Rage /
  `sams64_2`, version 0.0.1. Every `sams64` became `sams64_2`, every `SAMS64_` environment variable
  `SAMS64_2_`, `recomp/sams64.toml` is `recomp/sams64_2.toml`. Netplay build string "ReSho64-2 netplay 1".
- ROM loading follows MAME's `ROM_START(sams64_2)`: a **32 MB program** (eight chips, `hw.cpp`,
  `tools/build_image.py`), 8 MB scroll and sprite chips in 64 MB regions as in fatfurwa (`video.cpp`), two
  banks of three vertex chips as in sams64 (`video3d.cpp`), four sound chips (`sound.cpp`). The installer's
  checksum table (`build_from_rom.py`) lists the 38 files the game reads.
- SamSho 64-only data emptied (explanations kept): `tools/data/functions_game.txt` (then refilled by Ghidra),
  `tools/extra_functions.txt`, `tools/manual_jump_tables.txt`, `tools/widescreen_choices.txt`,
  `tools/widescreen_moments.txt`, `recomp/runtime/wide_kinds.inc` (one dummy entry). The BIOS lists stay.

### How the game gets into RAM

The same idea as SamSho 64 (the BIOS copies a 4 KB loader, cart 0x200 -> 0x80001000) but a new layout
(`tools/build_image.py` checks it against the loader's own instructions):

    cart 0x000510 -> 0x802F2B10   0x00B040 bytes   small data (gp = 0x802F7FD8)
    cart 0x00B550 -> 0x80100000   0x0C7130 bytes   code 0x80100000-0x8019ECEC, then data

The loader points every CPU vector (0x80000000/80/180 and a stub at 0x80000800) at the game's exception
handler, 0x80100000, clears 0x80200000-0x802F2B03 and calls main, 0x8011D130 (pointer at gp+0x3248).
The handler does the same as SamSho 64's: level from 0xBF701104 kept at 0x80000478, nesting bytes at
0x80000460, acknowledge on 0xBF70111C, handler table at 0x80000400. So `hw.cpp`'s interrupt delivery is
unchanged except the return address (0x80100128).

### Translation

- Ghidra: 3283 functions in 0x80001000-0x800012E0 and 0x80100000-0x8019ECF0 (`sections.py`,
  `build_recomp.ps1`).
- Hand-written (`kernel.cpp`, ignored in the toml): 80100000 (exception handler, empty stand-in),
  80100D3C (the crash screen: reads the FPU's implementation register; the stand-in prints `[crash]` and
  quits), 80107A30 (TLB write, same as SamSho 64's 800C9F90), 80107AB8 / 80107ADC / 80107B3C / 80107B80 /
  80107BC4 (cache mode and flushes).
- The game uses `lwu`, which SamSho 64 didn't: `MEM_WU` added to `recomp_mem_section.txt`.
- N64Recomp notes two "indirect tail calls" (func_8010F018, func_8010FB38): not hit so far; check if a run
  ever stops with "indirect call to ...".

### First runs (headless, Japanese BIOS)

- 2400 frames: hardware check, warning, Hyper Neo Geo 64 logo, SNK logo, Insert Coin, the attract intro.
- Coin at 1700, start at 1800, A every 200 frames: title (Asura Zanmaden), character select, the story
  text, then a fight (Asura vs Gaoh on the bridge stage) to frame 5400, with health bars, timer,
  fireworks, hits and blood. No crash, no unknown function.

## 2026-12-15 (later): the copied features reconnected; against MAME

### Save states and online play

- `SAMS64_2_LOGVBL` in a fight: frames end in `func_8010046C`, `func_80102018` or `func_80102088`, all at
  stack 0x80007F68 (SamSho 64: 0x80003F18). `netplay.cpp` `WAIT_SP` = 0x80007F68.
- Because frames end in three places, `SAMS64_2_SAVETEST=3550,8,60,loop` skips most cycles (it only loads
  where the frame ended at the same place); the 8 that ran were all identical. Online play only rolls
  back to a state saved at the same place, so this is fine there:
- `python tools/netplay_test.py --frames 5000 --sim "40,10,2"`: **PASS** (host, joiner and an ordinary
  run end with the same RAM; 73 of 73 memory checks the same; 240 / 356 rollbacks).

### Arcade options

The Test menu changes a value with A (not the stick), and the game saves only when the Test menu is left
altogether (main menu EXIT). `tools/testmenu.py` with that path (`g_x0`..`g_x7`, `c_free`, `c_vs`) gave:

| nvram | Test menu | values |
|---|---|---|
| 0x350F | 1 COIN VS | 0 off, 1 on |
| 0x3517 | COIN/CREDIT > VS MODE | 0 off, 1 on (also changes 0x352B, a coin rate) |
| 0x351B | COIN/CREDIT > FREEPLAY | 0 off, 1 on |
| 0x3547 / 0x354B | MATCH COUNT (CPU) / (VS) | 0 = 1 match ... (default 1) |
| 0x354F | DIFFICULTY | 0 easy ... 3 hardest |
| 0x3553 | VIOLENCE | 0 = level 1 ... 2 = level 3 |
| 0x3557 | CONTINUE | 0 off, 1 on |
| 0x355B and 0x355F | LANGUAGE | 0 Japanese, 1 English (left to the Test menu) |
| 0x3563 | DEMO SOUND | 0 off, 1 on |

- The block 0x350C-0x3563 is kept twice (second copy at +0x58) with a checksum byte at 0x35BF: the low
  byte of the sum of the first copy's bytes. The save memory starts with "S2 JPN-M 001" at 0x2000.
- `tools/optram.py`: the game loads the block into RAM at **0x802423A0** at power on and works from it.
  `hw.cpp` writes RAM and both nvram copies and redoes the checksum. Ready = good checksum and the RAM copy
  equal to the nvram's.
- No CREDIT (show the credit count) option in this game: the menu row is gone.
- Checked: a fresh save memory gets violence level 3 from the front end (both copies and the checksum
  right), the next boot loads it (RAM 2), and the menu's SYSTEM page shows the game's values.

### Menu art

- Each fighter picked in turn (14 headless runs); on the versus screen player 1's picture is palette bank 9,
  sequential 16x16 tiles in one, two or four blocks. Colours found in the program ROM 0x2000 apart from
  0x6AA000 (`SAMS64_2_PALBANKS=9` added to the sprite diagnostic). Most pictures are also in the game's
  sprite-picture table at ROM 0x803F1A (12-byte records `02 05 cols-1 rows-1 | 00 bank | x | y | tile`,
  real tile = bank << 16 | tile), but not all, so `menu_art.cpp` lists the 14 recipes.
- 14 pictures build (2026-12-19: the 8th added, see below). Before that, 13 built. The 8th fighter (index 7, the girl with the pink orb)
  is left out: the game draws her blended and smaller, and her colours were not found (palette RAM
  matched an empty block at 0x602000).
- The ROM's name lists are the first game's (Hanma, Galford...), so pictures are named by position.

### Against MAME (0.287, `-bios japan -video none -sound none`, Lua snapshots)

- The recomp is a constant **110 frames behind** MAME (MAME runs the BIOS's checks first).
- Start-up, warning, logos, the intro's story pictures and the how-to-play demo (3D fighters with the
  2D button panel) are **pixel for pixel identical** to MAME, every frame compared (frames 1100-8000).
- Regions: Japan, USA, Export and Korea BIOSes all boot and play a fight; USA adds a parental advisory
  screen; the three non-Japanese ones are in English (the opponent shows as "HANMA").
- Enhanced (Direct3D) and software pictures of a fight agree (hidden window, `--menu-test none`).

## 2026-12-15 (evening): widescreen

All checked silently (hidden window or headless, no sound), Japan BIOS unless said.

- **Fights only.** The 3D camera's window tells a fight (`video3d.cpp`), as in SamSho 64, but Warriors Rage keeps
  the lowered window set from the attract mode on, through the title, select and versus screens
  (`SAMS64_2_LOGWIN=1`, new: each new camera window with its frame). The sum top + bottom tells them apart: 152 on
  the versus screen (its fighters are 3D), 196-240 in fights and the attract demo's fights (12000 frames logged).
  A frame now counts as a fight only when a polygon is drawn through a window with a sum of 176 or more. After a
  round the winner's close-up slides the camera back to the flat screens' window (sum 0), so once a fight is on it
  goes on through any screen-sized window for as long as 3D keeps being drawn (no gap over 8 frames). Result:
  title, select, versus, story text and the stage intro close-up stay 4:3; the round-start flash, the fight, the
  winner's close-ups, the slow-motion last blow and the next stage's flash are wide.
- **Health bars** at the screen edges already worked with SamSho 64's layout rules: `SAMS64_2_SPRITES` now also
  prints each block as drawn (`[blk]`), and this game's display fits them (bars x 16-256 / 256-496 at lines 24-72,
  the clock across the middle, name plates and round boxes in the side columns to line 230, INSERT COIN at the top
  right).
- **Stage pieces at the sides: nothing to do.** The view record is at gp+0x3344 (0x80201290: distance 512 at +0x98,
  near 128 at +0x9C, top / bottom +0xA8 / +0xAC, left / right -238.7 / 238.7 at +0xB0 / +0xB4; found by looking for
  512.0 then 128.0 in a RAM dump). The tests that read it (`func_80106640`, `func_80106998` and what it calls) are
  never called. `SAMS64_2_LOGMODELS` over a 6000-frame fight on two stages: every object that came or went between
  the 4:3 edge and the 16:9 edge was an effect or a swap between a piece's near and far models. So no wrapped test,
  and online play needs no fixed factor (SamSho 64's `NETPLAY_WIDE_CULL`). Not checked: 21:9, the other stages.
- **Full-screen pictures** (`SAMS64_2_WIDE2D`, a 12000-frame mash fight): the round-number emblem (a red disc with
  the number) and the EN GARDE sweep are the only real ones; the rest were effects crossing the edge. The emblem's
  red already covers the wide picture. The menu's SamSho 64 rows (sword clash, super move...) are gone; one row,
  **Fight flashes**, decides every picture (`hd3d.cpp` passes it for all kinds).
- **ReFury 0.1.15's lighter widescreen** ported (`video.cpp`, `wide_art.cpp`): edge strips in one pass instead of
  drawing every layer in full, nothing looked at when Fight flashes is Arcade 4:3, the big-sprite colour pass on all
  cores, the faster CRC. One fix of its own: blocks of mosaic that don't divide 8 (sizes 3, 5, 6: this game's round
  starts) made the left strip start inside a block; it now starts on one. `SAMS64_2_PROBE_CHECK=1` (strips against
  full draws), 12000-frame mash fight: **0 of 33,600 different** (352 before the fix).
- **Setup's preview pictures** (`tools/install/make_previews.py`) poked SamSho 64's addresses: now one fight with no
  pokes (Asura v Hanma), the select screen at 1950, the round-start flash at 3046 (moved to 3123 on 2026-12-16; Japan BIOS timing), the fight
  at 3300. Checked: 8 pictures, right moments.
- Online play after all this: `netplay_test.py --frames 5000 --sim "40,10,2"` **PASS**, fingerprint 32399A5D6EAD204F
  as before (the changes are picture-only).

## 2026-12-15 (night): release pieces (local only)

The owner said yes to the release pieces but **not to publishing on GitHub yet**: everything below is on
this PC only; nothing committed or pushed.

- **Icon** (`icon_art.png`, and Setup's own icon from it): Warriors Rage's title only shows once a coin is
  in (frame 1700 coin, title at 1800; without a coin the attract mode loops past it). The logo sits on a
  painted background, not black, so it is cut out by its thin white outline: flood fill from the edges of
  its box over everything not white, then small closed-in bits that look like the background (the holes
  of the letters), the TM and the SS64 badge removed. `rom_art.py` does the same in plain Python at install
  (`make_rom_icon` now puts a coin in), so the installed game's icon is made from the player's own ROMs.
- **Setup's side picture** (`setup_art.png`): Nakoruru from the versus-screen pictures (`menu_art.cpp`,
  `SAMS64_2_DUMP_ART`) on a red sun, by `tools/make_setup_art.py`. ReSho 64's Shiki picture and
  `shiki_art.png` are gone from this tree (ReSho 64 keeps them). Like ReSho 64's icon, these are made from
  the game's own art; the owner can swap in official artwork if they prefer.
- **README.md**, **docs/RELEASE_NOTES.md** (0.1.0) and the download's README.txt (`make_package.py`)
  written for Warriors Rage: buttons as the game's own how-to-play demo names them (A weak attack, B power
  attack, C special attack, D depth dodge), the menu as it is now (Fight flashes row, System page), the
  file names. `docs/images` has new screenshots, all made in a hidden window with no sound
  (`--hidden-window --set picture_shape=3 --set window_size=1`, and `--menu-test PAGE --menu-shot` for
  the menu; menu pictures need the normal speed, not `--no-throttle`, or they catch the menu sliding in).
- `LICENSE.md` says the tree comes from ReSho 64 and ReFury (both from ReBuriki). Version **0.1.0**.
- `python tools/install/make_package.py`: `dist/ReSho64-2-Setup.zip`, 79 MB (314 MB unpacked), 99 source
  files, no ROM data.
- Install test (unzipped to a clean folder, `Setup.exe /rom= /bios= /dest= /silent /noshortcuts /noregister`
  run from PowerShell: Git Bash turns `/dest=...` options into paths and Setup then quietly does nothing): exit 0,
  built in about 30 s, 8 preview pictures, icon "made from the title screen", 216 MB installed (the README.txt
  says about 220 MB). The first try made no icon: the icon run used the Japanese system ROM, whose title is the
  Samurai Spirits 2 logo, not Warriors Rage. `make_rom_icon` now uses `bios_us.bin` when the player has it
  (otherwise the plain icon, as before).

## 2026-12-16: play-test fixes (flashes, previews, the after-fight switch, speed)

The owner's first play of the installed 0.1.0: the Fight flashes previews all looked the same, some
switches between 4:3 and widescreen flashed, and asked to check the speed. All checked silently (hidden
window or headless, no sound).

- **Fight flashes previews were of nothing.** Setup took the "other" preview at frame 3046 (Japan BIOS), before
  any full-screen picture, so all four looked the same. The round start's full-screen pictures are screen-sized
  sprites (black with the red burst at 3056-3059, black / white with the big lettering and sword stroke at
  3122-3129; US BIOS: EN GARDE). `make_previews.py` now takes it at **3123**: Arcade 4:3 shows the stage at
  the sides, As drawn black to the edges, Stretched wider lettering. Menu shots of all four choices checked.
- **One-frame 4:3 white boxes in super moves.** Most of a super move's white flashes are the 3D switched off
  over a white background (wide already), but some frames are a 512x512 white sprite (sprite 10) with the move's
  fire (a second big sprite) crossing the right edge on ~100 lines, which failed the 90% rule in
  `stops_at_edges`: the white stayed a 4:3 box with the stage at the sides for a frame (Haohmaru's super, frame
  8058 of shots s6). `prepare_wide_2d`: a big sprite as wide as the screen and 3/4 as tall marks a full-screen
  picture, then cut at both edges on 48 lines is enough (`stops_at_both_edges`), and it is drawn again wider
  (TREAT_STRETCH) for every choice but Arcade 4:3 (reshaped as one picture it went over the health bars).
- **After a fight** the stage backdrop stays up with no 3D for ~1.5 s ("PLEASE WAIT"), then fades out. The
  30-frame hold ran out in the middle and the same picture jumped to a 4:3 box. hd3d `sides_drawn`: a wide frame
  with no 3D stays wide while the 64 columns beside the arcade picture are lit on a third of their samples (not
  black) and it doesn't brighten by more than 12 (a new screen). Now it goes 4:3 at brightness ~3, at the end
  of the fade. Per-frame wide log (`SAMS64_2_WIDE_LOG=file`, new) over 3 mash fights and the attract mode:
  no other wide/4:3 flips; each fight goes wide once (on the round-start white flash) and back once.
- **Left 4:3 on purpose:** the stage close-up before round one (the game draws a letterbox and the episode
  title box over the 4:3 area: forced wide, the stage shows around them), and the episode title's slit opening
  (3 frames). Their switch to wide is on the white flash, where it shows least.
- **Speed:** 59.43 Hz (`FRAME_HZ`, MAME's HNG64 rate, as ReFury and ReSho 64). The owner's own log (installed
  copy): 59.4 fps, 0-1 late frames per 10 s in 4:3 and widescreen. A 7000-frame hidden-window run of the O1
  test build: 120 s (117.8 expected), 59.4 fps.
- Compared with ReSho 64 and ReFury: the menu has every row that applies; ReSho 64's per-kind widescreen rows and
  credit counter are for pictures and an option this game doesn't have.
- New test switches: `SAMS64_2_WIDE_LOG=file`, `SAMS64_2_WIDE2D_DBG=1` (each layer's and the big sprites' edge
  test), `SAMS64_2_SIDES_DBG=1`.
- Online play: `netplay_test.py --frames 5000 --sim "40,10,2"` **PASS**, fingerprint 32399A5D6EAD204F as before.
- Help text of the Fight flashes row, README, release notes and README.txt no longer call it "the big round
  number" (the round-number disc is drawn wide by the game already). `docs/images/menu_widescreen.png` retaken.

## 2026-12-16 (later): hidden fighters investigated

The owner asked whether any locked characters can be unlocked. Their rule from ReSho 64: no unlock option unless
the character has everything a proper one has. All runs headless and silent; pictures in `work/hidden/`.

- **Input scripts:** `--input-script` needs `@` and a full path (the game runs in `recomp/`); a relative path is
  silently ignored ("can't read script file").
- **Fighter numbers:** the halfword at 0x80290E58 (player 1; 12-byte records from 0x80290E54, written by
  `func_801601C8`), copied to 0x802709CA when the fight loads. Set after the version screen (~frame 2500), not at
  the pick. The select cursor is 0x8026EC4F. Wheel (slot 0 = Asura, where the cursor starts, going right):
  15, 14, 3, 6, 5, 10, 0, random, 2, 1, 4, 7, 8, 9. So 13 fighters plus the random slot; **11, 12 and 13 are never
  offered**. No cursor-to-number table was found in memory (straight, or spaced 2-128 bytes).
- **Name list** at 0x801C5DA0 (last to first): Haoumaru, Nakoruru, Kibagami, Ukyo, Galford, Hanzo, Kazuki, Sougetsu,
  Hanma, Shiki, Rimururu, Yuga, Gandara, Asura, Taizan, Yuga2: the first game's list with additions, so it does not
  match this game's numbers.
- **Debug dips:** 16 pages here (labels from 0x801B0100, page records `{title, count, items}`, items 16 bytes
  `{mask, label, count, values}`). Dip 8 "for CHANGE CHR, MAIN": P1 CHARA (mask 03), P2 CHARA (0C), SP DEAD (10),
  MAIN JUMP (E0: normal / Issen Kiwami / ending). Dip 7 has ENDING (40). The dip bytes are save memory
  0x1F802010-0x1F80201F. Setting them in an nvram file did nothing (the settings checksum), poking live works:
  `tools/pokeshot.py name "1-14000:1F802017=01" ...`. Poking 0x80290E58 directly does not (it is rewritten).
- **What dip 8 gives** (14,000-frame mashed runs, Shura and Rasetsu, and versus on the player-2 side):

  | P1 CHARA | fighter (number) | result |
  |---|---|---|
  | 1 | Gandara (11), the huge purple brute | Fights, wins rounds and matches, next opponents come. Rasetsu: looks the same. Player 2 side (P2 CHARA 4): fights. |
  | 2 | Yuga (13), "壊帝" in the name, robed with a spear | Fights and wins rounds; lost then game over as usual. Rasetsu: the same. Player 2 side (8): fights. |
  | 3 | Yuga again (13, the label says a third form) | Fights; lost, continue, "これにて終了", then the attract loop (warning screen: normal, one boot only). Player 2 side (C): fights. |

  No errors or stops in any run. Number 12 was never reached (no dip value gives it; poking does not stick).
- **Gaps (against the owner's rule):** they are not on the select wheel and have no select or versus art (the
  versus screen shows whoever was picked); no separate Rasetsu version seen; mirror colours and endings not checked.
  Nothing found says the release meant players to unlock them (no select-screen code or nvram flag looked for in
  depth).
- **Not built:** no unlock option; waiting for the owner's decision.

### Deep search (same day): no secret way in

Correction to the above: 0x80290E58 and 0x802709CA are animation numbers that follow the fighter, not the
fighter itself. Found with a temporary `SAMS64_2_WATCHFN` switch (per-function-entry byte check in `hw.h`; it
names the function that changed a byte). The switch was removed again afterwards and the dev exe rebuilt in full.

- **The fighter words:** player 1 at gp+0x4888 = 0x802FC860, player 2 at 0x802FC864, set in `func_801394F8` when
  the version is confirmed: word = `func_80166B54(slot record word 0, version)`, a lookup in the table at
  0x801C03C0 (8 bytes an entry: Shura word, Rasetsu word). The slot records are at 0x801BC130 (52 bytes each,
  first word = entry number, then x, y, ...).
- **The table's entries:** 0-10 the regular fighters (Rasetsu = +16), 11 Asura (32/34), 12 (33/35), and five
  that no slot uses: 13 Gandara (12/28), 14 Yuga (11/27), 15 Rera / Nakoruru (29/30), 16 a white-haired
  bare-chested brawler (36/36), 17 the wolf (13/13). Wheel slots 0-12 hold entries 2,1,4,7,8,9,11,12,3,6,5,10,0;
  slot 13 is random; record 14 (entry 14, x/y 0, -3s) is never reached.
- **Forced right after the game sets the word** (poke `2706-2709:802FC860=000000NN`): 12 Gandara, 29 Rera,
  30 Nakoruru and 36 the brawler all fight through 10,000 frames; 13 (the wolf) stops the game (read from
  0x00000024 in `func_8010EC38`).
- **Everything that can set the word:**
  - the select screen: the cursor (0x158 of the select work, copied to 0x14C) moves only by left/right, kept to
    0-13 (`func_8013BF68`, 0x8013C90C-0x8013CA98), with no other input checked. The random slot picks
    `rand % 13`, so only the 13 normal fighters. The start slot is 6 (Asura), or 1 with debug dip 7 bit 80.
    The time-out pick (`func_8013A80C`) goes through 0x801B3838 and the cursor clamp, so normal fighters only.
  - debug dip 8 P1/P2 CHARA (save memory 0x1F802017, its copy 0x80242397, read at 0x80139604): 1 = 12
    Gandara, 2 = 11 or 27 Yuga (by version), 3 = 28.
  - the attract demo (`func_8015C568`, words from 0x80242408 / 0x80242450, settings after the dips).
  - clearing to 0 (`func_8013E5EC`, `func_80145150`).
  There is no button code, no unlock flag and no counter: **the hidden characters were never meant to be
  playable in the arcade release**; only the developers' debug switch reaches any of them.

## 2026-12-17: final checks before release (all silent, nothing published)

Seven checks on the package as a stranger would get it, run headless or in a hidden window with no sound. The
owner's installed copy was left alone.

### Results

1. **Fresh install: pass.** The zip unpacked into an empty folder, `Setup.exe` silent
   (`"/rom=…" "/bios=…" "/dest=…" /silent /noshortcuts /noregister`, each argument quoted from PowerShell): exit 0 in
   40 s (57 s for the rebuilt package, see below), icon from the title screen, 8 previews, 216 MB; the new exe ran
   3,000 frames headless with a clean log.
2. **Bad files: pass.** Not a zip → "can't be read as a zip file. Is the download complete?"; another game's zip →
   "is not Samurai Shodown 64: Warriors Rage. Choose the MAME set sams64_2.zip…"; an old hng64 BIOS zip without
   `tmp87ph40an.bin` → names the file and asks for a recent set; a chip missing or corrupted → "1 of the 38 files it
   must hold is missing or different (the first is …)" (the is/are grammar fixed in `build_from_rom.py`);
   truncated zip → the not-a-zip message; a path that doesn't exist or a non-empty destination → exit 2. The two zips
   swapped still install (files are found by checksum). A failed install leaves only `setup.log`.
3. **Play-throughs: pass.** Three 36,000-frame headless mash runs on the fresh install (Shura, Rasetsu, two players)
   with coins and Start every so often: exit 0, 175–237 s, no FATAL / crash / indirect-call lines. The Rasetsu pick
   is real (coin 1700, Start 1800, A 2070, right 2250 on the version screen, A 2300: the name tag reads 羅刹). Two
   120,000-frame runs with the computer playing P1 (below) also exit 0.
4. **Widescreen on every stage: pass.** The whole game in a hidden 1920x1080 window and a 2124x896 (21:9) one, a
   picture every 500 frames: shrine by day, shrine at dusk, bridge at night, burning temple, Nakoruru's village,
   the rainy wasteland, Haohmaru's cave, the green cave, Yuga's flesh stage, the green temple, the throne room and the
   grey ending wasteland all fill the width with nothing cut off or stretched; 2D-only scenes (select, story text,
   THE END) keep their 4:3 picture with sides, by design. (The purple-night shrine seen later is the day shrine with
   another sky.)
5. **Settings: pass.** A `settings.ini` with every value changed shows on every menu page (hidden-window menu shots);
   `--menu-test "display@Display mode" --test-keys "610:right,625:esc"` with `SAMS64_2_TEST_SAVE=1` rewrote the file
   with the one change and everything else kept; `nvram.bin` round-trips (same hash, "[nvram] loaded").
6. **Package: pass.** 5,223 files, 314 MB unpacked / 79 MB zipped; no ROM, BIOS, bmp, wav or ini data (only Python's
   two `mypy.ini`); every licence in `LICENSE.md`'s table is in `licenses/`; every picture `README.md` and
   `docs/RELEASE_NOTES.md` name exists; version 0.1.0 everywhere.
7. **Feature comparison: pass, one fix.** Menu rows against ReSho 64: only its per-kind widescreen rows and credit
   counter are replaced by the one "Fight flashes" row; against ReFury: only Fatal-Fury-only rows are missing.
   Settings keys identical to ReSho 64. Found the Controls page still naming the buttons as in SamSho 64 ("weak
   slash / strong slash / kick / move around"): now "A weak attack / B power attack / C special attack / D dodge",
   with the same words in `controls.ini`'s header and the `fe_input.cpp` comments, as the game's own how-to-play
   demo names them.
8. **Frame rate: pass, with a caveat.** The fresh install ran 36,000 frames at real speed in a hidden 1592x896 window
   (`--hidden-window`, 16:9, enhanced, window size 2, no `--no-throttle`): 611 s, which is the arcade's 59.43 Hz;
   `[perf] 59.4 fps` in 45 of the 59 ten-second windows and 59.0–59.5 in 8 more, 0 late frames in 42 of them.
   One stretch of about 2.5 minutes (frames ~21,400–30,300) had 2–31 late frames per window, with the game's own
   time per frame up from 7 ms to 9–10 ms (one spike of 30 ms). During that run five `renight_t4` processes and
   Docker were each using a full core (53% total processor load), so that reads as contention, not the game. The
   owner's own 11-minute play of 2026-12-15 (the installed copy's log, visible window, 4:3) has 59.4 fps with 0 late
   frames in 62 of 68 windows and never more than 3. One more run on a quiet machine would settle it.

After the fixes: dev exe rebuilt (`-Fast`), package rebuilt with `make_package.py` (same 5,223-file list), a fresh
silent install from it passed (exit 0, 57 s), and the Controls page shows the new names.

### Computer-played ladder (how the whole game was reached)

`SAMS64_2_POKE="1-999999:1F802011=01;1-999999:1F802013=10"` (COM FLIP 1P: the AI plays player 1; 3 HIT DEATH) with
a script that presses Start every 200 frames and A every 70 (`scratchpad/play/ladder2.txt`) gets from power-on to
THE END in about 44,500 frames and then starts again from the title. Without 3 HIT DEATH it takes about twice as
long. The headless frames are the raw game picture; the same run in a hidden window gives the front end's picture.

Debug dips (save memory `0x1F802010` + page-1; the masks and names come from the game's own tables at
`0x801B1490`): dip 2 `COM FLIP 1P 01, COM FLIP 2P 02, LIFE MODE 0C (04 no death, 08 heal), AI TOOL 10, AI CHOICE 60`;
dip 3 `SPRITE 01, SCROLL 02, KYOKUGEN 04, START DEMO 08, BACK DEMO 30, FIELD CHANGE 40, STAGE LOOP 80`; dip 4
`PL SHADOW 01, HIT BALL 06, CAMERA 08, 3 HIT DEATH 10, FACE SEARCH 20, IKARI MAX 40, IKARI EX 80`; dip 7 `TIME OUT 01,
DEMO CUT 02, ENDING 40`; dip 8 `P1 CHARA 03, P2 CHARA 0C, SP DEAD 10, MAIN JUMP E0` (20 Issen Kiwami, 80 Yuga's
stage, A0 the Issen Kiwami scene, C0/E0 the ending text). Live pokes work; `0x1F80xxxx` is the save memory.

Stage findings: the stage comes from the story ladder, not from either fighter (poking the P2 fighter word changes
the opponent only); every versus match is on the daytime shrine. The first story fight was on the bridge at night
with the plain mash scripts and on the daytime shrine with the Start-every-200-frames script (same opponent, Taizan);
not understood, both are real stages, nothing points at the recomp.

### New test switch

`SAMS64_2_TEST_WINDOW=WxH` (`fe_window.cpp`, hidden window only) sets the hidden window's size, so a 21:9 screen can
be checked on a 16:9 monitor: `SAMS64_2_TEST_WINDOW=2124x896` with `--hidden-window --shot-every 500 --shot-dir …`.

### Still to do

1. Widescreen leftovers: `extract_who` (`video.cpp` TODO) still has SamSho 64's addresses, so
   `tools/extract_art.py` (making the player's own replacement pictures) isn't usable yet; with one picture kind it
   matters little.
2. ~~Menu art for fighter 7~~ done 2026-12-19: her colours are at full strength at 0x6BE400 (the versus
   screen shows them dimmed to 80%, so the exact search missed them). All 14 pictures build; checked in the
   SYSTEM panel and a fresh install; the installed copy got this exe (the 17 Dec one kept as `ReSho64-2.exe.old`).
3. A play with sound on the owner's own controller and screens: nothing has been heard or played by hand since the
   button-name fix. (2026-12-17: the installed copy got the rebuilt exe; the old one is kept as `ReSho64-2.exe.old`.)
4. Publishing (only when the owner says): the GitHub repository, the release with the zip, `.recomp.json`.
5. Optional tidy-up: six dead `widescreen_2d_*` kind keys are still written to `settings.ini` (harmless).

## 2026-12-19: a false "stuck" error at the first launch

- Started from a game launcher that moves a new game's sound to another output (a TV) as it starts, the first
  launch showed "game stopped making progress for 3 s (stuck)" at frame 1, yet the game ran on behind the box.
  The launcher moved this never-before-played exe's sound inside the pause; the game writes its sound (waveOut)
  on the game thread, so it waited for Windows to move the stream.
- Fix (`main.cpp` watchdog): a 3 s pause is now only logged (`[watchdog] ...`, with the recent functions) and
  the error comes after 20 s. Tested by suspending the game thread of a headless run: 6 s carries on (exit 0),
  22 s reports the error (exit 3).
- Same 3 s watchdog is in ReSho 64 and ReFury (not changed there).

## 2026-12-21: Setup tickbox and playing from the zips (all seven recomps)

- **Apps & features tickbox** (ReSho64 #5): a third box in Setup's shortcut row, ticked by default; unticked =
  what `/noregister` does (no registry write at all). Uninstall.exe is now always copied into the game folder.
- **ROMs read from the player's zips** (ReSho64 #6): Setup still unpacks into `_build/roms` to build, then copies
  the zips into `<dest>/roms` as `sams64_2.zip` / `hng64.zip` with `roms/zips.txt` (ROM file, zip copy, entry
  name, found by checksum so any MAME naming works) and removes the unpacked folders, but only after a 120-frame
  headless run of the installed game from the zips passes; otherwise the unpacked folders stay. Entries packed
  other than stored / Deflate also keep them unpacked. `runtime/romfs.cpp` (own zip + Deflate reader, no library)
  reads a ROM file from disk if it exists (dev tree, old installs), else from the zip. Install 224 -> 83 MB;
  start-up 0.22 -> ~0.65 s. Dumped frames identical to the unpacked run (600, 1500, 2999); update over an old
  unpacked install, settings kept; uninstall removes the copies.

## 2026-12-24: GitHub #1 "Some graphical issues" (SegataNoKen)

- **"The background turns to arcade graphics when hit" (Enhanced):** not a fallback. Every stage's backdrop (sky,
  buildings, trees) is a 2D tilemap; only the floor and the fighters are 3D (`SAMS64_2_SHOW_NO3D` shows it). On a
  big hit the camera zooms and the game magnifies the 2D backdrop, blocky on the arcade too (same frame headless).
  Checked: a scripted fight in a hidden Enhanced widescreen window drew every frame with the renderer (no
  `hd_draw_frame` false outside the first frames). Possible option (owner to decide): smooth the backdrop while
  zoomed. ReSho 64 doesn't show it: its stages are 3D.
- **Widescreen, HUD at the screen edges, fixed:** the full rage flame (group 2, x 0-144, lines 6-86) and the strip
  under the health bar (x 88-152, lines 64-80) reach below the top band (72), so `hud_shift_for` left them in the
  middle of the bar while the icon and bar moved out. Group 2 sprites starting in the top band and ending by line
  100 now move with it.
- **Widescreen ending, fixed:** the story text (a front tilemap, not sprites) slides in from past the arcade's left
  edge; the wide sides showed it early, cut off at the screen edge. Outside fights (no fight display, no widened
  full-screen picture) the front layers' columns outside the 512 are left out. Checked frames 40800-42600 of the
  computer-played ladder (the ending), an attacking fight at 5000, and the attract mode / how-to-play demo.
