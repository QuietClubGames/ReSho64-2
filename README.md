<div align="center">

<img src="docs/images/icon.png" alt="" width="120">

# ReSho 64 2

**Samurai Shodown 64: Warriors Rage, rebuilt for Windows.**<br>
An unofficial PC version of SNK's 1998 Hyper Neo Geo 64 arcade fighter, in widescreen and sharp 3D.

[![Latest release](https://img.shields.io/github/v/release/QuietClubGames/ReSho64-2?include_prereleases&label=download&style=for-the-badge&color=e8a33d)](../../releases)
[![Downloads](https://img.shields.io/github/downloads/QuietClubGames/ReSho64-2/total?style=for-the-badge&color=4c8bf5)](../../releases)
![Windows](https://img.shields.io/badge/Windows-10%20%2F%2011-0078D6?style=for-the-badge&logo=windows&logoColor=white)
[![Licence](https://img.shields.io/badge/licence-MIT%20%2B%20MAME's-6e7781?style=for-the-badge)](LICENSE.md)

**[Download](../../releases)** · [Install](#install) · [How to play](#how-to-play) · [Widescreen](#widescreen) · [The menu](#the-menu) · [Playing online](#playing-online-experimental) · [Troubleshooting](#troubleshooting)

<img src="docs/images/fight_shrine.png" alt="Nakoruru against Taizan at the shrine, widescreen with enhanced graphics" width="820">

</div>

> [!IMPORTANT]
> ReSho 64 2 does **not** include the game. You need your own legally obtained copies of two arcade ROM sets,
> as MAME names them: `sams64_2.zip` (Samurai Shodown 64: Warriors Rage / Samurai Spirits 2: Asura Zanmaden)
> and `hng64.zip` (the Hyper Neo Geo 64 system ROMs). Setup builds the game from them on your PC. The
> download contains only ReSho 64 2's own code and the open-source tools it uses.

> [!TIP]
> **The pause menu:** press **Tab** or **Esc** (on a controller, **Back + Start**, or the buttons on coin and
> Start together).

> [!WARNING]
> **This is an early test release.** The game has been checked frame by frame against MAME and in long
> automated tests, but not yet played much by hand. **Online play is experimental:** it has only been tested
> on one PC through simulated internet connections, never between two real PCs. Reports of anything that
> looks, sounds or feels wrong are very welcome.

## Contents

- [What ReSho 64 2 adds](#what-resho-64-2-adds)
- [The game](#the-game)
- [What you need](#what-you-need)
- [Install](#install), [update](#updating) and [uninstall](#uninstalling)
- [How to play](#how-to-play)
- [Widescreen](#widescreen)
- [The menu](#the-menu)
- [Arcade settings](#arcade-settings)
- [Playing online (experimental)](#playing-online-experimental)
- [Your files](#your-files)
- [Troubleshooting](#troubleshooting)
- [Known gaps](#known-gaps)
- [For developers](#for-developers)
- [About and credits](#about-and-credits)

## What ReSho 64 2 adds

| | |
|---|---|
| **Widescreen** | Fights fill a 16:9 screen, with more of the arena at the sides. The full-screen flashes (as a round starts, in super moves) fill the wide screen too, and the menu shows a preview of each choice. |
| **Sharper 3D** | Fighters and stages redrawn on your graphics card at your screen's resolution. Or keep the arcade's own 512×448 picture (F9 switches). |
| **Your screen, your way** | Window, borderless or exclusive full screen; 4:3, stretched or pixel-perfect scaling; sharp, smooth, scanlines, or the look of an arcade monitor (**CRT**, flat or curved). |
| **Controls** | Keyboard, Xbox-style controllers and other USB pads, adapters and arcade sticks for two players, ready-made controller layouts and full remapping. |
| **Save states** | Eight slots, each with a picture of its moment, kept between sessions. |
| **Arcade settings in a menu** | Free play, difficulty, rounds to win, continue, violence level and more, without the operator menu. |
| **Every region** | Japan, USA, World or Korea, from the menu. |
| **Online versus (experimental)** | Two players over the internet or a home network, with rollback. See [Playing online](#playing-online-experimental). |
| **Native** | Not an emulator: the arcade code is recompiled into a Windows program. |

<div align="center">
<img src="docs/images/fight_bridge.png" alt="Haohmaru's fire on the bridge at night" width="400"> <img src="docs/images/fight_kazuki.png" alt="Kazuki against Galford on the bridge" width="400">
<img src="docs/images/fight_asra.png" alt="Asra against Hanma under the fireworks" width="400"> <img src="docs/images/rage.png" alt="A rage blast" width="400">
</div>

## The game

*Samurai Shodown 64: Warriors Rage* (*Samurai Spirits 2: Asura Zanmaden* in Japan) is the second and last
Samurai Shodown that SNK made for its Hyper Neo Geo 64 board, released in arcades in 1998. It keeps the
first game's 3D arenas and weapon fights, with a new cast alongside the series' regulars, rage blasts and
story episodes between the fights.

## What you need

- 64-bit Windows 10 or 11.
- A graphics card with Direct3D 11.
- Your own `sams64_2.zip` and `hng64.zip` (see the note at the top).
- About 600 MB of free disk space while installing.
- A keyboard, or one or two game controllers: Xbox, PlayStation, Switch and 8BitDo pads, Saturn and
  Mega Drive / Genesis USB pads and adapters (Mayflash, Retro-Bit...), arcade sticks: almost any.

## Install

1. Download **`ReSho64-2-Setup.zip`** from the [latest release](../../releases) and unzip the whole folder
   anywhere.
2. Run **`Setup.exe`**.
3. Choose your `sams64_2.zip` and `hng64.zip` and where to install, then press **Install**.

Setup checks the ROMs, builds the game from them on your PC and adds desktop and Start menu shortcuts and
an entry in Windows' installed programs (Apps & features); untick any of the three to skip it. It
takes a minute or two. No administrator rights are needed and nothing is downloaded: everything Setup uses
is in the folder you unzipped, which you can delete afterwards. Setup also makes the game's icon, the
pause menu's artwork and the widescreen preview pictures from your own ROMs. It keeps a copy of your two
zips in the game's `roms` folder, and the game reads them from there as it starts (the whole install is about
85 MB).

Any MAME version's sets work as long as they are complete: Setup finds the files it needs by checksum,
whatever they are named. `hng64.zip` must include the I/O board file `tmp87ph40an.bin`.

> [!NOTE]
> Setup isn't code-signed, so Windows may show **"Windows protected your PC"**. Choose **More info**, then
> **Run anyway**. If your antivirus blocks `Setup.exe`, that is an automatic guess about new, unsigned
> programs: allow it in the antivirus's history list and run Setup again.

ReSho 64 2 and ReSho 64 (the first Samurai Shodown 64) are separate programs: install each into its own
folder, and both can be on one PC.

### Updating

Download the new `ReSho64-2-Setup.zip` and install into the same folder as before. Your settings, controls
and the arcade's saved settings and records are kept.

### Uninstalling

**Windows Settings → Apps → ReSho 64 2 → Uninstall**, or run `Uninstall.exe` in the install folder (the
only way if you unticked the Apps & features entry). It asks whether to keep your settings, and removes only
the game's own files.

## How to play

<img src="docs/images/select.png" alt="Character select" width="400" align="right">

1. Start the game from its shortcut. It boots like the arcade machine, into the attract mode.
2. **Insert a coin**, then press **Start**. With **Free play** on (menu, System page), Start alone is enough.
3. Pick your fighter, then your fighting style. The second player joins at any time with a coin and their
   own Start.

The cabinet has a stick and four buttons: **A** weak attack, **B** power attack, **C** special attack (kicks
and the like) and **D**, which dodges into or out of the screen. The game's own how-to-play demo, in the
attract mode, shows the rest.

<br clear="right">

### Keyboard

| | Player 1 | Player 2 |
|---|---|---|
| Stick | Arrow keys | R F D G |
| A / B / C / D | Z / X / C / V | A / S / Q / W |
| Start / insert coin | 1 / 5 | 2 / 6 |
| Menu | Tab or Esc | |

### Controllers

Controllers are read through [SDL2](https://www.libsdl.org/) and the community
[SDL_GameControllerDB](https://github.com/mdqinc/SDL_GameControllerDB), as in many emulators: thousands of pads,
adapters and sticks are known with their buttons in place (Xbox, PlayStation, Switch, 8BitDo, the Mayflash
Saturn adapter, Retro-Bit Genesis pads...). Each of those is shown in the Xbox layout (A B X Y, LB RB, LT RT).
The first controller connected is player 1, the second player 2; **Controls → Swap controllers** turns that
round. Choose a **Control scheme** for each player:

| | Standard (default) | Neo Geo pad | Saturn / Mega Drive |
|---|---|---|---|
| Stick | D-pad or left stick | D-pad or left stick | D-pad |
| A weak attack | X | A | A |
| B power attack | Y | B | B |
| C special attack | A | X | C |
| D dodge | B or RB | Y | X (or Z) |
| Start / insert coin | Start / Back | Start / Back | Start / L (Mode on a Mega Drive pad) |
| Menu | Back + Start | Back + Start | L + Start |

A controller that isn't in the list still works: it takes part from the first press of one of its buttons
(some devices that aren't controllers, like a wireless keyboard's receiver, say they are, and must not take a
player's place). Its buttons are numbered: 1, 2, 3, 4 are A, B, C, D, 10 is Start and 9 is coin to begin with,
and its D-pad or left stick moves. If a button does something else on yours, change it (below); it takes a
few seconds per control. On such a controller, buttons 9 + 10 together open the menu, 1 chooses and 2 goes
back.

### Changing controls

On the menu's Controls page, choose **Player** and the control, and press Enter (A on a controller). Press a
controller button to add it (again to take it off; up to three per control), or a key to make it the
keyboard key. The buttons of a controller that isn't in the list show as **BTN 1**, **BTN 2**...; each
row shows the buttons of the kind of controller that player has. Esc closes the box. **Restore defaults**
puts both players back on the original keys and the Standard scheme.

## Widescreen

Turn it on with **Picture → Display → Picture shape: Widescreen** (it needs Enhanced graphics). Fights then
fill a 16:9 screen: the game's own 3D arena simply carries on at the sides, and the winner's close-ups after
a round are wide too. The title, character select, versus and story screens stay 4:3, with black sides or a
dark blurred copy of the picture (your choice). The game starts in the arcade's 4:3 until you turn
widescreen on. The same moment both ways:

<div align="center">
<img src="docs/images/compare_43_wide.png" alt="The same moment in arcade 4:3 and in widescreen" width="820">
</div>

The menu's **Picture** page has a **Display | Widescreen** switch at the top (left / right, or click it). On
the Widescreen side, with a preview picture of each choice:

| Row | Choices |
|---|---|
| **Health bars** | Where the arcade put them, or out at the screen edges. |
| **Fight flashes** | The full-screen pictures in fights, like the black and white flashes as a round starts and in super moves. **As drawn** (the default): the game's own picture, its plain edges carried on to the screen edges. **Stretched**: widened to fill the screen. **Edges stretched**: only the outer strips widened, so the middle keeps its shape. **Arcade 4:3**: left as it was, in the middle. |
| **Sides outside fights** | Black, or a dark blurred copy of the picture, beside the 4:3 screens. |

<div align="center">
<img src="docs/images/menu_widescreen.png" alt="The Picture page on its Widescreen side, with a row's preview picture on the left" width="820">
</div>

## The menu

Press **Tab** or **Esc** on the keyboard, or **Back + Start** on a controller (or its coin + Start buttons).
The game pauses while the menu is open. The sections are tabs in a band across the top: **LB / RB** (Q / E)
move from tab to tab, and the chosen section's settings are on the right, with a faint fighter's illustration
behind them, drawn from your ROMs. Up / down choose a setting and left / right (or A) change it, straight away.
**B** (Esc) goes back to the game.

<div align="center">
<img src="docs/images/menu_picture.png" alt="The menu: the sections as tabs across the top, the Picture page" width="820">
</div>

| | Controller | Keyboard | Mouse (turn on System › Menu mouse) |
|---|---|---|---|
| Next / previous tab (section) | LB / RB (an unlisted pad: 5 / 6) | Q / E | Click the tab |
| Choose a setting | D-pad or stick, up / down | Up / down | Point, or the wheel |
| Change it | Left / right, or A (an unlisted pad: button 1) | Left / right, or Enter | Left click (on a value's arrows to change it) |
| Back to the game | B (an unlisted pad: button 2) or Start | Esc or Tab | Right click |
| **Peek**: hold to see the game full size | Y | P | Middle button |
| Arcade cabinet: open the menu | Coin + Start | Coin + Start (the keys you set for them) | |

The menu also works with the stick and buttons you set for the game in **Controls**, on the keyboard or any
controller or arcade stick: the stick moves, **A** chooses, **B** goes back, **C** / **D** change the tab and **Start**
goes back to the game. Handy on an arcade cabinet. Turn it off with **System › Game buttons in the menu**.
On the keyboard, a player's **Coin + Start** pressed together opens the menu too (a cabinet's encoder may send
no Esc or Tab); the coin key on its own still adds a credit when you let go of it.

On the **Picture** page the top row is a **Display | Widescreen** switch: left / right flip it, down goes into its
settings and up comes back to it. While a widescreen setting or the screen filter is chosen, a big preview
picture shows on the left.

**System › Menu style** also has **Two steps** (the sections in a slanted strip down the left: choose one, A to
go in, B to come back) and **Quick** (the same strip, with LB / RB changing the section and the settings
working straight away). In those, LB / RB inside the Picture page switch its Display / Widescreen tabs.

<div align="center">
<img src="docs/images/menu_twosteps.png" alt="The Two steps menu style: the sections down the left" width="400">
</div>

The bar along the bottom always shows what the buttons do at that moment:

<div align="center">
<img src="docs/images/hints_pad.png" alt="The button hints with a controller" width="820">
<img src="docs/images/hints_keys.png" alt="The button hints with the keyboard" width="820">
</div>

**Peek.** Hold **Y** (or **P**) and the menu fades away, so you see the paused game full size with your settings as
they are now. Let go and the menu comes back just as it was. It's the easy way to check a widescreen choice or a
screen filter. (Not on the Save states page, where Y deletes.)

<div align="center">
<img src="docs/images/menu_filter.png" alt="The Screen filter row with its preview card" width="400"> <img src="docs/images/menu_peek.png" alt="Peek: the menu faded away, the game full size" width="400">
</div>

| Section | What's there |
|---|---|
| **Resume** | Back to the fight. While it's chosen, the page slides away so you can see the game. |
| **Save states** | Eight slots, each with a picture of its moment ([below](#save-states)) |
| **Picture** | A **Display \| Widescreen** switch at the top (in Two steps and Quick: two tabs, switched with LB / RB). **Display:** window / borderless / exclusive full screen, window size, monitor, picture shape (4:3, stretch, whole-number scale, widescreen), enhanced or original graphics, quality (Auto, Low, or a fixed sharpness), screen filter (sharp, smooth, scanlines, CRT, CRT curved: a card beside the page shows it on the paused game), frame pacing, graphics card (changes straight away), frame-rate counter. **Widescreen:** health bars, fight flashes and the sides outside fights, each with a preview picture (see [above](#widescreen)) |
| **Sound** | Volume, mute, **Sound in the background** (on: the sound carries on while another window is in front), **Sound output** (Automatic, or one of your PC's speakers or headphones by name; changes straight away) |
| **Controls** | Swap controllers, controller schemes, keys and buttons for each player, sticks, dead zone, the save state keys and buttons, restore defaults |
| **System** | Free play; language / region (Japan, USA, World or Korea; applies after a restart); the arcade operator's settings ([below](#arcade-settings)); the arcade's operator menu; **Pause in the background** (off unless you turn it on: the game stands still while another window is in front); **Menu style** (Tabs, the default; Two steps; Quick); **Game buttons in the menu** (on unless you turn it off: the menu also works with the stick and buttons you set for the game); **Menu mouse** (off unless you turn it on: point and click in the menu, right click goes back, the wheel scrolls) |
| **Online** | Experimental. Host a game, join one by address, input delay, this PC's address, leave |
| **Quit** | A small box: **Back to the game** (chosen first, so a stray press does nothing), **Restart game**, **Quit to desktop** |

<div align="center">
<img src="docs/images/menu_sound.png" alt="The Sound page" width="400"> <img src="docs/images/menu_system.png" alt="The System page" width="400">
<img src="docs/images/menu_quit.png" alt="The Quit box" width="400"> <img src="docs/images/menu_saves.png" alt="The Save states page" width="400">
</div>

| Key | Does |
|---|---|
| Alt+Enter or F11 | Window / full screen |
| F9 | Enhanced graphics on / off |
| F2 | The arcade's Test button (operator menu) |
| 9 | The arcade's Service button |

### Save states

Save the moment you're at and come back to it later, even after quitting. There are eight slots; the
**Save states** page shows them with a picture and the time of each. On that page, A (Enter) loads the chosen
slot, X (F5) saves into it straight away (replacing what was there), Y (Delete) empties it (press it twice). While playing:

| | Controller | Keyboard |
|---|---|---|
| Quick save (into the selected slot) | Back + RB | F5 |
| Quick load | Back + LB | F8 |
| Select the slot before / after | Back + D-pad left / right | F6 / F7 |
| Undo the last load (press again to redo it) | Back + LT | F4 |
| The Save states page | Back + Y | F1 |

All of these can be changed in **Controls**, **Show: Save states**, including which button you hold (Back,
Start, or a stick click). Back on its own still puts a coin in, when you let go of it. Save states are off
while playing online. They're kept in the `saves` folder; a new version of ReSho 64 2 can't load the old
version's save states (the slot says so).

## Arcade settings

<img src="docs/images/title.png" alt="The title screen" width="400" align="right">

The arcade machine had an operator's menu for the owner of the cabinet. ReSho 64 2 puts its settings on the
pause menu's **System** page and keeps them in the arcade's own save memory, so they agree with the original
menu (still there: System page, or F2). They apply from the next game.

- **Difficulty**: Easy, Normal, Hard, Hardest.
- **Rounds to win**, against the computer and in versus.
- **Continue**: whether you can carry on after losing.
- **Violence**: level 3 is red blood (the default here); levels 1 and 2 show a white splash instead.
- **Sound in the title demo**, and **one coin for versus**.

<br clear="right">

## Playing online (experimental)

**This part is experimental.** It has been tested with two copies of the game on one PC, through simulated
slow and unreliable connections, and the two stayed in step every time. It has not yet been played between
two real PCs. It connects the two players' PCs directly: there is no server, lobby or matchmaking.

Two players, each on their own PC with their own copy. One hosts and is player 1; the other joins and is
player 2. Each plays with their own Player 1 controls.

1. **Host:** open the menu, go to **Online**, choose **Host a game**. The game restarts and shows a waiting
   screen with your address.
2. **Joiner:** on the Online page choose **Address to join**, type the host's address (Enter to start
   typing, Ctrl+V pastes), then **Join a game**.
3. The game starts from power on for both of you, with the host's settings. Free play on the host saves
   putting in coins.

- **Same network:** the joiner types the address the host's waiting screen shows.
- **Over the internet:** the host's router must forward **UDP port 7600** to the host's PC, or both players
  use a virtual-LAN tool such as Tailscale, ZeroTier or Radmin VPN.
- **Windows Firewall** asks the first time you host. Choose Allow.
- **Both players need the same language / region**, the same ROM sets and the same version of ReSho 64 2.
- **Input delay** (Online page, the host's choice): 2 suits most connections. Raise it if the picture often
  jumps.

<details>
<summary><b>How it works, briefly</b></summary>

Both copies run the whole game from power on with the same settings, and send each other only what each
player presses. Each plays your own presses a couple of frames late (the input delay), which is usually
enough for the other player's to arrive in time. When they are late, the game carries on with a guess; if
the guess was wrong, it goes back to its saved state from that moment and replays the frames since. That is
"rollback". Every second the two copies compare a fingerprint of the game's memory, to be sure they are
still playing the same game.
</details>

## Your files

The game keeps everything in its install folder. It sends nothing over the internet except, in an online
game, your controls to the other player.

| File | What it is |
|---|---|
| `settings.ini` | The pause menu's settings |
| `controls.ini` | Keys, controller buttons and schemes. It can be edited by hand; the comments at its top explain it |
| `nvram.bin` | The arcade's own save memory: operator settings and records |
| `saves\` | Your save states |
| `roms\` | Copies of your `sams64_2.zip` and `hng64.zip`, and `zips.txt`, Setup's list of what is where in them |
| `previews\` | The Picture page's widescreen preview pictures, made by Setup from your ROMs |
| `sams64_2.log` | What happened in the last run. `sams64_2.old.log` is the run before |
| `setup.log` | What Setup did |

To start completely fresh, delete `settings.ini`, `controls.ini` and `nvram.bin` while the game is closed.

## Troubleshooting

<details>
<summary><b>Setup says a ROM file is missing or wrong.</b></summary>

Setup names the file. Both sets must be complete, and `hng64.zip` must include the I/O board file
`tmp87ph40an.bin` (older MAME sets don't have it). `sams64_2.zip` is Warriors Rage; the first Samurai
Shodown 64 (`sams64.zip`) is a different game, for ReSho 64.
</details>

<details>
<summary><b>The picture looks wrong.</b></summary>

Press **F9** to switch between Enhanced and Original graphics. If Original is right and Enhanced is not,
update your graphics driver, and please report it with `sams64_2.log`.
</details>

<details>
<summary><b>Widescreen doesn't do anything.</b></summary>

Widescreen needs **Graphics: Enhanced** (Picture page), and only fights are widened: the title, select
screens and other flat screens stay 4:3 on purpose.
</details>

<details>
<summary><b>The game runs slowly.</b></summary>

Set **Quality** to Auto (Picture page): it starts sharp and steps down by itself if your graphics card can't
keep full speed. On a handheld PC or an older laptop, choose **Low**: the arcade's own resolution with no edge
smoothing. Original graphics (F9) is lighter still. If it is still slow, please report it with `sams64_2.log`:
every 10 seconds it notes the speed and how long the processor and the graphics card took for each frame.
</details>

<details>
<summary><b>Steam Deck and Linux.</b></summary>

ReSho 64 2 is made for Windows, but should run through Steam's Proton, as ReSho 64 does. Add `Setup.exe` to
Steam as a non-Steam game, force a Proton version in its Compatibility settings and install; then do the same
for `ReSho64-2.exe` in the install folder. On the Deck, set **Quality** to Low (or keep Auto) and use
borderless full screen. Not tested on a Deck by us: reports and logs welcome.
</details>

<details>
<summary><b>No sound.</b></summary>

Check Volume and Mute on the Sound page, and which device Windows is playing to.
</details>

If something else goes wrong, please [open an issue](../../issues) and attach `sams64_2.log` from the install
folder, and `setup.log` if the problem was with installing. For an online problem, the logs from both players
help.

## Known gaps

- Checked frame by frame against MAME, not against a real arcade board; reports of anything that looks or
  sounds wrong are welcome.
- Online play is experimental, for two players, and connects directly (no lobby).
- The sound chip's echo effect isn't reproduced.
- Setup is not code-signed. Windows only.

## For developers

- [docs/DEVELOPING.md](docs/DEVELOPING.md): building from source, the tools, the test options.
- [NOTES.md](NOTES.md): the working diary. It records what was found in the game and the hardware, and why
  things are the way they are.

## About and credits

ReSho 64 2 is made from [ReSho 64](https://github.com/QuietClubGames/ReSho64), the PC version of the first
Samurai Shodown 64, with parts from [ReFury](https://github.com/QuietClubGames/ReFury): the arcade program is
translated into a native Windows program (a *static recompilation*), and portable code stands in for the
arcade hardware.

Made with Claude, Anthropic's AI model. It stands on [MAME](https://www.mamedev.org/) and its Hyper Neo Geo 64
driver (the hardware code is ported from it), [N64Recomp](https://github.com/N64Recomp/N64Recomp) by Wiseguy,
[ReBuriki](https://github.com/QuietClubGames/ReBuriki) and [ReLayer](https://github.com/QuietClubGames/ReLayer).
Licences: [LICENSE.md](LICENSE.md).

<sub>A fan project, not affiliated with or endorsed by SNK. Samurai Shodown and Hyper Neo Geo 64 are
trademarks of their owners.</sub>
