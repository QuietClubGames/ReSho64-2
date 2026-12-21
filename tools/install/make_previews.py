#!/usr/bin/env python3
"""
Make the Widescreen page's preview pictures on the player's PC: the step Setup runs after installing.

    python tools/install/make_previews.py --exe "D:/Games/ReSho 64 2/ReSho64-2.exe" --roms "D:/Games/ReSho 64 2/roms" --dest "D:/Games/ReSho 64 2/previews"

Runs a short fight without a window (the same way every time) and, at
the moment of each kind of full-screen picture, has the game save a small 16:9 picture of it for every
widescreen choice (video.cpp, make_preview). They are made from the player's own ROMs, like the game itself,
and never shipped. If anything goes wrong the game still works; the Widescreen page just shows no pictures.
"""
import argparse
import concurrent.futures
import os
import shutil
import subprocess
import sys

NO_WINDOW = getattr(subprocess, "CREATE_NO_WINDOW", 0)

# (name, [(preview, frame)]): one player against the computer, Asura against Hanma on the bridge (the arcade's
# own first fight, so nothing has to be forced). Frames picked by eye, 2026-12-15: the select screen (sides), the
# round start's black flash with the big "fight" lettering and its sword stroke (other, frame 3123: a screen-sized
# sprite, so every Fight flashes choice looks different; 3046, used at first, was before any full-screen picture
# and all four looked the same), the fight with its health bars. Warriors Rage has none of Samurai Shodown 64's
# other kinds (sword clash, super move...): their menu rows are gone.
FIGHTS = [
    ("first_fight", [("sides", 1950), ("other", 3123), ("hud", 3300)]),
]


def script():
    """The buttons pressed: a coin, Start, then A now and then (picks Asura, skips the story text)."""
    ev = {1700: "coin1", 1800: "p1start"}
    for f in (2100, 2300, 2500, 2700, 2900, 3100):
        ev[f] = "p1b1"
    steps = {}
    for f, n in ev.items():
        steps[f] = n
        steps.setdefault(f + 6, "")
    return ";".join("%d=%s" % (k, steps[k]) for k in sorted(steps))


def run(exe, roms, dest, fight, log):
    tag, shots = fight
    sp = os.path.join(dest, tag + ".txt")
    with open(sp, "w") as fh:
        fh.write(script())
    last = max(fr for _, fr in shots) + 4
    args = [exe, "--headless", "--no-sound", "--bios", "brom1.bin", "--roms", roms, "--frames", str(last), "--input-script", "@" + sp,
            "--preview-dir", dest, "--preview-at", ",".join("%s@%d" % s for s in shots)]
    try:
        p = subprocess.run(args, cwd=os.path.dirname(exe), stdout=subprocess.DEVNULL, stderr=subprocess.PIPE,
                           text=True, errors="replace", creationflags=NO_WINDOW, timeout=900)
        made = [l for l in p.stderr.splitlines() if l.startswith("[preview]")]
        log("%s: exit %d, %d pictures" % (tag, p.returncode, len(made)))
    except Exception as e:                      # never fatal: the game works without its previews
        log("%s: %s" % (tag, e))
    finally:
        try:
            os.remove(sp)
        except OSError:
            pass


def make(exe, roms, dest, log=print):
    """The fights are run by a copy of the game in a folder of its own, so a settings.ini the player already has
    (other arcade settings, another region) can't change how they go."""
    os.makedirs(dest, exist_ok=True)
    tmp = os.path.join(os.path.dirname(dest), "_previews_tmp")
    shutil.rmtree(tmp, ignore_errors=True)
    os.makedirs(tmp)
    try:
        copy = os.path.join(tmp, os.path.basename(exe))
        shutil.copyfile(exe, copy)
        jobs = max(1, min(len(FIGHTS), os.cpu_count() or 2))
        with concurrent.futures.ThreadPoolExecutor(jobs) as ex:
            list(ex.map(lambda f: run(copy, roms, dest, f, log), FIGHTS))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--exe", required=True)
    ap.add_argument("--roms", required=True, help="the folder with sams64_2/ and hng64/ (the game's roms folder)")
    ap.add_argument("--dest", required=True)
    a = ap.parse_args()
    make(os.path.abspath(a.exe), os.path.abspath(a.roms), os.path.abspath(a.dest))
