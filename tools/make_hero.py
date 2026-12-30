"""Build assets/reading-{light,dark}.svg from the sample photo and the saved model output.

Text is drawn as outlines (Cascadia Mono, OFL) so Vietnamese looks the same everywhere.
"""
import base64
import json
from pathlib import Path
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

HERE = Path(__file__).parent
ASSETS = HERE.parent / "assets"
OUT = json.loads((HERE / "sample-output.json").read_text(encoding="utf-8"))["fine_tuned"]
PRINTED = {"seller": "TẠP HOÁ BRUCE", "date": "30/12/2026", "time": "19:42", "total": "128500"}
THEMES = {
    "light": dict(ink="#1f2328", muted="#59636e", line="#d1d9e0", ok="#1a7f37", bad="#bc4c00"),
    "dark": dict(ink="#f0f6fc", muted="#9198a1", line="#3d444d", ok="#3fb950", bad="#f0883e"),
}
W, H, PH = 840, 420, 310  # image size, photo width
X0 = 350
# seconds at which the scan line passes each field on the paper
AT = {"seller": 0.6, "date": 1.0, "time": 1.15, "total": 2.2}


class Face:
    def __init__(self, wght):
        self.f = instantiateVariableFont(TTFont("C:/Windows/Fonts/CascadiaMono.ttf"), {"wght": wght})
        self.gs, self.cmap = self.f.getGlyphSet(), self.f.getBestCmap()
        self.upm = self.f["head"].unitsPerEm

    def width(self, text, size):
        return sum(self.gs[self.cmap[ord(c)]].width for c in text) * size / self.upm

    def draw(self, text, x, y, size, fill, right=False):
        if right:
            x -= self.width(text, size)
        s, parts, pen_x = size / self.upm, [], 0
        for c in text:
            g = self.gs[self.cmap[ord(c)]]
            pen = SVGPathPen(self.gs, ntos=lambda v: str(round(v)))
            g.draw(pen)
            if pen.getCommands():
                parts.append(f'<path transform="translate({pen_x} 0)" d="{pen.getCommands()}"/>')
            pen_x += round(g.width)
        return f'<g fill="{fill}" transform="translate({x:.1f} {y}) scale({s:.5f} {-s:.5f})">{"".join(parts)}</g>'


REG, BOLD = Face(400), Face(600)


def value(field, y, c):
    """Draw the value; words not printed on the receipt get the warning colour and an underline."""
    want, x, svg = PRINTED[field].split(), X0, ""
    for word in OUT["fields"][field].split():
        extra = word not in want
        svg += BOLD.draw(word, x, y, 28, c["bad"] if extra else c["ink"])
        w = BOLD.width(word, 28)
        if extra:
            svg += f'<rect x="{x:.1f}" y="{y + 7}" width="{w:.1f}" height="3" rx="1.5" fill="{c["bad"]}"/>'
        x += w + BOLD.width(" ", 28)
    return svg


def hero(c):
    photo = base64.b64encode((ASSETS / "sample-receipt.jpg").read_bytes()).decode()
    css = "".join(f"#{f}{{animation-delay:{t}s}}" for f, t in AT.items())
    s = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img">
<title>A sample receipt and the four fields the model read from it</title>
<style>#scan{{opacity:0}}@media (prefers-reduced-motion:no-preference){{
.f{{animation:in .45s ease-out both}}{css}
#scan{{animation:scan 3s .2s linear both}}}}
@keyframes in{{from{{opacity:0;transform:translateX(-10px)}}}}
@keyframes scan{{0%{{opacity:0;transform:translateY(0)}}6%{{opacity:1}}92%{{opacity:1}}100%{{opacity:0;transform:translateY({H}px)}}}}
</style>
<defs><clipPath id="p"><rect width="{PH}" height="{H}" rx="12"/></clipPath>
<linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4cc2ff" stop-opacity="0"/><stop offset="1" stop-color="#4cc2ff" stop-opacity=".45"/></linearGradient></defs>
<g clip-path="url(#p)"><image href="data:image/jpeg;base64,{photo}" width="{PH}" height="{H}" preserveAspectRatio="xMidYMid slice"/>
<g id="scan"><rect y="-70" width="{PH}" height="70" fill="url(#g)"/><rect y="-2" width="{PH}" height="2.5" fill="#4cc2ff"/></g></g>
'''
    s += REG.draw("what the model read", X0, 20, 14, c["muted"])
    s += REG.draw("confidence", W, 20, 14, c["muted"], right=True)
    for i, f in enumerate(("seller", "date", "time", "total")):
        top = 36 + i * 96
        ok = OUT["fields"][f] == PRINTED[f]
        s += f'<rect x="{X0}" y="{top}" width="{W - X0}" height="1" fill="{c["line"]}"/><g class="f" id="{f}">'
        s += REG.draw(f, X0, top + 30, 15, c["muted"])
        s += value(f, top + 66, c)
        s += BOLD.draw(f'{OUT["confidence"][f]:.3f}', W, top + 66, 20, c["ink"] if ok else c["bad"], right=True)
        wrong = [w for w in OUT["fields"][f].split() if w not in PRINTED[f].split()]
        note = "correct" if ok else f"{len(wrong)} word{'s' if len(wrong) > 1 else ''} wrong"
        s += REG.draw(note, W, top + 30, 15, c["ok"] if ok else c["bad"], right=True)
        s += "</g>\n"
    return s + "</svg>\n"


for name, colours in THEMES.items():
    p = ASSETS / f"reading-{name}.svg"
    p.write_text(hero(colours), encoding="utf-8")
    print(p.name, p.stat().st_size // 1024, "KB")
