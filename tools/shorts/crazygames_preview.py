"""CrazyGames preview videos (2026-12-22): 15-20 s, silent, real speed (no fast-forward), opening on the static
cover, no black bars / promo text / store icons. Two files: landscape 1920x1080 (16:9) and portrait 1080x1620 (2:3).

Source: the Meadow Ruins device recording (1600x720). Segments (source seconds), jump cuts only:
  A 198.8-210.4  aim, shot, the tower topples, "ONE SHOT" banner, the hay-wind room wipe
  C 213.8-218.8  room 2: aim, shot, the hit
  D 221.6-223.4  Level Complete
Landscape = a fixed 1280x720 crop (x 160-1440). Portrait = a 480x720 window that eases from the cannon to the
structure while the animal is in the air.

Usage: python tools/shorts/crazygames_preview.py
Writes FarmFury_Artwork/Cannonfire/CrazyGames/preview_{landscape_1920x1080,portrait_1080x1620}.mp4
"""

import subprocess
import tempfile
from pathlib import Path

DESKTOP = Path(__file__).resolve().parents[3]
FFMPEG = "C:/Users/Personel/AppData/Local/Programs/Python/Python313/Lib/site-packages/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v7.1.exe"
SRC = DESKTOP / "FarmFury/tools/review/sessions/ff-20261216-180845/video.mp4"
OUT = DESKTOP / "FarmFury_Technical/FarmFury_Artwork/Cannonfire/CrazyGames"
COVER_SECONDS = 1.0
FPS = 30

# (start, end, portrait camera keys: (source time, centre x) - eased between consecutive keys)
SEGMENTS = [
    (198.8, 210.4, [(199.4, 420), (202.0, 1100)]),
    (213.8, 218.8, [(214.3, 420), (217.3, 1150)]),
    (221.6, 223.4, [(221.6, 800)]),
]
# Portrait: the "ONE SHOT! ADDING A FARM FURY" banner (and the wipe under it) is wider than a 2:3 window, so room 1
# ends before it; room 2's aim and Level Complete run a little longer instead (same 19.3 s).
SEGMENTS_PORTRAIT = [
    (198.8, 207.8, [(199.4, 420), (202.0, 1100)]),
    (212.3, 218.8, [(214.3, 420), (217.3, 1150)]),
    (221.6, 224.4, [(221.6, 800)]),
]


def cx_expr(start, keys):
    """ffmpeg expression for the window centre at segment time t: holds before the first key and after the last,
    smoothstep between consecutive keys."""
    keys = [(k - start, x) for k, x in keys]
    expr = str(keys[-1][1])
    for (a, x0), (b, x1) in reversed(list(zip(keys, keys[1:]))):
        p = f"((t-{a:.3f})/{b - a:.3f})"
        expr = f"if(lt(t,{b:.3f}),{x0}+({x1 - x0})*(3*{p}*{p}-2*{p}*{p}*{p}),{expr})"
    return f"if(lt(t,{keys[0][0]:.3f}),{keys[0][1]},{expr})"


def run(args):
    subprocess.run([FFMPEG, "-loglevel", "error", "-y", *args], check=True)


def render(kind, size, cover, tmp):
    w, h = size
    parts = []
    c = tmp / f"{kind}_0.mp4"
    run(["-loop", "1", "-t", str(COVER_SECONDS), "-i", str(cover), "-vf",
         f"scale={w}:{h}:flags=lanczos,setsar=1,fps={FPS},format=yuv420p",
         "-c:v", "libx264", "-crf", "16", "-an", str(c)])
    parts.append(c)
    for i, (s, e, keys) in enumerate(SEGMENTS if kind == "landscape" else SEGMENTS_PORTRAIT, 1):
        if kind == "landscape":
            crop = "crop=1280:720:160:0"
        else:
            crop = f"crop=480:720:'min(max({cx_expr(s, keys)}-240,0),1120)':0"
        p = tmp / f"{kind}_{i}.mp4"
        run(["-ss", str(s), "-t", str(round(e - s, 3)), "-i", str(SRC), "-vf",
             f"{crop},scale={w}:{h}:flags=lanczos,setsar=1,fps={FPS},format=yuv420p",
             "-c:v", "libx264", "-crf", "16", "-an", str(p)])
        parts.append(p)
    lst = tmp / f"{kind}.txt"
    lst.write_text("".join(f"file '{p.as_posix()}'\n" for p in parts))
    out = OUT / f"preview_{kind}_{w}x{h}.mp4"
    run(["-f", "concat", "-safe", "0", "-i", str(lst), "-c:v", "libx264", "-crf", "18", "-preset", "slow",
         "-pix_fmt", "yuv420p", "-movflags", "+faststart", "-an", str(out)])
    print(out, f"{out.stat().st_size / 1e6:.1f} MB")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as d:
        tmp = Path(d)
        render("landscape", (1920, 1080), OUT / "cover_landscape_1920x1080.png", tmp)
        render("portrait", (1080, 1620), OUT / "cover_portrait_800x1200.png", tmp)
