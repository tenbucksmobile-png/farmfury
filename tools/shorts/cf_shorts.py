"""Farm Fury Cannonfire - January 2027 shorts (docs/marketing/Cannonfire_January_2027_Plan.md).

Every short in the plan is described in shorts_spec.py: its shots (what the picture should be), the on-screen hook
text, the voice lines with their burned-in captions, sound effects and the shared end card. This script turns a spec
into a finished 1080x1920 / 30 fps / -14 LUFS mp4 following the plan's production rules (section 3):

  - the voice starts at 0.0 s, the hook sits in the top third for the first ~1.5 s, captions lower-middle,
  - text stays out of the bottom 20% and the right 15% (platform buttons),
  - the last 1.5 s is the end card ("FREE on iPhone and Android", both badges), which fades back into frame 1 (loop).

Footage: shots.json maps a shot id (e.g. "c01_tower_falls") to a recording and an in-point:
    {"c01_tower_falls": {"src": "D:/rec/w1_session.mp4", "in": 83.4, "x": 0.62, "speed": 1.0}}
"x" is where the 9:16 window sits across a landscape recording (0 = left edge, 1 = right edge, default 0.5);
"fit": true shows the whole landscape frame over a blurred copy instead (wide shots, the pan, world montages);
"speed" < 1 slows a shot down (0.5 = half speed). A shot with no entry renders as a labelled placeholder card, so
every short can be rendered as an animatic before any gameplay is recorded (timing, voices, captions, end card).

    python tools/shorts/cf_shorts.py                 # every short
    python tools/shorts/cf_shorts.py C01 C05         # just these
    python tools/shorts/cf_shorts.py C01 --take b    # use the "_b" voice takes
    python tools/shorts/cf_shorts.py --endcard       # only (re)draw the end card PNG

Output: FarmFury_Technical/FarmFury_Artwork/Video/FarmFury_Cannonfire/January/<id>_<slug>.mp4 (+ _animatic when any
shot is still a placeholder).
"""

import argparse
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import shorts_spec  # noqa: E402

DESKTOP = HERE.parents[2]
REPO = HERE.parents[1]
ART = DESKTOP / "FarmFury_Technical/FarmFury_Artwork"
VIDEO = ART / "Video"
VOICES = VIDEO / "Eleven_Audio"
ROBOT_VOICES = VIDEO / "Robot_Voices"
OUT = VIDEO / "FarmFury_Cannonfire/January"
FFMPEG_BIN = DESKTOP / "FarmFury_Arcade/Tools/content-pipeline/bin/ffmpeg-9.0.2-essentials_build/bin"
FFMPEG = str(FFMPEG_BIN / "ffmpeg.exe")
FFPROBE = str(FFMPEG_BIN / "ffprobe.exe")
FONTS = DESKTOP / "FarmFury_Arcade/Assets/TextMesh Pro/Examples & Extras/Fonts"
HOOK_FONT = FONTS / "Bangers.ttf"
CAPTION_FONT = FONTS / "Anton.ttf"
LOGO = ART / "Cannonfire/Logo_C.png"
POSTER = REPO / "unity/Assets/Sprites/UI/LandingPage.png"
BADGE_APPLE = DESKTOP / "FarmFury_Arcade/Tools/storyline/assets/app-store-badge.png"
BADGE_GOOGLE = DESKTOP / "FarmFury_Arcade/Tools/storyline/assets/google-play-badge.png"
SFX_DIR = REPO / "unity/Assets/Audio"
SHOTS_JSON = HERE / "shots.json"

W, H, FPS = 1080, 1920, 30
END_CARD_SECONDS = 1.5
LOOP_FADE = 0.3            # the end card fades back into frame 1 over its last 0.3 s
SAFE_RIGHT = 0.85          # keep text left of 85% of the width
SAFE_BOTTOM = 0.80         # and above 80% of the height
TEXT_CX = int(W * (0.06 + SAFE_RIGHT) / 2)   # text centre inside the safe area
TEXT_MAX_W = int(W * (SAFE_RIGHT - 0.06))
HOOK_Y = int(H * 0.14)
CAPTION_Y = int(H * 0.62)
VOICE_GAP = 0.12           # minimum gap between two voice lines
GAME_AUDIO_VOLUME = 0.55   # gameplay sound under the voices


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode != 0:
        sys.exit("ffmpeg failed:\n" + " ".join(map(str, cmd)) + "\n" + r.stderr[-3000:])
    return r


def duration(path):
    r = run([FFPROBE, "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)])
    return float(r.stdout.strip())


def strip_emoji(text):
    # The display fonts have no emoji; the captions on the platforms carry them instead.
    return re.sub(r"[\U0001F000-\U0001FFFF\u2600-\u27BF\uFE0F\u200D]", "", text).strip()


# --- drawing ---------------------------------------------------------------------------------------------------

def _fit_font(path, text, size, max_w, min_size=40):
    while size > min_size:
        font = ImageFont.truetype(str(path), size)
        if ImageDraw.Draw(Image.new("RGBA", (1, 1))).textlength(text, font=font) <= max_w:
            return font
        size -= 4
    return ImageFont.truetype(str(path), min_size)


def _wrap(text, font, max_w):
    words, lines, line = text.split(), [], ""
    d = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    for w in words:
        trial = (line + " " + w).strip()
        if d.textlength(trial, font=font) <= max_w or not line:
            line = trial
        else:
            lines.append(line)
            line = w
    if line:
        lines.append(line)
    return lines


def text_layer(text, kind):
    """A full-frame transparent PNG with one block of text: 'hook' (top third, big, yellow) or 'caption'."""
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    text = strip_emoji(text)
    if kind == "hook":
        font = ImageFont.truetype(str(HOOK_FONT), 128)
        lines = _wrap(text.upper(), font, TEXT_MAX_W)
        if len(lines) > 2:
            font = ImageFont.truetype(str(HOOK_FONT), 100)
            lines = _wrap(text.upper(), font, TEXT_MAX_W)
        fill, stroke, y, step = (255, 214, 40), 10, HOOK_Y, int(font.size * 1.02)
    elif kind == "caption_top":   # a smaller label in the top third (world names, "3 seconds earlier...")
        font = ImageFont.truetype(str(CAPTION_FONT), 84)
        lines = _wrap(text, font, TEXT_MAX_W)
        fill, stroke, y, step = (255, 255, 255), 8, HOOK_Y + 40, int(font.size * 1.18)
    else:
        font = ImageFont.truetype(str(CAPTION_FONT), 72)
        lines = _wrap(text, font, TEXT_MAX_W)
        fill, stroke, y, step = (255, 255, 255), 8, CAPTION_Y, int(font.size * 1.18)
    for line in lines:
        d.text((TEXT_CX, y), line, font=font, fill=fill, anchor="ma", stroke_width=stroke, stroke_fill=(0, 0, 0))
        y += step
    return img


def poster_background(blur=18, darken=0.45):
    src = Image.open(POSTER).convert("RGB")
    scale = H / src.height
    src = src.resize((round(src.width * scale), H), Image.LANCZOS)
    left = (src.width - W) // 2
    bg = src.crop((left, 0, left + W, H)).filter(ImageFilter.GaussianBlur(blur))
    return Image.eval(bg, lambda v: int(v * darken))


def next_part_card(path, text):
    """C15a/b end on a cliffhanger card instead of the store end card: the logo, 'PART 2 TOMORROW', follow."""
    img = poster_background().convert("RGBA")
    d = ImageDraw.Draw(img)
    logo = Image.open(LOGO).convert("RGBA")
    lw = 700
    logo = logo.resize((lw, round(logo.height * lw / logo.width)), Image.LANCZOS)
    img.alpha_composite(logo, ((W - lw) // 2, 300))
    y = 300 + logo.height + 80
    font = ImageFont.truetype(str(HOOK_FONT), 150)
    for line in _wrap(strip_emoji(text).upper(), font, TEXT_MAX_W):
        d.text((W // 2, y), line, font=font, fill=(255, 214, 40), anchor="ma", stroke_width=12, stroke_fill=(0, 0, 0))
        y += 160
    d.text((W // 2, y + 40), "Follow so you don't miss it", font=ImageFont.truetype(str(CAPTION_FONT), 72),
           fill=(255, 255, 255), anchor="ma", stroke_width=7, stroke_fill=(0, 0, 0))
    img.convert("RGB").save(path)
    return path


def end_card(path):
    img = poster_background().convert("RGBA")
    d = ImageDraw.Draw(img)
    logo = Image.open(LOGO).convert("RGBA")
    lw = 880
    logo = logo.resize((lw, round(logo.height * lw / logo.width)), Image.LANCZOS)
    img.alpha_composite(logo, ((W - lw) // 2, 250))
    y = 250 + logo.height + 40
    d.text((W // 2, y), "FREE", font=ImageFont.truetype(str(HOOK_FONT), 200), fill=(255, 214, 40), anchor="ma",
           stroke_width=12, stroke_fill=(0, 0, 0))
    d.text((W // 2, y + 210), "on iPhone and Android", font=ImageFont.truetype(str(CAPTION_FONT), 78),
           fill=(255, 255, 255), anchor="ma", stroke_width=7, stroke_fill=(0, 0, 0))
    bh = 120
    apple = Image.open(BADGE_APPLE).convert("RGBA")
    google = Image.open(BADGE_GOOGLE).convert("RGBA")
    apple = apple.resize((round(apple.width * bh / apple.height), bh), Image.LANCZOS)
    # Google's badge art carries ~16% transparent padding top and bottom; scale it so the visible badges match.
    gh = round(bh * 1.32)
    google = google.resize((round(google.width * gh / google.height), gh), Image.LANCZOS)
    gap = 30
    total = apple.width + gap + google.width
    by = y + 360
    img.alpha_composite(apple, ((W - total) // 2, by))
    img.alpha_composite(google, ((W - total) // 2 + apple.width + gap, by + (bh - gh) // 2))
    d.text((W // 2, by + bh + 60), "www.farmfurygames.com", font=ImageFont.truetype(str(CAPTION_FONT), 70),
           fill=(255, 214, 40), anchor="ma", stroke_width=7, stroke_fill=(0, 0, 0))
    img.convert("RGB").save(path)
    return path


def placeholder(path, shot_id, note):
    img = poster_background(blur=30, darken=0.3).convert("RGBA")
    d = ImageDraw.Draw(img)
    d.rectangle((60, 520, W - 60, 1280), outline=(255, 214, 40), width=6)
    story = note.startswith("STORY:")
    d.text((W // 2, 570), "STORY SCENE GOES HERE" if story else "GAMEPLAY GOES HERE", font=ImageFont.truetype(str(HOOK_FONT), 84), fill=(255, 214, 40),
           anchor="ma")
    font = ImageFont.truetype(str(CAPTION_FONT), 52)
    y = 720
    for line in _wrap(strip_emoji(note), font, W - 200):
        d.text((W // 2, y), line, font=font, fill=(255, 255, 255), anchor="ma")
        y += 66
    d.text((W // 2, 1050), shot_id, font=ImageFont.truetype(str(CAPTION_FONT), 40), fill=(180, 180, 180), anchor="ma")
    img.convert("RGB").save(path)
    return path


# --- voices ------------------------------------------------------------------------------------------------------

def voice_file(stem, take):
    """cf_c01_1 -> Eleven_Audio/cf_c01_1_a.mp3; robot_* -> Robot_Voices/<stem>[_b].wav (processed by robot_fx.py)."""
    if stem.startswith("robot_"):
        p = ROBOT_VOICES / (stem + ("_b" if take == "b" else "") + ".wav")
    else:
        p = VOICES / f"{stem}_{take}.mp3"
    if not p.exists():
        sys.exit(f"Missing voice file {p}")
    return p


def tightened(path):
    """A copy of a voice line without the silence ElevenLabs leaves at both ends and with pauses inside the line cut
    to 0.2 s (shorts are paced tighter than the episodes). Cached in OUT/_voice_cache."""
    cache = OUT / "_voice_cache"
    cache.mkdir(parents=True, exist_ok=True)
    out = cache / (path.stem + ".wav")
    if not out.exists() or out.stat().st_mtime < path.stat().st_mtime:
        edge = "silenceremove=start_periods=1:start_threshold=-42dB:start_silence=0.03"
        run([FFMPEG, "-y", "-i", str(path), "-af",
             f"{edge},areverse,{edge},areverse,"
             "silenceremove=stop_periods=-1:stop_duration=0.2:stop_threshold=-42dB:stop_silence=0.2",
             "-ar", "48000", "-ac", "2", str(out)])
    return out


def lay_out(spec, take):
    """Keeps every voice line with the shot it was written for. A line starts at its planned offset inside its shot,
    or just after the previous line ends; a shot grows to hold its lines. On-screen texts move with their shot too.
    Returns (shots with final durations, placed voices, placed texts, warnings)."""
    shots = [dict(s) for s in spec["shots"]]
    planned_starts, t = [], 0.0
    for s in shots:
        planned_starts.append(t)
        t += s["dur"]

    def shot_of(at):
        for i in range(len(shots) - 1, -1, -1):
            if at >= planned_starts[i] - 1e-6:
                return i
        return 0

    voices = []
    for v in spec["voice"]:
        path = tightened(voice_file(v["file"], v.get("take", take)))
        voices.append({**v, "path": path, "dur": duration(path), "shot": shot_of(v["at"])})

    placed, warnings, new_starts = [], [], []
    start, t_free = 0.0, 0.0
    for i, s in enumerate(shots):
        new_starts.append(start)
        end = start + s["dur"]
        for v in (v for v in voices if v["shot"] == i):
            at = max(start + v["at"] - planned_starts[i], t_free)
            placed.append({"path": v["path"], "at": at, "dur": v["dur"], "caption": v.get("caption")})
            t_free = at + v["dur"] + VOICE_GAP
            if not v.get("spans"):          # a "spans" line runs on over the next shots (C09's montage)
                end = max(end, at + v["dur"] + 0.15)
        if end > start + s["dur"] + 0.01:
            warnings.append(f"  {s['id']} lengthened {end - start - s['dur']:.2f} s to hold its voice lines")
            s["dur"] = end - start
        start = end
    overrun = t_free - VOICE_GAP + 0.15 - start
    if overrun > 0.01:
        shots[-1]["dur"] += overrun
        warnings.append(f"  {shots[-1]['id']} lengthened {overrun:.2f} s for a line that spans shots")

    texts = []
    for tx in spec.get("texts", []):
        i = shot_of(tx["t"][0])
        shift = new_starts[i] - planned_starts[i]
        a, b = tx["t"][0] + shift, tx["t"][1] + shift
        if i < len(shots) and abs(tx["t"][1] - (planned_starts[i] + spec["shots"][i]["dur"])) < 0.05:
            b = new_starts[i] + shots[i]["dur"]          # a text that ran to the end of its shot still does
        texts.append({**tx, "t": [a, b]})
    return shots, placed, texts, warnings


# --- rendering ---------------------------------------------------------------------------------------------------

def render_shot(shot, dur, footage, tmp, idx):
    out = tmp / f"seg_{idx:02d}.mp4"
    src = footage.get(shot["id"])
    if not src:
        png = placeholder(tmp / f"ph_{idx:02d}.png", shot["id"], shot["note"])
        run([FFMPEG, "-y", "-loop", "1", "-framerate", str(FPS), "-t", f"{dur:.3f}", "-i", str(png),
             "-f", "lavfi", "-t", f"{dur:.3f}", "-i", "anullsrc=r=48000:cl=stereo",
             "-vf", f"scale={W}:{H},format=yuv420p", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
             "-c:a", "aac", "-shortest", str(out)])
        return out, False
    speed = float(src.get("speed", 1.0))
    src_len = dur * speed
    if src.get("fit"):
        vf = (f"[0:v]setpts=PTS/{speed},fps={FPS},split[a][b];"
              f"[a]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},boxblur=30:2,eq=brightness=-0.15[bg];"
              f"[b]scale={W}:-2[fg];[bg][fg]overlay=0:(H-h)/2,format=yuv420p,tpad=stop_mode=clone:stop_duration={dur:.3f}[v]")
    else:
        x = float(src.get("x", 0.5))
        vf = (f"[0:v]setpts=PTS/{speed},fps={FPS},scale=-2:{H},"
              f"crop={W}:{H}:(iw-{W})*{x:.3f}:0,format=yuv420p,tpad=stop_mode=clone:stop_duration={dur:.3f}[v]")
    # tpad / apad: a source shorter than the shot holds its last frame (2026-12-18: short Kling clips cut the
    # segment short and the picture drifted ahead of the voices); -t below trims to the shot length.
    af = f"[0:a]atempo={max(speed, 0.5):.3f},volume={GAME_AUDIO_VOLUME},apad[a]" if speed != 1 else \
        f"[0:a]volume={GAME_AUDIO_VOLUME},apad[a]"
    run([FFMPEG, "-y", "-ss", f"{float(src['in']):.3f}", "-t", f"{src_len:.3f}", "-i", str(src["src"]),
         "-filter_complex", vf + ";" + af, "-map", "[v]", "-map", "[a]", "-t", f"{dur:.3f}",
         "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-c:a", "aac", "-ar", "48000", "-ac", "2", str(out)])
    return out, True


def render_end_card(first_segment, tmp, next_part=None):
    card = next_part_card(tmp / "endcard.png", next_part) if next_part else end_card(tmp / "endcard.png")
    first = tmp / "first_frame.png"
    run([FFMPEG, "-y", "-i", str(first_segment), "-frames:v", "1", str(first)])
    out = tmp / "seg_end.mp4"
    hold = END_CARD_SECONDS - LOOP_FADE
    run([FFMPEG, "-y", "-loop", "1", "-framerate", str(FPS), "-t", f"{END_CARD_SECONDS:.3f}", "-i", str(card),
         "-loop", "1", "-framerate", str(FPS), "-t", f"{LOOP_FADE + 0.05:.3f}", "-i", str(first),
         "-f", "lavfi", "-t", f"{END_CARD_SECONDS:.3f}", "-i", "anullsrc=r=48000:cl=stereo",
         "-filter_complex", f"[0:v]scale={W}:{H},setsar=1,format=yuv420p[c];[1:v]scale={W}:{H},setsar=1,format=yuv420p[f];"
                            f"[c][f]xfade=transition=fade:duration={LOOP_FADE}:offset={hold:.3f}[v]",
         "-map", "[v]", "-map", "2:a", "-t", f"{END_CARD_SECONDS:.3f}",
         "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-c:a", "aac", str(out)])
    return out


def render(spec, take, footage):
    OUT.mkdir(parents=True, exist_ok=True)
    shots, voices, texts, warnings = lay_out(spec, take)
    body = sum(s["dur"] for s in shots)

    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        segs, real = [], []
        for i, s in enumerate(shots):
            seg, is_real = render_shot(s, s["dur"], footage, tmp, i)
            segs.append(seg)
            real.append(is_real)
        segs.append(render_end_card(segs[0], tmp, spec.get("next_part")))
        listing = tmp / "concat.txt"
        listing.write_text("".join(f"file '{p.as_posix()}'\n" for p in segs), encoding="utf-8")
        joined = tmp / "joined.mp4"
        run([FFMPEG, "-y", "-f", "concat", "-safe", "0", "-i", str(listing), "-c", "copy", str(joined)])

        # Text overlays: hooks / on-screen texts from the spec, plus one caption per voice line.
        layers = []
        for t in texts:
            layers.append((text_layer(t["text"], t.get("kind", "hook")), t["t"][0], t["t"][1]))
        captioned = sorted((v for v in voices if v["caption"]), key=lambda v: v["at"])
        for i, v in enumerate(captioned):
            end = v["at"] + v["dur"] + 0.25
            if i + 1 < len(captioned):                      # clear before the next caption (2026-12-18: they overlapped)
                end = min(end, captioned[i + 1]["at"] - 0.02)
            layers.append((text_layer(v["caption"], "caption"), v["at"], end))

        inputs = ["-i", str(joined)]
        for n, (img, _, _) in enumerate(layers):
            p = tmp / f"txt_{n:02d}.png"
            img.save(p)
            inputs += ["-loop", "1", "-framerate", str(FPS), "-i", str(p)]
        audio_base = 1 + len(layers)
        for v in voices:
            inputs += ["-i", str(v["path"])]
        sfx = spec.get("sfx", [])
        for s in sfx:
            inputs += ["-i", str(SFX_DIR / s["file"])]

        fc, last = [], "[0:v]"
        for n, (_, a, b) in enumerate(layers):
            b = min(b, body)
            fc.append(f"{last}[{n + 1}:v]overlay=0:0:enable='between(t,{a:.3f},{b:.3f})':shortest=1[v{n}]")
            last = f"[v{n}]"
        fc.append(f"{last}format=yuv420p[vout]")
        mix = ["[0:a]"]
        for n, v in enumerate(voices):
            ms = int(v["at"] * 1000)
            fc.append(f"[{audio_base + n}:a]aresample=48000,adelay={ms}|{ms},volume=1.6[vo{n}]")
            mix.append(f"[vo{n}]")
        for n, s in enumerate(sfx):
            ms = int(s["at"] * 1000)
            fc.append(f"[{audio_base + len(voices) + n}:a]aresample=48000,adelay={ms}|{ms},"
                      f"volume={s.get('volume', 0.8)}[fx{n}]")
            mix.append(f"[fx{n}]")
        fc.append("".join(mix) + f"amix=inputs={len(mix)}:duration=first:normalize=0[aout]")

        # Pass 1: picture + an un-normalised float mix. Pass 2: loudness to -14 LUFS (one pass of loudnorm over the
        # whole mix including the silent end card produced NaNs in the AAC encoder).
        length = f"{body + END_CARD_SECONDS:.3f}"
        video = tmp / "video.mp4"
        mixwav = tmp / "mix.wav"
        run([FFMPEG, "-y", *inputs, "-filter_complex", ";".join(fc), "-map", "[vout]", "-t", length, "-r", str(FPS),
             "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p", "-an", str(video),
             "-map", "[aout]", "-t", length, "-c:a", "pcm_f32le", "-ar", "48000", str(mixwav)])

        suffix = "" if all(real) else "_animatic"
        out = OUT / f"{spec['id']}_{spec['slug']}{suffix}.mp4"
        run([FFMPEG, "-y", "-i", str(video), "-i", str(mixwav),
             "-af", "loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000", "-map", "0:v", "-map", "1:a",
             "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-t", length,
             "-movflags", "+faststart", str(out)])
    missing = [s["id"] for s, r in zip(shots, real) if not r]
    return out, body + END_CARD_SECONDS, warnings, missing


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ids", nargs="*", help="short ids (C01 ...); default: all")
    ap.add_argument("--take", default="a", choices=["a", "b"], help="voice take for every line (default a)")
    ap.add_argument("--endcard", action="store_true", help="only draw the end card PNG")
    args = ap.parse_args()

    OUT.mkdir(parents=True, exist_ok=True)
    if args.endcard:
        print(end_card(OUT / "EndCard.png"))
        return
    footage = json.loads(SHOTS_JSON.read_text(encoding="utf-8")) if SHOTS_JSON.exists() else {}
    wanted = {i.upper() for i in args.ids}
    for spec in shorts_spec.SHORTS:
        if wanted and spec["id"].upper() not in wanted:
            continue
        out, length, warnings, missing = render(spec, args.take, footage)
        print(f"{spec['id']}  {length:5.1f} s  {out.name}")
        for w in warnings:
            print(w)
        if missing:
            print(f"  placeholders: {', '.join(missing)}")


if __name__ == "__main__":
    main()
