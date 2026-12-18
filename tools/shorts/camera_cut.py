"""Virtual-camera cuts of the landscape gameplay recording into 9:16 shorts (2026-12-16, user-approved on C01).

The game is landscape, so a fixed 9:16 crop shows tiny animals. A virtual camera moves over the recording instead:
  wide     - the whole landscape screen during the aim (letterboxed over a blurred copy),
  follow   - zooms in and chases the animal from the cannon to the hit, real speed,
  hit      - the hit at half speed while the window narrows onto the structure,
  collapse - a full-height 9:16 window on the structure, slowed to 0.6, pushing in,
  extra    - optional: a plain 9:16 crop of another moment (e.g. the three-star screen),
then the shared end card (cf_shorts.end_card: logo, FREE, store badges, website) with Bessie's tag line
"Farm Fury Cannonfire... come help us out!" over it.

Usage:  python tools/shorts/camera_cut.py            (every short below)
        python tools/shorts/camera_cut.py C04 C05    (just these)
Writes January/<id>_<slug>.mp4 (replacing the older fixed-crop renders of the same name).
"""

import shutil
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import cf_shorts  # noqa: E402

DESKTOP = HERE.parents[2]
FFMPEG = cf_shorts.FFMPEG
FONTS = DESKTOP / "FarmFury_Arcade/Assets/TextMesh Pro/Examples & Extras/Fonts"
OUT_DIR = cf_shorts.OUT
MEADOW = DESKTOP / "FarmFury/tools/review/sessions/ff-20261216-180845/video.mp4"   # Meadow Ruins, 2026-12-16
TUNDRA = DESKTOP / "FarmFury/tools/review/sessions/ff-20261216-193034/video.mp4"   # Frozen Tundra, 2026-12-16
SRC = MEADOW                        # set per short by render() ("src")

W, H, FPS = 1080, 1920, 30
SW, SH = 1600, 720                  # source recording size
HIT_SECONDS, HIT_SPEED = 0.8, 0.5   # source seconds shown at half speed from the hit
COLLAPSE_SPEED = 0.6
TAG = "cf_bessie_pat"               # Bessie: "Pull. Aim. TOPPLE!" (2026-12-18; was cf_bessie_help, 3.7 s)
END_CARD_SECONDS = 2.4             # 2026-12-18 shorter cut (was 4.2): Bessie's tag starts over the collapse
VOICE_GAP = 0.12
# 2026-12-18, user: "make them shorter" (plan: 7-15 s). Open on the payoff, trim the aim and the collapse.
TEASER = 0.8                        # frame 1 = mid-collapse (the payoff first), then the shot from the aim
WIDE_MAX = 1.3                      # at most this much of the aim before the fire
COLLAPSE_MAX = 2.6                  # output seconds of slow-motion collapse
TAG_LEAD = 0.5                      # Bessie's tag starts this long before the end card

# Each short: w0 = wide shot starts, fire = the cannon fires, hit = first contact (slow-mo starts), end = collapse ends
# (source seconds). bird = the animal's centre in source pixels from the fire to the hit (read off quarter-second
# frames). tower = the structure's centre. voices: (file, stage, offset into the stage); stages are wide / follow /
# hit / collapse / extra. captions: (text, stage, offset, stage it runs to the end of (None = the same)).
SHORTS = [
    {"id": "C01", "slug": "one_shot_whole_tower", "w0": 196.5, "fire": 199.5, "hit": 202.2, "end": 205.4,
     "bird": [(199.5, 367, 433), (200.0, 550, 327), (200.5, 683, 323), (201.0, 800, 393), (201.5, 933, 467),
              (201.9, 1067, 520), (202.2, 1100, 540)],
     "tower": (1110, 360),
     "voices": [("cf_c01_3", "wide", 0.1), ("cf_c01_1", "hit", 0.3), ("cf_c01_4", "collapse", 1.0)],
     "captions": [("COULD YOU DO IT IN ONE?", "wide", 0.1, None), ("ONE SHOT. WHOLE TOWER!", "hit", 0.3, "collapse")]},
    {"id": "C03", "slug": "last_animal_last_robot", "w0": 310.5, "fire": 313.25, "hit": 315.5, "end": 318.0,
     "bird": [(313.25, 467, 367), (313.5, 533, 327), (313.75, 590, 290), (314.0, 717, 277), (314.25, 790, 250),
              (314.5, 843, 233), (314.75, 927, 240), (315.0, 1010, 233), (315.25, 1083, 233), (315.5, 1150, 250)],
     "tower": (1167, 400),
     "extra": {"in": 222.0, "dur": 2.4, "x": 0.5},
     "voices": [("cf_c03_1", "teaser", 0.0), ("cf_c03_2", "follow", 0.4), ("cf_c03_4", "collapse", 1.9)],
     "captions": [("WOULD YOU MAKE IT?", "wide", 0.1, None), ("STEADY...", "follow", 0.2, None)]},
    {"id": "C04", "slug": "stone_thats_mine", "w0": 424.3, "fire": 426.75, "hit": 428.5, "end": 430.5,
     "bird": [(426.75, 417, 400), (427.0, 527, 367), (427.25, 583, 350), (427.5, 667, 327), (427.75, 733, 327),
              (428.0, 850, 300), (428.25, 933, 300), (428.5, 983, 377)],
     "tower": (1170, 420),
     "voices": [("cf_c04_1-2", "wide", 0.4), ("cf_c04_3", "hit", 0.4)],
     "captions": [("STONE WALLS?", "wide", 0.1, None), ("ONE COW. WHOLE FORT.", "hit", 0.4, "collapse")]},
    {"id": "C05", "slug": "eggs_away", "w0": 261.5, "fire": 264.0, "hit": 265.3, "end": 269.6,
     # the game's tutorial tips sit over the sky here: cover them with the same sky from a frame after they go
     "patch": {"from": 269.5, "box": (330, 85, 1270, 235)},
     "bird": [(264.0, 433, 400), (264.25, 550, 367), (264.5, 617, 360), (264.75, 683, 350), (265.0, 793, 350),
              (265.3, 895, 380)],
     "tower": (1050, 430),
     "voices": [("cf_c05_1", "wide", 0.2), ("robot_harvester_cf_c05_3", "collapse", 0.2)],
     "captions": [("TAP MID-AIR FOR POWER!", "wide", 0.1, None), ("EGGS AWAY!", "hit", 0.0, None)]},
    {"id": "C10", "slug": "satisfying_topple", "w0": 362.5, "fire": 364.75, "hit": 366.9, "end": 369.3,
     "bird": [(364.75, 350, 350), (365.0, 493, 383), (365.25, 533, 367), (365.5, 617, 350), (365.75, 683, 350),
              (366.0, 793, 343), (366.25, 860, 343), (366.5, 927, 357), (366.75, 983, 470), (366.9, 1010, 500)],
     "tower": (1150, 420),
     "voices": [],
     "captions": [("WAIT FOR IT...", "follow", 0.0, "hit"), ("SO. SATISFYING.", "collapse", 0.6, None)]},

    # Frozen Tundra (bird tracks from frame differencing, every 4th frame)
    {"id": "FT1", "slug": "tundra_welcome", "src": TUNDRA, "w0": 100.8, "fire": 103.5, "hit": 105.0, "end": 108.0,
     "bird": [(103.5, 451, 427), (103.63, 596, 386), (103.9, 687, 372), (104.17, 775, 360), (104.43, 865, 360),
              (104.7, 951, 367), (104.83, 1020, 401), (105.0, 1100, 450)],
     "tower": (1185, 420),
     "voices": [("cf_c08_1", "wide", 0.2), ("cf_c01_3", "follow", 0.0)],
     "captions": [("WORLD 2: FROZEN TUNDRA", "wide", 0.1, None), ("COLD ROBOTS. HOT CANNON.", "collapse", 0.3, None)]},
    {"id": "FT2", "slug": "percy_nailed_it", "src": TUNDRA, "w0": 217.0, "fire": 219.4, "hit": 220.85, "end": 223.6,
     "bird": [(219.4, 465, 422), (219.53, 595, 388), (219.8, 684, 374), (220.07, 767, 367), (220.33, 857, 370),
              (220.6, 980, 439), (220.85, 1105, 487)],
     "tower": (1130, 410),
     "voices": [("cf_c06_1", "wide", 0.3), ("cf_c06_3", "collapse", 0.5)],
     "captions": [("MEET PERCY.", "wide", 0.1, None), ("NAILED IT.", "collapse", 1.0, None)]},
    {"id": "FT3", "slug": "sled_ride", "src": TUNDRA, "w0": 269.6, "fire": 271.55, "hit": 272.7, "end": 276.2,
     "bird": [(271.55, 520, 400), (271.77, 627, 371), (272.03, 717, 354), (272.3, 804, 343), (272.43, 860, 363),
              (272.57, 905, 403), (272.7, 948, 500)],
     "tower": (1080, 420),
     "voices": [("cf_c01_1", "collapse", 0.0)],
     "captions": [("AIM FOR THE SLED...", "wide", 0.1, None), ("ONE SHOT!", "collapse", 1.0, None)]},
    {"id": "FT4", "slug": "build_it_higher", "src": TUNDRA, "w0": 325.6, "fire": 328.0, "hit": 329.55, "end": 333.0,
     "bird": [(328.0, 500, 410), (328.1, 581, 390), (328.37, 669, 374), (328.63, 757, 363), (328.9, 855, 361),
              (329.17, 941, 366), (329.43, 1038, 421), (329.55, 1100, 470)],
     "tower": (1175, 380),
     "voices": [("robot_overlord_cf_c12_3", "wide", 0.0), ("cf_c01_4", "collapse", 0.4)],
     "captions": [("THEY BUILT IT HIGHER.", "wide", 0.1, None), ("TIMBER!", "collapse", 0.4, None)]},
    {"id": "FT5", "slug": "ice_fort", "src": TUNDRA, "w0": 361.8, "fire": 364.45, "hit": 365.95, "end": 368.6,
     "bird": [(364.45, 540, 400), (364.63, 659, 376), (364.9, 749, 365), (365.17, 843, 361), (365.43, 934, 364),
              (365.7, 1040, 392), (365.83, 1126, 421), (365.95, 1134, 480)],
     "tower": (1140, 400),
     "voices": [("cf_c13_1", "wide", 0.3), ("robot_harvester_cf_c05_3", "collapse", 0.0)],
     "captions": [("ICE FORT?", "wide", 0.1, None), ("NOT ANYMORE.", "collapse", 0.3, None)]},

    # Unlock and swap (Frozen Tundra recording)
    {"id": "NC1", "slug": "new_fury_unlocked", "src": TUNDRA, "segments": [
        {"name": "wreck", "a": 45.4, "b": 47.4, "win": (1150, 430, 1000, 720)},
        {"name": "unlock", "a": 47.45, "b": 50.25, "win": ((800, 360, 900, 720), (800, 330, 640, 640))},
        {"name": "aim", "a": 102.3, "b": 103.5, "win": ((SW / 2, SH / 2, SW, SH), (700, 420, 900, 720))},
        {"name": "follow", "a": 103.5, "b": 105.0, "blend": 0.3,
         "bird": [(103.5, 451, 427), (103.63, 596, 386), (103.9, 687, 372), (104.17, 775, 360), (104.43, 865, 360),
                  (104.7, 951, 367), (104.83, 1020, 401), (105.0, 1100, 450)]},
        {"name": "hit", "a": 105.0, "b": 105.8, "speed": HIT_SPEED, "blend": 0.8, "win": (1185, 420, 405, 720)},
        {"name": "collapse", "a": 105.8, "b": 107.3, "speed": COLLAPSE_SPEED,
         "win": ((1185, 420, 405, 720), (1185, 460, 360, 640))}],
     "voices": [("cf_c06_1", "aim", 0.0), ("cf_c06_3", "collapse", 0.3)],
     "captions": [("CLEAR LEVELS...", "wreck", 0.1, None), ("...UNLOCK NEW FURIES!", "unlock", 0.3, None),
                  ("PERCY'S FIRST SHOT", "aim", 0.0, None), ("NAILED IT.", "collapse", 0.3, None)]},
    {"id": "SW1", "slug": "swap_mid_level", "src": TUNDRA, "segments": [
        {"name": "stuck", "a": 224.6, "b": 226.7, "win": ((SW / 2, SH / 2, SW, SH), (1100, 450, 900, 720))},
        {"name": "swap", "a": 226.75, "b": 231.4, "win": ((800, 380, 720, 720), (800, 400, 620, 720))},
        {"name": "aim", "a": 234.7, "b": 235.9, "win": ((SW / 2, SH / 2, SW, SH), (700, 420, 900, 720))},
        {"name": "follow", "a": 235.9, "b": 237.45, "blend": 0.3,
         "bird": [(235.9, 486, 412), (236.03, 581, 384), (236.3, 670, 369), (236.57, 762, 360), (236.83, 849, 357),
                  (237.1, 940, 360), (237.23, 983, 365), (237.37, 1028, 410), (237.45, 1070, 470)]},
        {"name": "hit", "a": 237.45, "b": 238.25, "speed": HIT_SPEED, "blend": 0.8, "win": (1110, 440, 405, 720)},
        {"name": "collapse", "a": 238.25, "b": 239.75, "speed": COLLAPSE_SPEED,
         "win": ((1110, 440, 405, 720), (1080, 470, 380, 676))}],
     "voices": [("cf_c02_1", "stuck", 0.2), ("cf_c02_3", "swap", 1.5), ("cf_c04_3", "collapse", 0.0)],
     "captions": [("WRONG ANIMAL?", "stuck", 0.1, None), ("SWAP MID-LEVEL!", "swap", 0.2, None),
                  ("BESSIE'S TURN.", "aim", 0.0, None), ("STAGE CLEARED!", "collapse", 1.0, None)]},
]


def ease(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * (3 - 2 * x)


def lerp(a, b, k):
    return tuple(x + (y - x) * k for x, y in zip(a, b))


def clamp(cx, cy, w, h):
    w, h = min(w, SW), min(h, SH)
    return min(max(cx, w / 2), SW - w / 2), min(max(cy, h / 2), SH - h / 2), w, h


class Cut:
    def __init__(self, spec):
        self.spec = s = spec
        hit_end = s["hit"] + HIT_SECONDS
        end = min(s["end"], hit_end + COLLAPSE_MAX * COLLAPSE_SPEED)
        tease = hit_end + 0.45 * (end - hit_end)
        self.stages, t = [], 0.0          # (stage, out_start, out_end, src_start, speed)
        for name, a, b, speed in [("teaser", tease, tease + TEASER * COLLAPSE_SPEED, COLLAPSE_SPEED),
                                  ("wide", max(s["w0"], s["fire"] - WIDE_MAX), s["fire"], 1.0), ("follow", s["fire"], s["hit"], 1.0),
                                  ("hit", s["hit"], hit_end, HIT_SPEED), ("collapse", hit_end, end, COLLAPSE_SPEED)]:
            d = (b - a) / speed
            self.stages.append((name, t, t + d, a, speed))
            t += d
        if "extra" in s:
            e = s["extra"]
            self.stages.append(("extra", t, t + e["dur"], e["in"], 1.0))
            t += e["dur"]
        self.total = t

    def stage(self, name):
        return next(st for st in self.stages if st[0] == name)

    def at(self, name, off):
        return self.stage(name)[1] + off

    def src_time(self, t):
        for name, a, b, s0, speed in self.stages:
            if t < b:
                return name, s0 + (t - a) * speed
        name, a, b, s0, speed = self.stages[-1]
        return name, s0 + (b - a) * speed

    def camera(self, t):
        s = self.spec
        name, ts = self.src_time(t)
        if name == "teaser":
            return clamp(s["tower"][0], s["tower"][1] + 40, 360, 640)
        if name == "extra":
            w = 405
            return clamp(s["extra"].get("x", 0.5) * (SW - w) + w / 2, SH / 2, w, 720)
        wide = (SW / 2, SH / 2, SW, SH)
        bt, bx, by = zip(*s["bird"])
        follow = clamp(float(np.interp(ts, bt, bx)) + 90, float(np.interp(ts, bt, by)) - 40, 620, 620)
        tower_start = clamp(s["tower"][0], s["tower"][1], 405, 720)
        tower_end = clamp(s["tower"][0], s["tower"][1] + 40, 360, 640)
        fire_out = self.stage("wide")[2]
        hit_out = self.stage("follow")[2]
        coll_end = self.stage("collapse")[2]
        zoom_in = min(1.0, fire_out * 0.4)
        zoom_in = min(zoom_in, (fire_out - self.stage("wide")[1]) * 0.6)
        if t < fire_out - zoom_in:
            return wide
        if t < fire_out + 0.2:
            return lerp(wide, follow, ease((t - (fire_out - zoom_in)) / (zoom_in + 0.2)))
        if t < hit_out:
            return follow
        if t < hit_out + 0.8:
            return lerp(follow, tower_start, ease((t - hit_out) / 0.8))
        return lerp(tower_start, tower_end, ease((t - hit_out - 0.8) / max(0.1, coll_end - hit_out - 0.8)))


class SegCut:
    """A short built from a list of segments (unlock / swap shorts): each is a source range at a speed with its own
    camera - "win" (a fixed window, or two to push between), "bird" (follow the animal) or "full" - and eases over
    "blend" seconds from where the previous segment's camera ended."""

    def __init__(self, spec):
        self.spec, self.stages, t = spec, [], 0.0
        for seg in spec["segments"]:
            d = (seg["b"] - seg["a"]) / seg.get("speed", 1.0)
            self.stages.append((seg["name"], t, t + d, seg["a"], seg.get("speed", 1.0)))
            t += d
        self.total = t

    stage, at, src_time = Cut.stage, Cut.at, Cut.src_time

    def _window(self, i, u, ts):
        seg = self.spec["segments"][i]
        if "bird" in seg:
            bt, bx, by = zip(*seg["bird"])
            return clamp(float(np.interp(ts, bt, bx)) + 90, float(np.interp(ts, bt, by)) - 40, 620, 620)
        if "win" in seg:
            w = seg["win"]
            return clamp(*(lerp(w[0], w[1], ease(u)) if isinstance(w[0], tuple) else w))
        return (SW / 2, SH / 2, SW, SH)

    def camera(self, t):
        for i, (name, a, b, s0, speed) in enumerate(self.stages):
            if t < b or i == len(self.stages) - 1:
                break
        u = (t - a) / max(1e-6, b - a)
        win = self._window(i, u, s0 + (t - a) * speed)
        blend = self.spec["segments"][i].get("blend", 0.0)
        if i and t - a < blend:
            pa, pb, ps0, psp = self.stages[i - 1][1:5]
            prev = self._window(i - 1, 1.0, ps0 + (pb - pa) * psp)
            win = lerp(prev, win, ease((t - a) / blend))
        return win


class Reader:
    """Frames from the recording at FPS; seeks again when asked for a time outside the current run."""

    def __init__(self):
        self.p, self.start, self.index, self.frame = None, None, -1, None

    def _open(self, start):
        if self.p:
            self.p.kill()
        self.start, self.index = start, -1
        self.p = subprocess.Popen([FFMPEG, "-v", "error", "-ss", f"{start:.3f}", "-i", str(SRC), "-vf", f"fps={FPS}",
                                   "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)

    def at(self, ts):
        if self.p is None or ts < self.start - 1e-3 or ts > self.start + (self.index + 1) / FPS + 2.0:
            self._open(ts)
        want = max(0, int(round((ts - self.start) * FPS)))
        while self.index < want:
            buf = self.p.stdout.read(SW * SH * 3)
            if len(buf) < SW * SH * 3:
                break
            self.frame = Image.frombuffer("RGB", (SW, SH), buf, "raw", "RGB", 0, 1)
            self.index += 1
        return self.frame

    def close(self):
        if self.p:
            self.p.kill()


def compose(frame, win, captions, t):
    cx, cy, w, h = win
    small = frame.resize((W // 4, int(W // 4 * SH / SW)))
    k = max(W / 4 / small.width, H / 4 / small.height)
    bg = small.resize((int(small.width * k) + 1, int(small.height * k) + 1)).filter(ImageFilter.GaussianBlur(6))
    bg = bg.crop(((bg.width - W // 4) // 2, (bg.height - H // 4) // 2,
                  (bg.width - W // 4) // 2 + W // 4, (bg.height - H // 4) // 2 + H // 4)).resize((W, H))
    bg = Image.eval(bg, lambda v: int(v * 0.55))
    a = w / h
    dw = min(W, H * a)
    fg = frame.resize((int(round(dw)), int(round(dw / a))), Image.LANCZOS,
                      box=(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2))
    bg.paste(fg, ((W - fg.width) // 2, (H - fg.height) // 2))
    for c0, c1, text in captions:
        if c0 <= t < c1:
            draw_caption(bg, text, min(1.0, (t - c0) / 0.15, (c1 - t) / 0.15))
    return bg


def draw_caption(img, text, alpha):
    font = ImageFont.truetype(str(FONTS / "Bangers.ttf"), 120)
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    lines, line = [], ""
    for wd in text.split():
        trial = (line + " " + wd).strip()
        if d.textlength(trial, font=font) > W * 0.8 and line:
            lines.append(line)
            line = wd
        else:
            line = trial
    lines.append(line)
    y = 230
    for ln in lines:
        d.text((W // 2, y), ln, font=font, fill=(255, 214, 40, int(255 * alpha)), anchor="ma",
               stroke_width=8, stroke_fill=(30, 20, 10, int(255 * alpha)))
        y += 130
    img.paste(layer, (0, 0), layer)


def render(spec):
    global SRC
    SRC = spec.get("src", MEADOW)
    cut = SegCut(spec) if "segments" in spec else Cut(spec)
    out = OUT_DIR / f"{spec['id']}_{spec['slug']}.mp4"
    tmp = OUT_DIR / f"_cam_{spec['id']}"
    tmp.mkdir(exist_ok=True)

    # Voices at their stage offsets, never overlapping the previous line.
    placed, free = [], 0.0
    for stem, stage, off in spec["voices"]:
        path = cf_shorts.tightened(cf_shorts.voice_file(stem, "a"))
        at = max(cut.at(stage, off), free)
        placed.append((path, at))
        free = at + cf_shorts.duration(path) + VOICE_GAP
    if free - VOICE_GAP > cut.total:
        print(f"  {spec['id']}: a voice line runs {free - VOICE_GAP - cut.total:.2f} s into the end card")

    caps = []
    for i, (text, stage, off, until) in enumerate(spec["captions"]):
        start = cut.at(stage, off)
        if i == 0 and stage == "wide" and any(st[0] == "teaser" for st in cut.stages):
            start = 0.05                  # the question is on screen from frame 1
        caps.append((start, cut.stage(until or stage)[2], text))

    silent = tmp / "picture.mp4"
    enc = subprocess.Popen([FFMPEG, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                            "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "17",
                            "-pix_fmt", "yuv420p", str(silent)], stdin=subprocess.PIPE)
    reader = Reader()
    patch = None
    if "patch" in spec:
        box = spec["patch"]["box"]
        clean = Reader()
        piece = clean.at(spec["patch"]["from"]).crop(box).copy()
        clean.close()
        mask = Image.new("L", piece.size, 0)
        ImageDraw.Draw(mask).rectangle((18, 18, piece.width - 18, piece.height - 18), fill=255)
        patch = (piece, mask.filter(ImageFilter.GaussianBlur(9)), box)
    for n in range(int(round(cut.total * FPS))):
        t = n / FPS
        _, ts = cut.src_time(t)
        frame = reader.at(ts)
        if patch:
            frame = frame.copy()
            frame.paste(patch[0], patch[2][:2], patch[1])
        enc.stdin.write(compose(frame, clamp(*cut.camera(t)), caps, t).tobytes())
    enc.stdin.close()
    enc.wait()
    reader.close()

    # Game sound, slowed with the picture.
    parts, labels = [], []
    for i, (_, a, b, s0, speed) in enumerate(cut.stages):
        tempo = f",atempo={speed}" if speed != 1 else ""
        parts.append(f"[0:a]atrim={s0:.3f}:{s0 + (b - a) * speed:.3f},asetpts=PTS-STARTPTS{tempo}[a{i}]")
        labels.append(f"[a{i}]")
    parts.append("".join(labels) + f"concat=n={len(cut.stages)}:v=0:a=1,volume=0.45[game]")
    body = tmp / "body.mp4"
    subprocess.run([FFMPEG, "-v", "error", "-y", "-i", str(SRC), "-i", str(silent), "-filter_complex", ";".join(parts),
                    "-map", "1:v", "-map", "[game]", "-c:v", "copy", "-c:a", "aac", "-ar", "48000", "-ac", "2",
                    "-t", f"{cut.total:.3f}", str(body)], check=True)

    tag = cf_shorts.tightened(cf_shorts.voice_file(TAG, "a"))
    tag_at = max(cut.total - TAG_LEAD, free)
    # the end card holds until Bessie's tag has finished (at least END_CARD_SECONDS)
    cf_shorts.END_CARD_SECONDS = max(END_CARD_SECONDS, tag_at + cf_shorts.duration(tag) + 0.25 - cut.total)
    card = cf_shorts.render_end_card(body, tmp)
    joined = tmp / "joined.mkv"
    subprocess.run([FFMPEG, "-v", "error", "-y", "-i", str(body), "-i", str(card), "-filter_complex",
                    "[0:v][0:a][1:v][1:a]concat=n=2:v=1:a=1[v][a]", "-map", "[v]", "-map", "[a]",
                    "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-c:a", "pcm_s16le", str(joined)], check=True)

    lines = placed + [(tag, tag_at)]
    cmd = [FFMPEG, "-v", "error", "-y", "-i", str(joined)]
    for path, _ in lines:
        cmd += ["-i", str(path)]
    parts, mix = [], ["[0:a]"]
    for k, (_, at) in enumerate(lines):
        ms = int(at * 1000)
        parts.append(f"[{k + 1}:a]aresample=48000,adelay={ms}|{ms},volume=1.6[v{k}]")
        mix.append(f"[v{k}]")
    parts.append("".join(mix) + f"amix=inputs={len(mix)}:normalize=0:duration=first,"
                 "loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]")
    subprocess.run(cmd + ["-filter_complex", ";".join(parts), "-map", "0:v", "-map", "[a]", "-c:v", "copy",
                          "-c:a", "aac", "-b:a", "192k", str(out)], check=True)
    shutil.rmtree(tmp)
    print(f"{out.name}  {cut.total + cf_shorts.END_CARD_SECONDS:.1f} s", flush=True)


def main():
    want = set(sys.argv[1:])
    for spec in SHORTS:
        if not want or spec["id"] in want:
            render(spec)


if __name__ == "__main__":
    main()
