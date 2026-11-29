#!/usr/bin/env python3
"""Build the front page for Sunday 29 November 2026.

Takes the six-panel illustration poster produced in this session and
sets a newspaper front page: a masthead with the date, one lead story,
three pictured stories, two more pictured stories, a UTC timeline of
the day, and a strip of six briefs — sixteen stories in all, from
Europe, the Middle East, Asia-Pacific, Africa, the Americas and
Oceania. Every story carries its sources and a confirmed/reported tag.

Drawn entirely with Pillow. No randomness, no clock reads, no network,
so repeated runs produce the same file.
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
POSTER_PATH = Path.home() / "workspace" / "makefun" / "news-image-20261129-poster" / "poster.png"
TARGET = ROOT / "entry.png"

SIZE = 1024
MARGIN = 28
RIGHT = SIZE - MARGIN
CONTENT = RIGHT - MARGIN

NEWS = (248, 244, 233)      # newsprint
BLACK = (24, 24, 24)
SCARLET = (176, 32, 32)
MUTED = (98, 98, 98)
FAINT = (210, 204, 190)     # hairline inside the page

DEJAVU = Path("/usr/share/fonts/truetype/dejavu")


def load_font(filename, size):
    return ImageFont.truetype(str(DEJAVU / filename), size)


def headline_font(size):
    return load_font("DejaVuSerif-Bold.ttf", size)


def body_font(size):
    return load_font("DejaVuSerif.ttf", size)


def label_font(size):
    return load_font("DejaVuSans-Bold.ttf", size)


def small_font(size):
    return load_font("DejaVuSans.ttf", size)


# Panel corners measured on the 1280x1920 poster (cream gutters excluded).
PANEL_BOXES = {
    "spain": (28, 28, 629, 635),
    "hormuz": (650, 28, 1251, 635),
    "ukraine": (28, 659, 629, 1263),
    "taiwan": (650, 659, 1251, 1263),
    "pakistan": (28, 1285, 629, 1892),
    "duterte": (650, 1285, 1251, 1892),
}


def fitted_crop(poster, box, width, height):
    """Cut a poster panel down to the requested aspect, then resize."""
    piece = poster.crop(box)
    want = width / height
    w, h = piece.size
    if w / h > want:
        cut = int(h * want)
        off = (w - cut) // 2
        piece = piece.crop((off, 0, off + cut, h))
    else:
        cut = int(w / want)
        off = (h - cut) // 2
        piece = piece.crop((0, off, w, off + cut))
    return piece.resize((width, height), Image.LANCZOS)


def split_text(canvas, text, font, width):
    """Greedy wrap of `text` to lines no wider than `width` pixels."""
    lines = []
    current = ""
    for word in text.split():
        trial = (current + " " + word).strip()
        if canvas.textlength(trial, font=font) <= width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def paint_lines(canvas, lines, x, y, font, colour, step):
    for line in lines:
        canvas.text((x, y), line, font=font, fill=colour)
        y += step
    return y


def rule(canvas, y, weight=1):
    canvas.line((MARGIN, y, RIGHT, y), fill=BLACK, width=weight)


def framed(canvas, page, image, x, y):
    page.paste(image, (x, y))
    canvas.rectangle((x, y, x + image.width, y + image.height),
                     outline=BLACK, width=1)


def kicker(canvas, x, y, text):
    canvas.text((x, y), text, font=label_font(13), fill=SCARLET)


def source_line(canvas, x, y, sources, tag):
    canvas.text((x, y), sources, font=small_font(11), fill=MUTED)
    tag_text = "● " + tag
    tw = canvas.textlength(tag_text, font=label_font(11))
    canvas.text((RIGHT - tw, y), tag_text, font=label_font(11),
                fill=SCARLET if tag == "CONFIRMED" else (150, 90, 20))


def masthead(canvas):
    title = "THE DAILY WORLD"
    title_font = headline_font(54)
    tw = canvas.textlength(title, font=title_font)
    canvas.text(((SIZE - tw) / 2, 16), title, font=title_font, fill=BLACK)

    badge = "29 NOV 2026"
    badge_font = label_font(19)
    bw = canvas.textlength(badge, font=badge_font) + 26
    canvas.rounded_rectangle((RIGHT - bw, 30, RIGHT, 30 + 36),
                             radius=5, fill=SCARLET)
    canvas.text((RIGHT - bw + 13, 37), badge, font=badge_font,
                fill=(255, 255, 255))

    rule(canvas, 88, 3)
    rule(canvas, 93, 1)
    dateline = "SUNDAY, 29 NOVEMBER 2026"
    date_font = label_font(20)
    dw = canvas.textlength(dateline, font=date_font)
    canvas.text(((SIZE - dw) / 2, 102), dateline, font=date_font, fill=BLACK)


def lead(canvas, page, poster):
    top = 134
    framed(canvas, page, fitted_crop(poster, PANEL_BOXES["spain"], 380, 196),
           MARGIN, top)
    tx = MARGIN + 396
    tw = RIGHT - tx
    kicker(canvas, tx, top, "LEAD  ·  SPAIN")
    head = split_text(canvas,
                      "Spain votes in snap election with far right "
                      "in reach of power",
                      headline_font(27), tw)
    assert len(head) <= 2, head
    y = paint_lines(canvas, head, tx, top + 22, headline_font(27), BLACK, 33)
    body = split_text(
        canvas,
        "Spaniards voted on Sunday in a snap election for 350 deputies "
        "and 209 senators. Most polls put the conservative People's Party "
        "first; its leader, Alberto Núñez Feijóo, may need the far-right "
        "Vox party to govern. Housing costs and immigration dominated the "
        "campaign.",
        body_font(14), tw)
    assert len(body) <= 4, body
    end = paint_lines(canvas, body, tx, y + 8, body_font(14), BLACK, 19)
    assert end <= top + 172, end
    source_line(canvas, tx, top + 176, "BBC  ·  Fox News  ·  El País polling",
                "CONFIRMED")


def pictured_row(canvas, page, poster):
    """Three stories with a picture above each."""
    stories = [
        ("hormuz", "STRAIT OF HORMUZ",
         "Two tankers hit mines in Hormuz as blockade bites",
         "Iran's Guards Navy said two tankers struck mines; one caught "
         "fire. The U.S. said it disabled a ship breaching its blockade. "
         "The rial passed 3 million to the dollar.",
         "Middle East Eye  ·  CBS News", "REPORTED"),
        ("ukraine", "KYIV, UKRAINE",
         "Russia says 1,246 drones downed; strikes kill 10",
         "Russia said it downed 1,246 Ukrainian drones overnight, among "
         "the war's highest counts. Strikes killed at least 10; Zelenskyy "
         "warned of a major grid attack.",
         "CBS  ·  Le Monde  ·  Al Jazeera", "CONFIRMED"),
        ("taiwan", "TAIPEI, TAIWAN",
         "Taiwan DPP doubles local seats; KMT holds Taipei",
         "The DPP won 10 of 22 city and county posts, up from five, "
         "taking Taichung. Taipei Mayor Chiang Wan-an won a second term "
         "with 53.7%.",
         "Focus Taiwan  ·  BBC  ·  Guardian", "CONFIRMED"),
    ]
    top = 354
    width, gap = 316, 10
    for i, (panel, place, head, text, sources, tag) in enumerate(stories):
        x = MARGIN + i * (width + gap)
        framed(canvas, page, fitted_crop(poster, PANEL_BOXES[panel], width, 150),
               x, top)
        kicker(canvas, x, top + 158, place)
        lines = split_text(canvas, head, headline_font(17), width)
        assert len(lines) <= 2, lines
        y = paint_lines(canvas, lines, x, top + 178, headline_font(17), BLACK, 20)
        blines = split_text(canvas, text, body_font(13), width)
        assert len(blines) <= 4, blines
        end = paint_lines(canvas, blines, x, y + 4, body_font(13), BLACK, 16)
        assert end <= top + 292, end
        canvas.text((x, top + 296), sources, font=small_font(11), fill=MUTED)
        tag_text = "● " + tag
        tw = canvas.textlength(tag_text, font=label_font(11))
        canvas.text((x + width - tw, top + 296), tag_text,
                    font=label_font(11),
                    fill=SCARLET if tag == "CONFIRMED" else (150, 90, 20))


def paired_row(canvas, page, poster):
    """Two stories with a small picture at the left of each."""
    stories = [
        ("pakistan", "ISLAMABAD / RIYADH",
         "Pakistan sends troops to Saudi Arabia",
         "Pakistan's military deployed troops to Saudi Arabia as the "
         "coalition intercepted Houthi missiles aimed at Riyadh.",
         "France 24  ·  Al Jazeera  ·  CBS", "CONFIRMED"),
        ("duterte", "THE HAGUE",
         "Duterte goes on trial at the ICC",
         "Ex-president Rodrigo Duterte, 81, went on trial for crimes "
         "against humanity over his drug war, which killed thousands.",
         "Guardian  ·  BBC  ·  Al Jazeera", "CONFIRMED"),
    ]
    top = 676
    width = 478
    for i, (panel, place, head, text, sources, tag) in enumerate(stories):
        x = MARGIN + i * (width + 12)
        framed(canvas, page, fitted_crop(poster, PANEL_BOXES[panel], 140, 104),
               x, top)
        tx = x + 152
        tw = width - 152
        kicker(canvas, tx, top, place)
        lines = split_text(canvas, head, headline_font(15), tw)
        assert len(lines) <= 1, lines
        y = paint_lines(canvas, lines, tx, top + 20, headline_font(15), BLACK, 19)
        blines = split_text(canvas, text, body_font(12), tw)
        assert len(blines) <= 3, blines
        end = paint_lines(canvas, blines, tx, y + 2, body_font(12), BLACK, 14)
        assert end <= top + 88, end
        canvas.text((tx, top + 91), sources, font=small_font(11),
                    fill=MUTED)
        tag_text = "● " + tag
        tww = canvas.textlength(tag_text, font=label_font(11))
        canvas.text((x + width - tww, top + 91), tag_text,
                    font=label_font(11), fill=SCARLET)


def timeline(canvas):
    top = 796
    canvas.text((MARGIN, top), "THE DAY IN UTC",
                font=label_font(13), fill=SCARLET)
    items = [
        ("01:15 · KAMCHATKA", "M6.7 quake strikes; no tsunami threat."),
        ("MORNING · JERUSALEM", "Netanyahu offers Eisenkot PM first."),
        ("MIDDAY · UNITED STATES", "Biggest bank failure since 2024."),
        ("AFTERNOON · TBILISI", "Tens of thousands rally for EU path."),
    ]
    width, gap = 236, 8
    for i, (when, what) in enumerate(items):
        x = MARGIN + i * (width + gap)
        canvas.text((x, top + 22), when, font=label_font(11), fill=BLACK)
        lines = split_text(canvas, what, small_font(11), width)
        assert len(lines) <= 2, lines
        paint_lines(canvas, lines, x, top + 38, small_font(11), BLACK, 14)


def briefs(canvas):
    top = 882
    canvas.text((MARGIN, top), "ALSO TODAY",
                font=label_font(13), fill=SCARLET)
    entries = [
        ("MYANMAR", "Airstrikes kill 60+, incl. a wedding."),
        ("AFGHANISTAN", "Blast near school kills 10 pupils."),
        ("GAZA", "UN condemns strike killing 2 MSF staff."),
        ("UGANDA", "First African mRNA Ebola vaccine trial."),
        ("VICTORIA", "Coalition wins; first woman premier."),
        ("BRITAIN", "Welfare dept offline after cyberattack."),
    ]
    width = 316
    for i, (tag, text) in enumerate(entries):
        col, row = i % 3, i // 3
        x = MARGIN + col * (width + 10)
        y = top + 22 + row * 20
        label = tag + " — "
        canvas.text((x, y), label, font=label_font(11), fill=BLACK)
        lw = canvas.textlength(label, font=label_font(11))
        canvas.text((x + lw, y), text, font=small_font(11), fill=BLACK)


def footer(canvas):
    rule(canvas, 956, 1)
    note = ("All six illustrations AI-generated in this session for this "
            "entry — no photographs. Full source links in sources.txt.")
    font = small_font(11)
    nw = canvas.textlength(note, font=font)
    canvas.text(((SIZE - nw) / 2, 966), note, font=font, fill=MUTED)


def build():
    poster = Image.open(POSTER_PATH).convert("RGB")
    page = Image.new("RGB", (SIZE, SIZE), NEWS)
    canvas = ImageDraw.Draw(page)

    masthead(canvas)
    lead(canvas, page, poster)
    rule(canvas, 342, 1)
    pictured_row(canvas, page, poster)
    rule(canvas, 664, 1)
    paired_row(canvas, page, poster)
    rule(canvas, 784, 1)
    timeline(canvas)
    rule(canvas, 872, 1)
    briefs(canvas)
    footer(canvas)

    page.save(TARGET, optimize=True)
    print(f"wrote {TARGET} {TARGET.stat().st_size} bytes")


if __name__ == "__main__":
    build()
