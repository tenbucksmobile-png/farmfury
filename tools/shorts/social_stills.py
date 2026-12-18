"""Social media stills from the Kling story art (2026-12-18, user: "take the images kling generated (for the videos)
and create stills for social media - google and apple ... downloads with the website at the bottom; with cannonfire
logo at the top").

Each still comes out twice: 1080x1350 (4:5 feed post: Instagram / Facebook / X) and 1080x1920 (9:16: stories,
TikTok photo posts). Layout: Cannonfire logo top-centre over a dark fade, a short headline, the art cover-fitted,
then a bottom band: "FREE on iPhone and Android", the App Store + Google Play badges, www.farmfurygames.com.

    python tools/shorts/social_stills.py            # all
    python tools/shorts/social_stills.py ducky      # names containing "ducky"

Output: FarmFury_Artwork/Video/FarmFury_Cannonfire/Social_Stills/<id>_feed.jpg / <id>_story.jpg
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cf_shorts import BADGE_APPLE, BADGE_GOOGLE, CAPTION_FONT, HOOK_FONT, LOGO  # noqa: E402

VIDEO = Path(r"C:\Users\Personel\Desktop\FarmFury_Technical\FarmFury_Artwork\Video")
OUT = VIDEO / "FarmFury_Cannonfire" / "Social_Stills"
YELLOW, WHITE, BLACK = (255, 214, 40), (255, 255, 255), (0, 0, 0)

# id, art, headline (13+ tone; topple / knock over, never explode / destroy), focus (0 top .. 1 bottom of the art kept),
# optional story drop (px the art moves down, for a subject at the very top)
STILLS = [
    ("01_the_wall", "C15_Clips/stills/c15a_cluck_wall.png", ["FULL SPEED.", "STRAIGHT THROUGH..."], 0.95),
    ("02_percy_nope", "C15_Clips/stills/c15a_percy.png", ["CAN'T ROLL", "WITH THAT."], 0.55),
    ("03_bessie_idea", "C15_Clips/stills/c15a_bessie.png", ["CAN'T GO THROUGH IT?", "GO OVER IT."], 0.5),
    ("04_workshop", "C15_Clips/stills/c15b_workshop.png", ["BUILT IN A BARN.", "AIMED AT ROBOTS."], 0.5),
    ("05_billy_loads", "Ep15_Clips/stills/15.2_billy.png", ["HEAD FIRST.", "QUESTIONS LATER."], 0.5),
    ("06_barrel_ride", "C15_Clips/stills/c15c_barrel.png", ["PULL. AIM.", "TOPPLE."], 0.5),
    ("07_pick_three", "Ep16_Clips/stills/16.1_trio.png", ["PICK YOUR THREE."], 0.6),
    ("08_ducky_swirls", "Ep16_Clips/stills/16.4_ducky.png", ["JUST GO", "WITH THE FLOW."], 0.45),
    ("09_horace_ringers", "Ep17_Clips/stills/17.3_horace.png", ["TWO HORSESHOES.", "TWO RINGERS."], 0.45),
    ("10_mothership", "Ep17_Clips/stills/17.4_mothership.png", ["THEY BUILT HIGHER.", "WE AIM HIGHER."], 0.4),
]

SIZES = {"feed": (1080, 1350), "story": (1080, 1920)}


def cover(img, w, h, focus):
    s = max(w / img.width, h / img.height)
    img = img.resize((round(img.width * s), round(img.height * s)), Image.LANCZOS)
    x = (img.width - w) // 2
    y = round((img.height - h) * focus)
    return img.crop((x, y, x + w, y + h))


def fade(w, h, top, alpha):
    """A black band that fades out: top=True dark at the top edge, else dark at the bottom edge."""
    g = Image.new("L", (1, h))
    for i in range(h):
        t = i / (h - 1)
        g.putpixel((0, i), round(alpha * ((1 - t) if top else t) ** 1.3))
    band = Image.new("RGBA", (w, h), BLACK + (0,))
    band.putalpha(g.resize((w, h)))
    return band


def badges(height):
    apple = Image.open(BADGE_APPLE).convert("RGBA")
    google = Image.open(BADGE_GOOGLE).convert("RGBA")
    apple = apple.resize((round(apple.width * height / apple.height), height), Image.LANCZOS)
    gh = round(height * 1.32)   # Google's badge carries ~16% transparent padding top and bottom
    google = google.resize((round(google.width * gh / google.height), gh), Image.LANCZOS)
    return apple, google, gh


def build(art_path, headline, focus, size, drop=0):
    W, H = SIZES[size]
    story = size == "story"
    art = cover(Image.open(art_path).convert("RGB"), W, H, focus)
    if drop:   # push the art down (its subject sits behind the logo); the gap is the art's own top, blurred
        from PIL import ImageFilter
        base = art.resize((W, H)).filter(ImageFilter.GaussianBlur(30))
        base.paste(art, (0, drop))
        art = base
    img = art.convert("RGBA")
    # Logo small in the top-left corner, headline at the top beside it (2026-12-18, user: the big centred logo was
    # "too overwhelming"); the fades are kept short so the art shows.
    top_y = 140 if story else 28            # story: below the app's top bar
    logo = Image.open(LOGO).convert("RGBA")
    logo = logo.crop(logo.getbbox())
    lw = 250 if story else 230
    logo = logo.resize((lw, round(logo.height * lw / logo.width)), Image.LANCZOS)
    top_h = top_y + logo.height + 90
    bot_h = round(H * (0.27 if story else 0.33))
    img.alpha_composite(fade(W, top_h, True, 190), (0, 0))
    img.alpha_composite(fade(W, bot_h, False, 225), (0, H - bot_h))
    d = ImageDraw.Draw(img)
    img.alpha_composite(logo, (28, top_y))

    # Headline: centred in the space right of the logo, as large as fits (max 2 lines).
    left, right = 28 + lw + 24, W - 30
    size_px = 96
    while True:
        hf = ImageFont.truetype(str(HOOK_FONT), size_px)
        widest = max(d.textlength(line, font=hf) for line in headline)
        block = len(headline) * (size_px + 4)
        if (widest + 18 <= right - left and block <= logo.height + 20) or size_px <= 48:
            break
        size_px -= 4
    cx = (left + right) // 2
    y = top_y + (logo.height - block) // 2
    for line in headline:
        d.text((cx, y), line, font=hf, fill=YELLOW, anchor="ma", stroke_width=8, stroke_fill=BLACK)
        y += size_px + 4

    # Bottom band: FREE line, badges, website (story: above the reply bar).
    bottom = H - (230 if story else 50)
    wf = ImageFont.truetype(str(CAPTION_FONT), 58)
    d.text((W // 2, bottom), "www.farmfurygames.com", font=wf, fill=YELLOW, anchor="md", stroke_width=6,
           stroke_fill=BLACK)
    bh = 104
    apple, google, gh = badges(bh)
    gap = 28
    total = apple.width + gap + google.width
    by = bottom - 80 - bh
    img.alpha_composite(apple, ((W - total) // 2, by))
    img.alpha_composite(google, ((W - total) // 2 + apple.width + gap, by + (bh - gh) // 2))
    ff = ImageFont.truetype(str(CAPTION_FONT), 64)
    d.text((W // 2, by - 26), "FREE on iPhone and Android", font=ff, fill=WHITE, anchor="md", stroke_width=6,
           stroke_fill=BLACK)
    return img.convert("RGB")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    pick = sys.argv[1] if len(sys.argv) > 1 else ""
    for sid, art, headline, focus, *drop in STILLS:
        if pick and pick not in sid:
            continue
        for size in SIZES:
            out = OUT / f"{sid}_{size}.jpg"
            build(VIDEO / art, headline, focus, size, drop[0] if drop and size == "story" else 0).save(out, quality=92)
            print(out.name)


if __name__ == "__main__":
    main()
