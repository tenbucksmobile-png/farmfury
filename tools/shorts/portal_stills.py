"""Browser-portal stills (2026-12-22, user: "a media image for both itch and crazygames to be included in our January
schedule ... with links and logo"). Same family as social_stills.py: Cannonfire logo top-left with a yellow headline,
4:5 feed + 9:16 story. Middle: real Meadow Ruins gameplay in a framed "screen" over the blurred title poster. Bottom:
where to play (the address in big type - links in an image are not clickable, the caption / bio carries the link) and
www.farmfurygames.com. Portal names are plain text: no itch.io / CrazyGames logos (their marks, not ours).

    python tools/shorts/portal_stills.py

Output: FarmFury_Artwork/Video/FarmFury_Cannonfire/Social_Stills/11_itch_{feed,story}.jpg, 12_crazygames_{...}.jpg
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cf_shorts import CAPTION_FONT, HOOK_FONT, LOGO  # noqa: E402
from social_stills import OUT, SIZES, cover, fade  # noqa: E402

ART = Path(r"C:\Users\Personel\Desktop\FarmFury_Technical\FarmFury_Artwork\Cannonfire\Itch")
POSTER = Path(r"C:\Users\Personel\Desktop\FarmFury\unity\Assets\Sprites\UI\LandingTitle.png")
YELLOW, WHITE, BLACK, CREAM = (255, 214, 40), (255, 255, 255), (0, 0, 0), (255, 240, 205)

PORTALS = [
    # id, headline, shots (story uses both, feed the first), where-line, address, small note
    ("11_itch", ["PLAY FREE", "IN YOUR BROWSER"], ["screenshot_2.png", "screenshot_5.png"],
     "NOW ON ITCH.IO", "farmfury-games.itch.io/farmfury-cannonfire", "No download. Desktop and mobile."),
    ("12_crazygames", ["PLAY FREE", "ON CRAZYGAMES"], ["screenshot_1.png", "screenshot_6.png"],
     "SEARCH \"FARM FURY CANNONFIRE\"", "crazygames.com", "No download. Straight in your browser."),
]


def screen(path, width):
    """A gameplay frame as a rounded 'screen' with a wooden rim and a soft shadow (returns RGBA incl. shadow pad)."""
    shot = Image.open(path).convert("RGB")
    cw = round(shot.height * 16 / 9)   # 16:9 crop of the 20:9 phone recording (cannon to the right-hand HUD)
    x0 = round((shot.width - cw) * 0.5)
    shot = shot.crop((x0, 0, x0 + cw, shot.height))
    h = round(shot.height * width / shot.width)
    shot = shot.resize((width, h), Image.LANCZOS)
    rim, r, pad = 14, 30, 40
    W, H = width + 2 * rim, h + 2 * rim
    out = Image.new("RGBA", (W + 2 * pad, H + 2 * pad), (0, 0, 0, 0))
    sh = Image.new("L", out.size, 0)
    ImageDraw.Draw(sh).rounded_rectangle((pad, pad + 14, pad + W, pad + H + 14), r + rim, fill=170)
    out.putalpha(sh.filter(ImageFilter.GaussianBlur(18)))
    frame = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(frame).rounded_rectangle((0, 0, W - 1, H - 1), r + rim, fill=(120, 72, 30, 255),
                                            outline=(255, 200, 90, 255), width=4)
    m = Image.new("L", (width, h), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, width - 1, h - 1), r, fill=255)
    frame.paste(shot, (rim, rim), m)
    out.alpha_composite(frame, (pad, pad))
    return out, pad


def fit_text(d, text, font_path, max_w, start, stroke):
    s = start
    while s > 24:
        f = ImageFont.truetype(str(font_path), s)
        if d.textlength(text, font=f) + 2 * stroke <= max_w:
            return f
        s -= 2
    return ImageFont.truetype(str(font_path), s)


def build(portal, size):
    sid, headline, shots, where, address, note = portal
    W, H = SIZES[size]
    story = size == "story"
    bg = cover(Image.open(POSTER).convert("RGB"), W, H, 0.5).filter(ImageFilter.GaussianBlur(14))
    img = bg.convert("RGBA")
    img.alpha_composite(Image.new("RGBA", (W, H), (25, 14, 6, 150)))

    # Top: logo + headline (as social_stills.build).
    top_y = 140 if story else 28
    logo = Image.open(LOGO).convert("RGBA")
    logo = logo.crop(logo.getbbox())
    lw = 250 if story else 230
    logo = logo.resize((lw, round(logo.height * lw / logo.width)), Image.LANCZOS)
    img.alpha_composite(fade(W, top_y + logo.height + 90, True, 170), (0, 0))
    d = ImageDraw.Draw(img)
    img.alpha_composite(logo, (28, top_y))
    left, right = 28 + lw + 24, W - 30
    size_px = 96
    while True:
        hf = ImageFont.truetype(str(HOOK_FONT), size_px)
        widest = max(d.textlength(line, font=hf) for line in headline)
        block = len(headline) * (size_px + 4)
        if (widest + 18 <= right - left and block <= logo.height + 20) or size_px <= 48:
            break
        size_px -= 4
    y = top_y + (logo.height - block) // 2
    for line in headline:
        d.text(((left + right) // 2, y), line, font=hf, fill=YELLOW, anchor="ma", stroke_width=8, stroke_fill=BLACK)
        y += size_px + 4

    # Middle: gameplay screen(s).
    y = top_y + logo.height + (40 if story else 30)
    for name in (shots if story else shots[:1]):
        s, pad = screen(ART / name, W - (320 if story else 100))
        img.alpha_composite(s, ((W - s.width) // 2, y - pad))
        y += s.height - 2 * pad + (36 if story else 0)

    # Bottom band: where to play, the address, the note, the website.
    bottom = H - (230 if story else 60)
    img.alpha_composite(fade(W, round(H * 0.34), False, 215), (0, H - round(H * 0.34)))
    d = ImageDraw.Draw(img)
    wf = ImageFont.truetype(str(CAPTION_FONT), 52)
    d.text((W // 2, bottom), "www.farmfurygames.com", font=wf, fill=YELLOW, anchor="md", stroke_width=6,
           stroke_fill=BLACK)
    nf = ImageFont.truetype(str(CAPTION_FONT), 42)
    d.text((W // 2, bottom - 82), note, font=nf, fill=CREAM, anchor="md", stroke_width=5, stroke_fill=BLACK)
    af = fit_text(d, address, HOOK_FONT, W - 70, 84, 8)
    ay = bottom - 150
    d.text((W // 2, ay), address, font=af, fill=WHITE, anchor="md", stroke_width=8, stroke_fill=BLACK)
    pf = fit_text(d, where, CAPTION_FONT, W - 90, 64, 6)
    d.text((W // 2, ay - af.size - 22), where, font=pf, fill=YELLOW, anchor="md", stroke_width=6, stroke_fill=BLACK)
    return img.convert("RGB")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for p in PORTALS:
        for size in SIZES:
            out = OUT / f"{p[0]}_{size}.jpg"
            build(p, size).save(out, quality=92)
            print(out)


if __name__ == "__main__":
    main()
