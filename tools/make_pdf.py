"""PDF + OG image from data/fingerings.json. Needs reportlab, Pillow and DejaVu fonts."""
import json, pathlib, re
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor, white
root = pathlib.Path(__file__).resolve().parent.parent
D = json.loads((root/"data/fingerings.json").read_text())
F = "/usr/share/fonts/truetype/dejavu/"
pdfmetrics.registerFont(TTFont("R", F+"DejaVuSans.ttf")); pdfmetrics.registerFont(TTFont("B", F+"DejaVuSans-Bold.ttf"))
svg = (root/"layouts/partials/sax.html").read_text()
shapes = []
for m in re.finditer(r'<circle class="k" data-k="(\w+)" cx="([\d.]+)" cy="([\d.]+)" r="([\d.]+)"/>', svg):
    shapes.append((m[1], "c", float(m[2]), float(m[3]), float(m[4]), 0, ""))
for m in re.finditer(r'<rect class="k" data-k="(\w+)" x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"[^>]*/><text[^>]*>([^<]*)</text>', svg):
    shapes.append((m[1], "r", *(float(m[i]) for i in (2,3,4,5)), m[6]))
INK, BR = HexColor("#17162b"), HexColor("#4b35c9")
def sax(c, x, y, s, keys):
    """x,y = top-left corner on page; s = scale."""
    c.saveState(); c.translate(x, y); c.scale(s, -s); c.setLineWidth(1.3); c.setStrokeColor(INK)
    c.saveState(); c.setStrokeColor(HexColor("#999999")); c.setDash(4,4); c.line(70,218,160,218); c.restoreState()
    for k, t, a, b, w, h, label in shapes:
        on = k in keys
        c.setFillColor(BR if on else white); c.setStrokeColor(BR if on else INK)
        if t == "c": c.circle(a, b, w, 1, 1)
        else:
            c.roundRect(a, b, w, h, min(w,h)/2, 1, 1)
            c.saveState(); c.translate(a+w/2, b+h/2+3.5); c.scale(1,-1)
            c.setFillColor(white if on else INK); c.setFont("R", 10); c.drawCentredString(0,0,label); c.restoreState()
    c.restoreState()
out = root/"static/downloads/alto-sax-fingering-chart.pdf"
c = canvas.Canvas(str(out), pagesize=A4)
c.setTitle("Alto Sax Fingering Chart"); c.setSubject("Printable alto saxophone fingerings, low B-flat to high F-sharp"); c.setAuthor("Alto Sax Fingering Guide")
W, H = A4; cols, rows = 6, 3; cw, ch = (W-48)/cols, 242
items = D["notes"]; pages = [items[i:i+18] for i in range(0, len(items), 18)]
alts = [(n, v) for n in items for v in n["variants"][1:]]
def header(title):
    c.setFillColor(BR); c.setFont("B", 18); c.drawString(24, H-38, title)
    c.setFillColor(INK); c.setFont("R", 9); c.drawString(24, H-54, "Filled = press. Top = mouthpiece end. Note names are written pitch; 'concert' is the sounding pitch.")
def grid(cells):
    for i, (title, sub, keys) in enumerate(cells):
        x, top = 24 + (i%cols)*cw, H-72 - (i//cols)*ch
        c.setFillColor(INK); c.setFont("B", 10); c.drawCentredString(x+cw/2, top-8, title)
        c.setFont("R", 7.5); c.drawCentredString(x+cw/2, top-19, sub)
        s = (ch-34)/432; sax(c, x+cw/2-110*s, top-26, s, keys)
for p, page in enumerate(pages):
    header("Alto Sax Fingering Chart" + ("" if p == 0 else " (continued)"))
    grid([(n["full"], "concert "+n["concert"], n["variants"][0]["keys"]) for n in page])
    c.showPage()
for i in range(0, len(alts), 18):
    header("Alternate fingerings")
    grid([(n["name"], v["label"], v["keys"]) for n, v in alts[i:i+18]])
    c.showPage()
c.save(); print(out)

from PIL import Image, ImageDraw, ImageFont
im = Image.new("RGB", (1200,630), "#4b35c9"); d = ImageDraw.Draw(im)
f = lambda s: ImageFont.truetype(F+"DejaVuSans-Bold.ttf", s)
d.text((80,200), "Alto Sax\nFingering Chart", font=f(92), fill="white", spacing=20)
d.text((80,460), "Interactive + free PDF", font=f(40), fill="#ffb020")
for y in (140,250,360,470): d.ellipse((1000,y-40,1080,y+40), fill="#ffb020")
im.save(root/"static/og.png", optimize=True)
