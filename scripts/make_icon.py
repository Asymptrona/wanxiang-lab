from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
ICONS = ROOT / "icons"
ASSETS.mkdir(exist_ok=True)
ICONS.mkdir(exist_ok=True)


def square(im):
    im = im.convert("RGBA")
    w, h = im.size
    side = min(w, h)
    left = (w - side) // 2
    top = (h - side) // 2
    return im.crop((left, top, left + side, top + side))


source = ASSETS / "icon-source.png"
if not source.exists():
    raise FileNotFoundError("Missing assets/icon-source.png")

src = square(Image.open(source))
# 256px is the largest single image stored inside a Windows .ico.
if src.width > 1024:
    src = src.resize((1024, 1024), Image.LANCZOS)
src.save(ASSETS / "icon.png", optimize=True)
src.save(
    ASSETS / "icon.ico",
    format="ICO",
    sizes=[(256, 256), (128, 128), (64, 64), (48, 48), (32, 32), (16, 16)],
)
for name, size in [
    ("icon-192.png", 192),
    ("icon-512.png", 512),
    ("icon-512-maskable.png", 512),
    ("icon-1024.png", 1024),
    ("apple-touch-icon.png", 180),
    ("favicon-32.png", 32),
]:
    src.resize((size, size), Image.LANCZOS).save(ICONS / name, optimize=True)
print(f"icon assets generated from {src.width}x{src.height} master")
