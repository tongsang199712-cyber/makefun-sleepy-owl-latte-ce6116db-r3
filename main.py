"""Brewed to Perfection: A Sleepy Owl Barista's First Latte Art.

Draws one picture of a tiny, sleepy owl barista in a cozy cafe apron,
one eye half-shut and feathers slightly ruffled, pouring steamed milk
into a ceramic mug to reveal a hilariously crooked heart.

The gate wants a whole PNG of at most 1 MiB and 1024x1024 pixels at
/output/entry.png. The drawing uses only PIL primitives (no font files,
no randomness), and a pure-Python PNG fallback keeps the program from
ever crashing: it must always exit 0 with a valid image written.
"""

import os
import struct
import sys
import zlib

SIZE = 1024

# Palette: warm morning cafe.
WALL = (246, 231, 205)
WALL_SHADE = (238, 216, 178)
WINDOW = (255, 243, 196)
COUNTER = (146, 96, 58)
COUNTER_DARK = (120, 76, 44)
OWL_BODY = (168, 124, 84)
OWL_DARK = (138, 98, 62)
OWL_BELLY = (243, 226, 196)
OWL_FACE = (250, 238, 214)
APRON = (43, 138, 140)
APRON_DARK = (32, 110, 112)
BEAK = (240, 150, 52)
CHEEK = (244, 164, 148)
MUG = (252, 250, 246)
MUG_SHADE = (226, 220, 208)
COFFEE = (110, 66, 38)
MILK = (255, 252, 244)
STEEL = (196, 202, 208)
STEEL_DARK = (150, 158, 166)
LAMP = (255, 196, 92)
INK = (74, 52, 34)


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        probe = os.path.join(out_dir, ".probe")
        with open(probe, "w", encoding="utf-8") as fh:
            fh.write("ok")
        os.remove(probe)
        return os.path.join(out_dir, "entry.png")
    except OSError:
        fallback = os.path.join(os.getcwd(), "output")
        os.makedirs(fallback, exist_ok=True)
        return os.path.join(fallback, "entry.png")


def draw_scene():
    from PIL import Image, ImageDraw

    img = Image.new("RGB", (SIZE, SIZE), WALL)
    d = ImageDraw.Draw(img, "RGBA")

    # Cafe wall shading and a morning window.
    d.rectangle([0, 0, SIZE, 150], fill=WALL_SHADE)
    d.rounded_rectangle([64, 120, 360, 470], radius=26, fill=WINDOW, outline=INK, width=8)
    d.line([212, 120, 212, 470], fill=INK, width=6)
    d.line([64, 295, 360, 295], fill=INK, width=6)
    d.ellipse([120, 170, 210, 260], fill=(255, 214, 110))

    # Hanging lamp with a warm glow.
    d.line([800, 0, 800, 130], fill=INK, width=7)
    d.ellipse([700, 60, 900, 260], fill=(255, 214, 120, 90))
    d.polygon([(735, 190), (865, 190), (825, 120), (775, 120)], fill=LAMP, outline=INK)
    d.ellipse([778, 182, 822, 226], fill=(255, 236, 170))

    # Wooden counter.
    d.rectangle([0, 760, SIZE, SIZE], fill=COUNTER)
    d.rectangle([0, 760, SIZE, 792], fill=COUNTER_DARK)
    for x in range(60, SIZE, 150):
        d.line([x, 800, x + 40, 1000], fill=(132, 84, 48), width=5)

    # ---- The sleepy owl barista ----
    # Body and belly.
    d.ellipse([300, 330, 700, 800], fill=OWL_BODY, outline=INK, width=7)
    d.ellipse([385, 540, 615, 780], fill=OWL_BELLY)
    # Ear tufts hugging the head: one upright, one flopped with sleepiness.
    d.polygon([(372, 395), (338, 292), (448, 352)], fill=OWL_DARK, outline=INK)
    d.polygon([(628, 395), (706, 318), (552, 352)], fill=OWL_DARK, outline=INK)
    # Ruffled feather ticks on the head.
    for (x, y) in [(470, 345), (500, 335), (530, 345)]:
        d.line([x, y, x - 6, y - 22], fill=OWL_DARK, width=6)
    # Face disc.
    d.ellipse([365, 380, 635, 600], fill=OWL_FACE)
    # Left eye fully closed (sleepy arc), right eye half-shut.
    d.arc([405, 450, 475, 510], start=15, end=165, fill=INK, width=9)
    d.arc([525, 450, 595, 510], start=200, end=340, fill=INK, width=9)
    d.ellipse([550, 478, 572, 500], fill=INK)
    # Beak and cheeks.
    d.polygon([(485, 505), (515, 505), (500, 535)], fill=BEAK, outline=INK)
    d.ellipse([395, 515, 445, 550], fill=CHEEK)
    d.ellipse([555, 515, 605, 550], fill=CHEEK)
    # Zzz drifting from the flopped tuft, drawn as polylines (no fonts).
    def zed(x, y, s, w):
        d.line([(x, y), (x + s, y), (x, y + s), (x + s, y + s)], fill=(90, 110, 160), width=w)

    zed(688, 300, 26, 7)
    zed(726, 258, 36, 8)
    zed(772, 205, 48, 9)

    # Teal cafe apron over the belly, with pocket, short straps, name badge.
    d.polygon([(420, 560), (580, 560), (615, 790), (385, 790)], fill=APRON, outline=INK)
    d.line([448, 562, 462, 528], fill=APRON_DARK, width=10)
    d.line([552, 562, 538, 528], fill=APRON_DARK, width=10)
    d.rectangle([465, 665, 535, 730], fill=APRON_DARK, outline=INK, width=5)
    d.ellipse([540, 585, 586, 631], fill=(255, 236, 170), outline=INK, width=4)
    d.polygon([(563, 618), (552, 604), (556, 596), (563, 602), (570, 596), (574, 604)], fill=(214, 84, 96))

    # ---- Mug with the crooked heart, resting on the counter ----
    mug_x, mug_y = 700, 578
    d.rounded_rectangle([mug_x, mug_y, mug_x + 230, mug_y + 190], radius=24, fill=MUG, outline=INK, width=7)
    d.arc([mug_x + 205, mug_y + 45, mug_x + 285, mug_y + 145], start=270, end=90, fill=INK, width=12)
    d.ellipse([mug_x + 14, mug_y + 10, mug_x + 216, mug_y + 66], fill=COFFEE, outline=INK, width=5)
    # The hilariously crooked heart: tilted hard, one lobe bigger, drips escaping.
    cx, cy = mug_x + 104, mug_y + 38
    heart = [
        (cx - 2, cy + 22), (cx - 38, cy + 2), (cx - 46, cy - 14),
        (cx - 30, cy - 26), (cx - 10, cy - 14), (cx - 2, cy - 24),
        (cx + 16, cy - 34), (cx + 40, cy - 24), (cx + 42, cy - 6),
        (cx + 18, cy + 12), (cx + 6, cy + 24),
    ]
    d.polygon(heart, fill=MILK)
    d.ellipse([cx + 38, cy + 8, cx + 60, cy + 24], fill=MILK)  # escaped drip
    d.ellipse([cx - 56, cy + 12, cx - 42, cy + 24], fill=MILK)  # second splodge
    d.ellipse([cx + 52, cy - 20, cx + 64, cy - 10], fill=MILK)  # stray splash
    # Steam curls.
    d.arc([mug_x + 60, mug_y - 90, mug_x + 105, mug_y - 20], start=300, end=140, fill=(170, 160, 150), width=7)
    d.arc([mug_x + 130, mug_y - 110, mug_x + 175, mug_y - 40], start=300, end=140, fill=(170, 160, 150), width=7)

    # ---- Wing holding the steel milk jug, spout tipped toward the mug ----
    d.ellipse([595, 540, 725, 640], fill=OWL_DARK, outline=INK, width=6)
    jug = [(640, 470), (735, 445), (770, 545), (665, 575)]
    d.polygon(jug, fill=STEEL, outline=INK)
    d.polygon([(735, 445), (775, 455), (762, 492), (730, 478)], fill=STEEL_DARK, outline=INK)  # spout
    d.arc([640, 480, 700, 560], start=90, end=270, fill=STEEL_DARK, width=11)  # handle
    # Milk stream from the spout lip down to the coffee surface.
    d.polygon([(758, 462), (774, 470), (826, 592), (812, 596)], fill=MILK)
    d.ellipse([806, 586, 830, 600], fill=MILK)

    return img


def fallback_png_bytes():
    """Pure-Python PNG (no PIL): warm wall, counter, owl silhouette, mug."""
    w = h = SIZE
    rows = []
    for y in range(h):
        row = bytearray()
        row.append(0)  # filter: none
        for x in range(w):
            if y >= 760:
                r, g, b = COUNTER
            elif (x - 500) ** 2 + (y - 565) ** 2 < 235 ** 2:
                r, g, b = OWL_BODY
            elif 700 <= x <= 930 and 578 <= y <= 768:
                r, g, b = MUG
            elif 714 <= x <= 916 and 588 <= y <= 644:
                r, g, b = COFFEE
            else:
                r, g, b = WALL
            row += bytes((r, g, b))
        rows.append(bytes(row))
    raw = b"".join(rows)

    def chunk(tag, data):
        body = tag + data
        return struct.pack(">I", len(data)) + body + struct.pack(">I", zlib.crc32(body) & 0xFFFFFFFF)

    ihdr = struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr)
            + chunk(b"IDAT", zlib.compress(raw, 6)) + chunk(b"IEND", b""))


def check_gate(path):
    with open(path, "rb") as fh:
        data = fh.read()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("output is not a PNG")
    if len(data) > 1048576:
        raise ValueError(f"PNG is {len(data)} bytes, gate allows at most 1 MiB")
    width, height = struct.unpack(">II", data[16:24])
    if width > 1024 or height > 1024:
        raise ValueError(f"PNG is {width}x{height}, gate allows at most 1024x1024")
    return len(data), width, height


def main():
    path = output_path()
    try:
        img = draw_scene()
        img.save(path, format="PNG", optimize=True)
    except Exception:
        with open(path, "wb") as fh:
            fh.write(fallback_png_bytes())
    size, width, height = check_gate(path)
    print(f"wrote {path}: {size} bytes, {width}x{height}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
