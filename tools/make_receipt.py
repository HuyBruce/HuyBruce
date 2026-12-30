"""Draw the sample receipt used in the profile image. The shop is made up."""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

F = "C:/Windows/Fonts/"
W, H, S = 560, 830, 2
ITEMS = [("Mì gói", 5, 4500), ("Trứng gà", 10, 3200), ("Nước mắm", 1, 38000), ("Cà phê sữa", 2, 18000)]
TOTAL = sum(q * p for _, q, p in ITEMS)
PAID = 150000


def vnd(n):
    return f"{n:,}".replace(",", ".")


def paper():
    img = Image.new("RGB", (W * S, H * S), (246, 244, 238))
    d = ImageDraw.Draw(img)
    font = lambda size, bold=False: ImageFont.truetype(F + ("consolab.ttf" if bold else "consola.ttf"), size * S)
    ink = (44, 44, 50)

    def center(y, t, f):
        d.text((W * S / 2, y * S), t, font=f, fill=ink, anchor="ma")

    def row(y, left, right, f):
        d.text((44 * S, y * S), left, font=f, fill=ink, anchor="la")
        d.text(((W - 44) * S, y * S), right, font=f, fill=ink, anchor="ra")

    def rule(y):
        for x in range(44, W - 44, 12):
            d.line([(x * S, y * S), ((x + 6) * S, y * S)], fill=ink, width=S)

    n, b = font(24), font(24, True)
    center(48, "TẠP HOÁ BRUCE", font(42, True))
    center(106, "HOÁ ĐƠN BÁN LẺ", n)
    row(158, "Ngày: 30/12/2026", "Giờ: 19:42", n)
    rule(204)
    y = 224
    for name, q, p in ITEMS:
        d.text((44 * S, y * S), name, font=b, fill=ink)
        row(y + 32, f"  {q} x {vnd(p)}", vnd(q * p), n)
        y += 78
    rule(y + 4)
    row(y + 24, "TỔNG CỘNG", vnd(TOTAL), font(34, True))
    row(y + 80, "Tiền khách đưa", vnd(PAID), n)
    row(y + 114, "Tiền thối lại", vnd(PAID - TOTAL), n)
    rule(y + 160)
    center(y + 184, "Cảm ơn quý khách!", n)
    return img


def photo(seed=7):
    """Put the paper on a desk with folds, uneven light and sensor noise."""
    rng = np.random.default_rng(seed)
    p = paper()
    a = np.asarray(p, dtype=np.float32)
    h, w = a.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    shade = np.ones((h, w), np.float32)
    for pos, amp in ((0.34, 0.10), (0.68, 0.08)):
        t = (yy + 0.03 * xx) / h - pos
        shade += amp * np.sign(t) * np.exp(-np.abs(t) * 16)
    shade *= 1.03 - 0.16 * (xx / w) * (yy / h)
    a = np.clip(a * shade[..., None], 0, 255)
    p = Image.fromarray(a.astype(np.uint8)).convert("RGBA")
    cw, ch = 1400, 1900
    gy, gx = np.mgrid[0:ch, 0:cw].astype(np.float32)
    grain = 5 * np.sin(gx / 9 + 3 * np.sin(gy / 260)) + 3 * np.sin(gx / 3.1 + 2 * np.sin(gy / 170))
    desk = np.stack([92 + grain, 66 + grain * .8, 48 + grain * .6], -1) * (1.12 - 0.35 * (gy / ch))[..., None]
    desk = Image.fromarray(np.clip(desk, 0, 255).astype(np.uint8)).convert("RGBA")
    p = p.rotate(-3.2, expand=True, resample=Image.BICUBIC)
    pos = ((cw - p.width) // 2, (ch - p.height) // 2)
    sh = Image.new("RGBA", desk.size, (0, 0, 0, 0))
    sh.paste((0, 0, 0, 150), (pos[0] + 14, pos[1] + 22), p.getchannel("A"))
    desk = Image.alpha_composite(desk, sh.filter(ImageFilter.GaussianBlur(20)))
    desk.paste(p, pos, p)
    out = desk.convert("RGB").filter(ImageFilter.GaussianBlur(1.1)).resize((700, 950), Image.LANCZOS)
    o = np.asarray(out, np.float32) + rng.normal(0, 3.0, (950, 700, 1))
    return Image.fromarray(np.clip(o, 0, 255).astype(np.uint8))


if __name__ == "__main__":
    photo().save(sys.argv[1], quality=82, optimize=True)
