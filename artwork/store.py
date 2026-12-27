# Makes the pictures for the Microsoft Store from the ones in the app.
# /// script
# requires-python = "==3.13.*"
# dependencies = ["resvg-py", "pillow"]
# ///
import base64, io, re, tarfile, tempfile, urllib.request
from pathlib import Path
from PIL import Image
from resvg_py import svg_to_bytes

here = Path(__file__).parent
pictures = here.parent / "src/Codewood/Image"
output = here.parent / "store/images"
output.mkdir(exist_ok=True)

# Gelasio has the same shapes and widths as Georgia, which the app uses, but is free to use anywhere.
font = Path(tempfile.mkdtemp()) / "Gelasio.ttf"
with urllib.request.urlopen("https://registry.npmjs.org/@expo-google-fonts/gelasio/-/gelasio-0.4.1.tgz") as package:
    with tarfile.open(fileobj=io.BytesIO(package.read())) as files:
        font.write_bytes(files.extractfile("package/400Regular/Gelasio_400Regular.ttf").read())

def picture(name, turn=0):
    image = Image.open(pictures / name)
    data = io.BytesIO()
    image.rotate(turn, expand=True).save(data, image.format)
    return f"data:image/{image.format.lower()};base64,{base64.b64encode(data.getvalue()).decode()}"

felt, walnut, walnut_lying, cup = picture("Felt.jpg"), picture("Walnut.jpg"), picture("Walnut.jpg", 90), picture("Cup.png")
icon = (here / "icon.svg").read_text()
red, yellow, blue, white, green, black = "#DC143C", "#FFD700", "#4169E1", "#F4F4F4", "#228B22", "#151515"

def board(x, y, w, h, radius, wood):
    return f'''<rect x="{x - 14}" y="{y + 18}" width="{w + 28}" height="{h + 24}" rx="{radius + 10}" opacity=".6" filter="url(#blur)"/>
      <clipPath id="b{x}-{y}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}"/></clipPath>
      <g clip-path="url(#b{x}-{y})"><image href="{wood}" x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="xMidYMid slice"/>
      <rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#341C0E" opacity=".45"/></g>
      <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="none" stroke="url(#boardedge)" stroke-width="6"/>'''

def peg(x, y, size, color):
    return f'<use href="#peg" transform="translate({x} {y}) scale({size / 46})" color="{color}"/>'

def hole(x, y, size):
    return f'<circle cx="{x}" cy="{y}" r="{size * .45}" fill="#1C0E06" stroke="#A8703A" stroke-opacity=".5" stroke-width="{size * .06}"/>'

def title(x, y, size):
    text = f'text-anchor="middle" font-family="Gelasio" font-size="{size}" letter-spacing="{size * .12}"'
    return f'<text x="{x + size * .06}" y="{y + size * .05}" {text} fill="#000" opacity=".6">CODEWOOD</text><text x="{x + size * .06}" y="{y}" {text} fill="#F3D9A4">CODEWOOD</text>'

def save(name, width, height, content):
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}">{re.search("<defs>.*</defs>", icon, re.S)[0]}
      <defs><filter id="blur" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="22"/></filter>
      <linearGradient id="boardedge" x2="0" y2="1"><stop offset="0" stop-color="#FFD9A0" stop-opacity=".7"/><stop offset=".3" stop-color="#FFD9A0" stop-opacity=".2"/><stop offset="1" stop-opacity=".6"/></linearGradient>
      <radialGradient id="corners" cx=".5" cy=".45" r=".75"><stop offset=".5" stop-opacity="0"/><stop offset="1" stop-opacity=".5"/></radialGradient></defs>
      <image href="{felt}" width="{width}" height="{height}" preserveAspectRatio="xMidYMid slice"/><rect width="{width}" height="{height}" fill="url(#corners)"/>{content}</svg>'''
    data = bytes(svg_to_bytes(svg_string=svg, width=width, height=height, font_files=[str(font)]))
    Image.open(io.BytesIO(data)).convert("RGB").save(output / f"{name}.png", optimize=True)

def cup_at(x, y, size):
    return f'<image href="{cup}" x="{x}" y="{y}" width="{size}" height="{size}"/>'

def row(y, colors, left, gap, size):
    return "".join(peg(left + i * gap, y, size, c) if c else hole(left + i * gap, y, size) for i, c in enumerate(colors))

# The Store can write over the lowest third of the poster.
save("poster", 1440, 2160, board(170, 170, 1100, 1240, 70, walnut) + title(720, 390, 150)
     + row(600, [red, yellow, blue, white], 330, 260, 92) + row(850, [green, red, white, yellow], 330, 260, 92)
     + row(1100, [blue, green, red, None], 330, 260, 92) + row(1300, [None] * 4, 330, 260, 60) + cup_at(560, 1340, 860))
save("box", 2160, 2160, board(230, 200, 1700, 1240, 80, walnut_lying) + title(1080, 500, 235)
     + row(800, [red, yellow, blue, white], 480, 400, 135) + row(1160, [green, None, red, None], 480, 400, 135) + cup_at(1190, 1210, 940))
save("hero", 1920, 1080, board(120, 190, 1180, 700, 60, walnut_lying)
     + row(370, [red, yellow, blue, white], 290, 280, 90) + row(710, [green, blue, None, None], 290, 280, 90) + cup_at(1120, 260, 780))

tile = Image.open(io.BytesIO(bytes(svg_to_bytes(svg_string=icon, width=300, height=300))))
tile.save(output / "tile.png", optimize=True)
