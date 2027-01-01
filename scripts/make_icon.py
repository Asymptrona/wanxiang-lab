from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
ICONS = ROOT / "icons"
ASSETS.mkdir(exist_ok=True)
ICONS.mkdir(exist_ok=True)

S = 1024
im = Image.new("RGBA", (S, S), (7, 11, 20, 255))
px = im.load()
for y in range(S):
    for x in range(S):
        t = (x + y) / (2 * S)
        r = int(10 + 18 * t)
        g = int(24 + 62 * t)
        b = int(48 + 72 * t)
        px[x, y] = (r, g, b, 255)

d = ImageDraw.Draw(im)
# 同心轨道：象征数学、物理、化学与生物的秩序
for radius, width, color in [(340, 18, (242, 185, 80, 235)), (245, 12, (84, 190, 200, 225)), (150, 10, (235, 240, 255, 220))]:
    d.ellipse((S//2 - radius, S//2 - radius, S//2 + radius, S//2 + radius), outline=color, width=width)

font = None
for fp in ["C:/Windows/Fonts/msyhbd.ttc", "C:/Windows/Fonts/msyh.ttc", "C:/Windows/Fonts/simhei.ttf"]:
    if Path(fp).exists():
        font = ImageFont.truetype(fp, 390)
        break
if font is None:
    font = ImageFont.load_default()

text = "万"
bbox = d.textbbox((0, 0), text, font=font)
w, h = bbox[2] - bbox[0], bbox[3] - bbox[1]
d.text(((S - w) / 2 - bbox[0], (S - h) / 2 - bbox[1]), text, font=font, fill=(255, 255, 255, 255))

im.save(ASSETS / "icon.png")
im.save(ASSETS / "icon.ico", format="ICO", sizes=[(256, 256), (128, 128), (64, 64), (48, 48), (32, 32), (16, 16)])
for name, size in [("icon-192.png", 192), ("icon-512.png", 512), ("icon-512-maskable.png", 512), ("icon-1024.png", 1024), ("apple-touch-icon.png", 180), ("favicon-32.png", 32)]:
    im.resize((size, size), Image.LANCZOS).save(ICONS / name)
print("icon assets generated")
