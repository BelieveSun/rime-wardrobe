import gi, cairo, io

gi.require_version("Rsvg", "2.0")
from gi.repository import Rsvg
from PIL import Image, ImageDraw, ImageFont


def render(name, w, h, body):
    if name == "panel":
        a = body.index("<g stroke=")
        b = body.index('<path fill="#3a9381"')
        k = body.index('<path fill="#ef9845"')
        render(
            "fox",
            128,
            104,
            body[: body.index("</defs>") + 7]
            + '<g transform="translate(-352 0)">'
            + body[a:b]
            + "</g>"
            + body[k:]
            + "</g>",
        )
        body = body[: body.index('<path fill="url(#fur)"')] + body[b:k]
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}">{body}</svg>'
    )
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w * 4, h * 4)
    c = cairo.Context(s)
    c.scale(4, 4)
    Rsvg.Handle.new_from_data(svg.encode()).render_cairo(c)
    b = io.BytesIO()
    s.write_to_png(b)
    a = Image.open(b).resize((w, h), Image.Resampling.LANCZOS)
    a.save("themes/fcitx5/kitsune-tea/" + name + ".png")
    return a


bg = render(
    "panel",
    480,
    112,
    """<defs>
<linearGradient id="paper" x2="0" y2="1"><stop stop-color="#fffef8"/><stop offset="1" stop-color="#ffefda"/></linearGradient>
<linearGradient id="fur" x2="0" y2="1"><stop stop-color="#ffb357"/><stop offset="1" stop-color="#f26b39"/></linearGradient>
<path id="base" d="M24 28 H446 Q473 28 473 53 V82 Q473 105 451 105 H26 Q6 105 6 85 V49 Q6 28 24 28Z"/>
</defs>
<use href="#base" xmlns:xlink="http://www.w3.org/1999/xlink" xlink:href="#base" transform="translate(0 3)" fill="#583222" stroke="#583222" stroke-width="5" opacity=".17"/>
<use xmlns:xlink="http://www.w3.org/1999/xlink" xlink:href="#base" fill="url(#paper)" stroke="#814435" stroke-width="2"/>
<g stroke="#763c2e" stroke-width="2" stroke-linejoin="round" stroke-linecap="round">
<path fill="url(#fur)" d="M422 89 Q395 89 393 70 Q386 44 357 49 Q370 54 365 75 Q363 105 410 101Z"/>
<path fill="#fff8e6" stroke="none" d="M361 50 Q382 48 390 65 L380 61 L381 69 L368 63 L366 69 Q368 55 361 50"/>
<path fill="url(#fur)" d="M407 58 Q382 80 402 96 Q424 109 447 96 Q461 77 441 56"/>
<path fill="#fff8e6" stroke="none" d="M410 70 Q392 95 423 98 Q449 96 436 71"/>
<path fill="#22857b" d="M401 59 Q419 69 445 59 L444 69 Q424 80 402 69Z"/>
<circle cx="425" cy="73" r="5" fill="#ffcf58"/>
<path d="M423 74h4" stroke-width="1.3"/>
<path fill="url(#fur)" d="M390 36 Q385 21 390 4 Q402 4 411 18 Q421 15 432 18 Q444 4 454 4 Q459 20 453 36 L461 44 L455 45 L460 50 Q448 67 422 67 Q396 67 383 50 L388 46 L382 44Z"/>
<path fill="#ac4638" stroke="none" d="M394 28 L393 10 Q401 13 406 21Z M438 21 Q445 13 451 10 L450 28Z"/>
<path fill="#fff8e6" stroke="none" d="M386 50 Q397 39 414 50 Q422 43 430 50 Q446 40 457 50 Q445 66 422 66 Q399 66 386 50"/>
<path stroke="#fff6d2" stroke-width="3" d="M405 33l4 -2 M435 31l4 2"/>
<g fill="#45272a" stroke="none"><ellipse cx="407" cy="41" rx="3" ry="4"/><ellipse cx="437" cy="41" rx="3" ry="4"/><path d="M418 49 Q422 46 426 49 Q422 56 418 49"/></g>
<path fill="none" stroke-width="1.5" d="M417 54q3 3 5 -1q3 4 6 1"/>
<path stroke="#ffab8c" stroke-width="4" d="M397 49h5 M442 49h5"/>
<path fill="#fff9ee" d="M398 98q0 -13 12 -10q7 2 6 11Z M430 99q0 -14 11 -11q7 1 7 10Z"/>
<path fill="#3a9381" d="M39 29Q24 28 21 12Q37 12 39 29Q42 15 56 17Q52 30 39 29Z"/>
</g>
<path fill="#ef9845" d="M370 16l2 7 6 2 -6 2 -2 7 -2 -7 -6 -2 6 -2Z M464 63l2 6 5 2 -5 2 -2 6 -2 -6 -5 -2 5 -2Z"/>
""",
)
hi = render(
    "focus", 72, 34, '<rect x="1" y="1" width="70" height="32" rx="12" fill="#19756b"/>'
)
for i, n in enumerate(["prev", "next"]):
    render(
        n,
        14,
        20,
        f'<path transform="rotate({i * 180} 7 10)" d="M9 5L4 10L9 15" fill="none" stroke="#ad6142" stroke-linecap="round" stroke-width="2"/>',
    )
p = bg.copy()
p.alpha_composite(Image.open("themes/fcitx5/kitsune-tea/fox.png"), (352, 0))
d = ImageDraw.Draw(p)
f = ImageFont.truetype(
    "/usr/share/fonts/opentype/noto/NotoSansCJK-Medium.ttc", 17, index=2
)
d.text((26, 34), "hu li", font=f, fill="#754133")
p.alpha_composite(hi, (18, 63))
for i, t in enumerate(["狐狸", "护理", "互利", "湖里"]):
    d.text(
        (26 + 75 * i, 66),
        str(i + 1) + " " + t,
        font=f,
        fill="white" if not i else "#543730",
    )
for i, n in enumerate(["prev", "next"]):
    p.alpha_composite(
        Image.open("themes/fcitx5/kitsune-tea/" + n + ".png"), (319 + i * 17, 70)
    )
p.save("docs/tea.png")
