import gi

gi.require_version("Rsvg", "2.0")
from gi.repository import Rsvg


def face(kind, x, y, s):
    fur = {"bun": "#fffdf6", "pup": "#ffb74f", "cat": "#ffe6bb", "dog": "#fffaf1"}[kind]
    a = f'<g transform="translate({x} {y}) scale({s})" stroke="#573729" stroke-width="3.4" stroke-linejoin="round" stroke-linecap="round" fill="{fur}">'
    if kind == "bun":
        a += '<path d="M-26 -12 Q-43 -55 -26 -54 Q-16 -55 -10 -25 M26 -12 Q43 -55 26 -54 Q16 -55 10 -25"/><path d="M-26 -42L-21 -22M26 -42L21 -22" stroke="#ffadac" stroke-width="7"/>'
    elif kind == "dog":
        a += '<path fill="#bb744b" d="M-24 -20C-53 -27 -67 31 -41 26Q-26 20 -24 -20M24 -20C53 -27 67 31 41 26Q26 20 24 -20"/>'
    else:
        a += '<path d="M-35 -3Q-38 -43 -32 -40L-8 -25M35 -3Q38 -43 32 -40L8 -25"/><path fill="#fa9286" stroke="none" d="M-30 -13L-30 -32L-14 -19M30 -13L30 -32L14 -19"/>'
    a += '<path d="M-38 4 C-38 -37 38 -37 38 4 C42 39 -42 39 -38 4Z"/>'
    if kind == "pup":
        a += '<path fill="#fff7dd" stroke="none" d="M-35 8Q-17 15 -8 2Q0 -6 8 2Q17 15 35 8C32 33 -32 33 -35 8Z"/>'
    if kind == "cat":
        a += '<path d="M-10 -22L-8 -15M0 -24V-13M10 -22L8 -15" stroke="#c97b3e" stroke-width="5"/>'
    for i in [-1, 1]:
        a += f'<ellipse cx="{i * 23}" cy="10" rx="7" ry="4.4" fill="#ff9b90" stroke="none"/><ellipse cx="{i * 14}" cy="0" rx="3.7" ry="5" fill="#44291f" stroke="none"/>'
        if kind == "pup":
            a += f'<ellipse cx="{i * 15}" cy="-10" rx="5" ry="2.5" fill="white" stroke="none"/>'
        if kind == "cat":
            a += f'<path d="M{i * 32} 7l{i * 12} -2M{i * 32} 13l{i * 11} 3"/>'
    a += '<path d="M-7 9Q-5 15 0 9Q5 15 7 9" fill="none" stroke-width="2.7"/><path d="M-2 5H2L0 7Z" fill="#492b26"/>'
    if kind == "dog":
        a += '<path d="M-4 13Q0 26 4 13" fill="#f88282" stroke-width="2"/>'
    return a + "</g>"


def heart(x, y):
    return f'<path transform="translate({x} {y})" fill="#ed7770" stroke="#90493b" stroke-width="1.6" d="M0 8C-19 -3 -6 -13 0 -5C6 -13 19 -3 0 8Z"/>'


for name, w, bg in [
    ("bun", 140, "#f5d8cc"),
    ("pup", 200, "#efdbbf"),
    ("dog", 200, "#ffd48c"),
    ("friends", 460, "#af654a"),
]:
    a = f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="184"><rect x="2" y="2" width="{w - 4}" height="180" rx="46" fill="{bg}" stroke="#b0805e" stroke-width="3"/>'
    if name == "friends":
        a += (
            face("cat", 49, 114, 0.94)
            + face("pup", 411, 114, 0.95)
            + heart(77, 46)
            + heart(383, 46)
        )
    else:
        a += (
            face(
                name,
                w / 2,
                133 if name == "bun" else 124,
                1.17 if name == "bun" else 1.42,
            )
            + heart(w * 0.14, 84)
            + heart(w * 0.86, 99)
        )
    h = Rsvg.Handle.new_from_data((a + "</svg>").encode())
    h.get_pixbuf().savev(
        "themes/trime/backgrounds/biscuit_" + name + ".png", "png", [], []
    )
