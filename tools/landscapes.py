from PIL import Image, ImageDraw, ImageColor
from pathlib import Path
import numpy as np, random
from math import sin, cos, pi

A = Path("themes/trime/backgrounds")
W, H = 1200, 840
themes = [
    (
        "luna",
        "星河远山",
        "10132F 554C91 FFB99C 83151C43 C9272857 F6F5FF D2DBFF FFD998 291F46 8164BD",
        12,
    ),
    (
        "bloom",
        "桃花信笺",
        "FFE8E1 FFF4DF F6B8C1 96FFFCF6 C9FFDFD9 59263E 85475B AE3159 FFFFFF F9A9BA",
        17,
    ),
    (
        "tide",
        "浅海游鱼",
        "B1EADC 62C7C9 167C9A 96F4FFFF C2A0E4E0 08384C 155667 005876 FFFFFF 56D6CB",
        7,
    ),
]


def art(idx, p):
    random.seed(40 + idx)
    rnd = random.uniform
    y, x = np.mgrid[0:H, 0:W]
    t = y / H * 0.85 + x / W * 0.15
    if idx == 2:
        t += 0.05 * np.sin(x / 175 + y / 150)
    a = np.array(
        [
            np.interp(
                t,
                [0, 0.54, 1],
                [c[j] for c in [ImageColor.getrgb("#" + v) for v in p[:3]]],
            )
            for j in range(3)
        ]
    ).transpose(1, 2, 0)
    if idx == 0:
        a += np.exp(-((x - 957) ** 2 + (y - 180) ** 2) / 37000)[:, :, None] * [
            92,
            78,
            58,
        ]
    im = Image.fromarray(np.clip(a, 0, 255).astype("uint8"))
    d = ImageDraw.Draw(im, "RGBA")

    def oval(x, y, w, h, r, color):
        d.polygon(
            [
                (
                    x + w * cos(i * pi / 16) * cos(r) - h * sin(i * pi / 16) * sin(r),
                    y + w * cos(i * pi / 16) * sin(r) + h * sin(i * pi / 16) * cos(r),
                )
                for i in range(32)
            ],
            color,
        )

    if idx == 0:
        for i in range(255):
            u, v = rnd(0, W), rnd(0, 500)
            s = rnd(0.7, 3)
            oval(u, v, s, s, 0, "#FFF5C9DB")
            if i % 15 == 0:
                for r in [0, pi / 2]:
                    oval(u, v, 12, 1.6, r, "#FFE6BB")
        d.ellipse((872, 95, 1042, 265), fill="#FFE5B4")
        for i in range(3):
            for j in range(55):
                u = 180 + i * 200 + j * 4
                v = 170 + i * 46 - j * 2
                d.line((u, v, u + 4, v - 2), fill=(255, 247, 210, 235 - 4 * j), width=3)
        for i, c in enumerate(["#9B749E", "#66598C", "#433F75", "#262952", "#161B39"]):
            pts = [
                (
                    x,
                    505
                    + i * 70
                    + 55 * sin(x / 179 + i)
                    + 32 * cos(x / 88 + i * 2)
                    + 9 * sin(x / 25)
                    + rnd(-4, 4),
                )
                for x in range(0, W + 1, 3)
            ]
            d.polygon(pts + [(W, H), (0, H)], c)
    if idx == 1:
        d.ellipse((820, 85, 1100, 365), fill="#FFB5999B")
        for x0, y0, dx, dy in [
            (0, 370, 590, -350),
            (1200, 830, -640, -340),
            (1200, 350, -330, -360),
            (0, 720, 320, 150),
        ]:

            def branch(x, y, dx, dy, n):
                u, v = x + dx * 0.44, y + dy * 0.44
                d.line((x, y, u, v), fill="#974658BB", width=n * 3)
                if n > 1:
                    for r in [rnd(-0.92, -0.25), rnd(0.2, 0.82)]:
                        branch(
                            u,
                            v,
                            (dx * cos(r) - dy * sin(r)) * 0.68,
                            (dy * cos(r) + dx * sin(r)) * 0.68,
                            n - 1,
                        )
                else:
                    for k in range(3):
                        a, b = u + rnd(-38, 38), v + rnd(-38, 38)
                        s = rnd(10, 24)
                        c = random.choice(["#FF899D", "#E85D7E", "#FFB4BA", "#FFF7EA"])
                        for j in range(5):
                            r = j * pi * 0.4 + k
                            oval(a + cos(r) * s, b + sin(r) * s, s, s * 0.69, r, c)
                        oval(a, b, 5, 5, 0, "#D78240")

            branch(x0, y0, dx, dy, 4)
        for i in range(90):
            oval(rnd(0, W), rnd(0, H), rnd(6, 19), 5, rnd(0, pi), "#EF638691")
    if idx == 2:
        for k in range(22):
            pts = [
                (x, 40 * k + 32 * sin(x / 145 + k * 0.43) + 12 * cos(x / 81 + k * 0.2))
                for x in range(0, W, 3)
            ]
            d.line(pts, fill="#E2FFF966", width=4)
        for i in range(65):
            x, y = rnd(0, W), rnd(0, H)
            s = rnd(3, 16)
            d.ellipse((x - s, y - s, x + s, y + s), outline="#EDFFFF96", width=2)
        for x, y, r, s in [
            (259, 239, -0.6, 1.1),
            (930, 544, 2.46, 1.32),
            (606, 430, 2.6, 0.7),
        ]:
            for b in [113, 165, 233]:
                oval(x, y, b, b * 0.73, 0.2, "#E0FFFF16")

            def pt(u, v):
                return (
                    x + s * (u * cos(r) - v * sin(r)),
                    y + s * (u * sin(r) + v * cos(r)),
                )

            for j in [-1, 1]:
                oval(*pt(-107, j * 21), 55 * s, 14 * s, r - j * 0.45, "#FFF9E1")
                oval(*pt(16, j * 39), 34 * s, 12 * s, r - j * 0.56, "#FFF7E3")
            oval(x, y, 99 * s, 39 * s, r, "#FFF9E6")
            for u, v, b in [(63, 0, 23), (12, 12, 22), (-37, -9, 20), (-61, 4, 11)]:
                oval(*pt(u, v), b * s, b * s, r, "#FF663C")
            for j in [-1, 1]:
                oval(*pt(70, j * 21), 4, 4, r, "#29324B")
    im.save(A / ("wx_" + themes[idx][0] + ".png"))


for i, (_, _, palette, _) in enumerate(themes):
    art(i, palette.split())
