# ReSho 64 2 release notes

## 0.1.2

**Download:** `ReSho64-2-Setup.zip` below. To update, install into the same folder as before: your settings,
controls, saved settings and records, and save states are kept.

- **Widescreen, "HUD at the screen edges":** the rage flame behind the 怒 icon and the strip under the health
  bar now move out to the screen edges with the rest of the fight display, instead of staying in the middle.
- **Widescreen ending:** the story text no longer shows up early, cut off at the left edge of the screen; it
  appears as on the arcade. (GitHub #1)

## 0.1.1

**Download:** `ReSho64-2-Setup.zip` below. To update, install into the same folder as before: your settings,
controls, saved settings and records, and save states are kept.

- **Smaller install: the ROMs stay zipped.** Setup now keeps a copy of your `sams64_2.zip` and `hng64.zip` in
  the game's `roms` folder and the game reads them from there as it starts, instead of unpacking them. The
  install goes from about 224 MB to 83 MB, and the game starts about half a second slower. Updating an older
  install removes its unpacked ROMs. (If the game ever can't start from the zips, Setup keeps them unpacked as
  before.)
- **Apps & features is now a choice.** Setup has a third tickbox next to the two shortcut ones: untick it and
  nothing is written to the Windows registry, so the game doesn't appear in Windows' installed programs. It can
  still be uninstalled with `Uninstall.exe` in its folder, which Setup now always puts there. From the command
  line, `Setup.exe /noregister` does the same.

## 0.1.0 (first test release)

<p align="center"><img src="https://raw.githubusercontent.com/QuietClubGames/ReSho64-2/main/docs/images/fight_shrine.png" alt="Nakoruru against Taizan at the shrine, widescreen" width="720"></p>

ReSho 64 2 is an unofficial PC version of **Samurai Shodown 64: Warriors Rage** (SNK, 1998, Hyper Neo Geo 64;
*Samurai Spirits 2: Asura Zanmaden* in Japan). It does not include the game: you need your own legally
obtained copies of the MAME sets `sams64_2.zip` and `hng64.zip`. Setup turns them into a native Windows
program on your PC.

**Download:** `ReSho64-2-Setup.zip` below. Unzip it, run `Setup.exe` and choose your two ROM sets. Setup isn't
code-signed, so Windows may say "Windows protected your PC": choose **More info**, then **Run anyway**.

> [!WARNING]
> **Early test release.** Checked frame by frame against MAME and in long automated tests, but not yet played
> much by hand. Online play has only been tested on one PC through simulated internet connections, never
> between two real PCs. Please report how it works for you.

### What's in it

- **The whole game, running natively:** every fighter and stage, the story episodes, the attract mode and its
  how-to-play demo, the arcade's operator menu and its saved settings and records.
- **Widescreen fights:** the 3D arena fills a 16:9 screen, the winner's close-ups too. The full-screen flashes
  (round start, super moves) fill the wide screen, "as drawn" by default, and the menu's Widescreen page shows a preview picture of
  each choice. Health bars at the arcade's place or the screen edges. The title, select and story screens stay
  4:3.
- **Enhanced graphics:** the 3D redrawn at your screen's resolution. F9 switches back to the arcade's picture.
- **Screen filters:** sharp, smooth, scanlines, or the look of an arcade monitor (CRT, flat or curved).
- **A pause menu** (Tab / Esc, or Back + Start): picture, widescreen, sound, controls, system and online
  pages, over the fighters' illustrations.
- **Save states:** eight slots with pictures, kept between sessions.
- **The arcade's settings:** free play, difficulty, rounds to win, continue, violence level, demo sound, one
  coin for versus; and the region (Japan, USA, World or Korea).
- **Controls:** keyboard, and almost any controller through SDL2 (Xbox, PlayStation, Switch, 8BitDo, Saturn
  and Mega Drive pads and adapters, arcade sticks) for two players, ready-made layouts, full remapping.
- **Online versus for two PCs**, with rollback.

<p align="center">
<img src="https://raw.githubusercontent.com/QuietClubGames/ReSho64-2/main/docs/images/fight_bridge.png" alt="Haohmaru's fire on the bridge" width="350"> <img src="https://raw.githubusercontent.com/QuietClubGames/ReSho64-2/main/docs/images/rage.png" alt="A rage blast" width="350">
<img src="https://raw.githubusercontent.com/QuietClubGames/ReSho64-2/main/docs/images/menu_widescreen.png" alt="The Widescreen page" width="350"> <img src="https://raw.githubusercontent.com/QuietClubGames/ReSho64-2/main/docs/images/fight_kazuki.png" alt="Kazuki against Galford" width="350">
</p>

**Arcade 4:3 or widescreen:** the arcade picture is 4:3, and that is how the game starts. For widescreen, open
the menu and set **Picture → Display → Picture shape: Widescreen** (with Graphics: Enhanced). The same moment
both ways:

<p align="center"><img src="https://raw.githubusercontent.com/QuietClubGames/ReSho64-2/main/docs/images/compare_43_wide.png" alt="The same moment in arcade 4:3 and in widescreen" width="720"></p>

### The menu

Press **Tab** or **Esc** on the keyboard, or **Back + Start** together on a controller (View + Menu on newer
Xbox pads). The game pauses while it is open.

| | Controller | Keyboard |
|---|---|---|
| Move | D-pad or left stick | Arrow keys |
| Choose | A | Enter |
| Back | B | Esc |
| Switch section | LB / RB | Q / E |
| Peek (hold: the menu fades so you see the game) | Y | P |
| Close the menu | Start | Tab |

### Controls

Insert a coin, then press Start (with **Free play** on, in the menu's System page, Start alone is enough). The
cabinet has a stick and four buttons: **A** weak attack, **B** power attack, **C** special attack (kicks and the
like), and **D**, which dodges into or out of the screen.

| | Controller (Standard) | Keyboard, player 1 | Keyboard, player 2 |
|---|---|---|---|
| Move | D-pad or left stick | Arrow keys | R F D G |
| A weak attack | X | Z | A |
| B power attack | Y | X | S |
| C special attack | A | C | Q |
| D dodge | B or RB | V | W |
| Start | Start | 1 | 2 |
| Insert coin | Back | 5 | 6 |
| Menu | Back + Start | Tab or Esc | |

There is also a **Neo Geo pad** layout (A B X Y = A B C D), and every key and button can be changed in the
menu's Controls page. **Alt+Enter** or **F11**: window / full screen. **F9**: enhanced graphics on / off.
**F2**: the arcade's Test button (operator menu).
**Arcade cabinet:** a player's **Coin + Start** pressed together opens the menu.

### Save states

Eight slots, each with a picture, kept between sessions (off while playing online).

| | Controller | Keyboard |
|---|---|---|
| Quick save (into the selected slot) | Back + RB | F5 |
| Quick load | Back + LB | F8 |
| Select the slot before / after | Back + D-pad left / right | F6 / F7 |
| Undo the last load (press again to redo it) | Back + LT | F4 |
| The Save states page | Back + Y | F1 |

Back on its own still puts a coin in, when you let go of it. All of these can be changed in **Controls**.

### Known gaps

- Not yet compared with a real arcade board, only with MAME.
- Online play is for two players and connects directly: over the internet the host needs UDP port 7600
  forwarded on their router, or both players use a virtual-LAN tool. No lobby or matchmaking.
- The sound chip's echo effect isn't reproduced.
- Setup is not code-signed. Windows only.

If something goes wrong, please open an issue and attach `sams64_2.log` from the install folder (the run before it is `sams64_2.old.log`), and
`setup.log` if the problem was with installing.

Full instructions are in the [README](https://github.com/QuietClubGames/ReSho64-2#readme).

<sub>An unofficial fan project, not affiliated with or endorsed by SNK. Samurai Shodown and Hyper Neo Geo 64
are trademarks of their owners.</sub>
