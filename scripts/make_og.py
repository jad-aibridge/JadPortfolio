from PIL import Image, ImageDraw, ImageFont
import math

W, H = 1200, 630
BG = (14, 17, 22)
PANEL_LINE = (237, 232, 221, 25)
IVORY = (237, 232, 221)
IVORY_DIM = (183, 177, 163)
GOLD = (201, 162, 75)
TEAL = (95, 182, 174)

img = Image.new("RGB", (W, H), BG)
draw = ImageDraw.Draw(img, "RGBA")

# subtle dial motif on the right, echoing the site hero
cx, cy, r = 980, 315, 260
for deg in range(0, 360, 6):
    rad = math.radians(deg)
    x1 = cx + (r - 10) * math.cos(rad)
    y1 = cy + (r - 10) * math.sin(rad)
    x2 = cx + r * math.cos(rad)
    y2 = cy + r * math.sin(rad)
    draw.line([(x1, y1), (x2, y2)], fill=(237, 232, 221, 35), width=2)
draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(237, 232, 221, 45), width=1)
# hands
for ang, length, width, color in [(35, r * 0.62, 4, GOLD + (200,)), (120, r * 0.42, 3, TEAL + (160,))]:
    rad = math.radians(ang)
    x2 = cx + length * math.cos(rad)
    y2 = cy + length * math.sin(rad)
    draw.line([(cx, cy), (x2, y2)], fill=color, width=width)
draw.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=GOLD)

FDIR = "/usr/share/fonts/truetype/dejavu/"
serif_bold = ImageFont.truetype(FDIR + "DejaVuSerif-Bold.ttf", 78)
serif = ImageFont.truetype(FDIR + "DejaVuSerif.ttf", 78)
mono = ImageFont.truetype(FDIR + "DejaVuSansMono.ttf", 26)
sans = ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf", 34)

margin = 80

# eyebrow (mono, gold, uppercase, letterspaced)
eyebrow = "B U S I N E S S   ×   D A T A   ×   I A"
draw.line([(margin, 150), (margin + 46, 150)], fill=GOLD, width=2)
draw.text((margin + 60, 136), eyebrow, font=mono, fill=GOLD)

# name
draw.text((margin, 210), "Jad", font=serif_bold, fill=IVORY)
w_jad = draw.textlength("Jad ", font=serif_bold)
draw.text((margin + w_jad, 210), "Sayadi", font=serif, fill=IVORY)

# tagline
draw.text((margin, 320), "Passerelle entre le business", font=sans, fill=IVORY_DIM)
draw.text((margin, 368), "et la data / IA", font=sans, fill=IVORY_DIM)

# bottom meta line
draw.line([(margin, 470), (W - margin, 470)], fill=(237, 232, 221, 40), width=1)
draw.text((margin, 500), "MSc AI FOR BUSINESS · AIVANCITY", font=mono, fill=(124, 132, 146))
draw.text((margin, 540), "jad-aibridge.github.io/JadPortfolio", font=mono, fill=(124, 132, 146))

img.save("/home/claude/jadportfolio/assets/og-cover.png")
print("saved")
