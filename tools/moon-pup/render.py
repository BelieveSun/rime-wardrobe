"""Rebuild classic artwork with system Python, GdkPixbuf SVG loader and Pillow."""
from pathlib import Path
from PIL import Image, ImageDraw
import gi

gi.require_version("GdkPixbuf", "2.0")
from gi.repository import GdkPixbuf

root = Path(__file__).resolve().parents[2] / "themes"
out = root / "fcitx5/moon-pup"
src = root / "gnome/moon-pup@fcitx.local"


def layer(name):
    buf = GdkPixbuf.Pixbuf.new_from_file(str(src / f"night-{name}.svg"))
    return Image.frombytes("RGBA", (112, 112), buf.get_pixels())


def rounded(name, width, height, top, radius, color):
    image = Image.new("RGBA", (width * 4, height * 4))
    ImageDraw.Draw(image).rounded_rectangle(
        (0, top * 4, width * 4 - 1, height * 4 - 1), radius * 4, fill=color
    )
    image.resize((width, height), Image.Resampling.LANCZOS).save(out / name)


rounded("panel.png", 128, 96, 25, 17, "#302f50")
rounded("focus.png", 44, 40, 0, 10, "#ffdc94")
pup = Image.new("RGBA", (112, 112))
for name in ("stars", "head", "ears", "eyes", "mouth", "paws"):
    pup.alpha_composite(layer(name))
pup.resize((92, 92), Image.Resampling.LANCZOS).crop((0, 0, 92, 78)).save(out / "pup.png")
for name, sign in (("prev", -1), ("next", 1)):
    image = Image.new("RGBA", (64, 88))
    ImageDraw.Draw(image).line([(32 - sign * 9, 24), (32 + sign * 9, 44),
                                (32 - sign * 9, 64)], fill="#ffdc94", width=7)
    image.resize((16, 22), Image.Resampling.LANCZOS).save(out / f"{name}.png")
