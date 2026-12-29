import yaml, base64
from pathlib import Path

out = Path("dist")
h = """<!doctype html><meta charset=utf-8><style>*{box-sizing:border-box}body{background:#edf1f6;margin:0;padding:12px;color:#223047;font:16px 'Noto Sans CJK SC'}header{font-weight:bold;padding:6px 0 10px}section{width:480px;background-size:100% 100%;position:relative;margin-bottom:8px}div{position:absolute;display:grid;place-items:center;color:#08384c;font:23px Arial}i,b{white-space:nowrap;position:absolute;font:9px Arial;bottom:2px;color:var(--hint)}b{bottom:auto;top:2px;right:5px}footer{font-size:12px}</style>"""
h += (
    "<style>@font-face{font-family:Cloud;src:url(data:font/ttf;base64,"
    + base64.b64encode(Path("dist/assets/CloudMistRound.ttf").read_bytes()).decode()
    + ")}section.biscuit div,section.round div{font-family:Cloud,Arial,sans-serif}</style>"
)
h += "<style>body{padding:24px;display:grid;grid-template-columns:repeat(3,480px);gap:20px;background:#f3f4f7}section{border-radius:15px;overflow:hidden}article{align-self:center}strong{display:block;font-size:40px;padding-bottom:18px}p{font-weight:500;font-size:18px}</style><article><strong>万象衣橱</strong>R I M E　 W A R D R O B E<p>同文 · 自然码双拼 / 全拼</p>按键布局模拟图，未含顶部工具栏</article>"
for (
    slug
) in "biscuit round linen slate mist qingci xuanzhi xuanmo luna bloom tide".split():
    d = yaml.load(
        Path("dist/assets/skin_" + slug + ".trime.yaml").read_text(),
        Loader=yaml.CSafeLoader,
    )
    k = d["preset_keyboards"]["wanxiang_pro"]
    keys = k["keys"]
    colors = d["preset_color_schemes"]["default"]
    title = d["name"]

    def color(n):
        if n not in colors:
            n = {
                "keyboard_background": "keyboard_back_color",
                "key_text_color": "candidate_text_color",
                "key_symbol_color": "comment_text_color",
            }[n]
        if isinstance(colors[n], str):
            return (
                "url(data:image/png;base64,"
                + base64.b64encode(
                    (Path("dist/assets") / colors[n]).read_bytes()
                ).decode()
                + ") center/100% 100% no-repeat"
            )
        v = f"{colors[n]:08x}"
        return "#" + v[2:] + (v[:2] if v[:2] != "00" else "ff")

    img = color("keyboard_background")
    hint = color("key_symbol_color")
    h += f"<article><header>{title}</header>"
    for dp in [320, 360, 384, 412, 440]:
        for landscape in [True, False]:
            height = 200 if landscape else k.get("keyboard_height", 280)
            rh = [keys[0]["height"], 50, 50, 50, 50, 2]
            assert (dp - 4) / 10 - k["horizontal_gap"] >= 24 and height * rh[0] / sum(
                rh
            ) > k["vertical_gap"]
    scale = 1.25
    gx = k["horizontal_gap"] * scale
    gy = k["vertical_gap"] * scale
    radius = k.get("round_corner", d["style"]["round_corner"]) * scale
    y = 0
    h += f'<section class="{slug}" style="height:{height * scale + 12}px;background:{img};--hint:{hint}">'
    for row, w in zip(
        [keys[:10], keys[10:20], keys[20:30], keys[30:39], keys[39:46]], rh
    ):
        x = 2.5
        dy = height * scale * w / sum(rh)
        for key in row:
            dx = key["width"] * 4.75
            c = key.get("click")
            if c:
                n = c.startswith("num")
                label = {
                    "Shift_L": "⇧",
                    "BS": "⌫",
                    "Keyboard_symbols": "符",
                    "Keyboard_number": "123",
                    "douhao": "，",
                    "juhao": "。",
                    "Return": "↵",
                    "xiegang": "/",
                    "space": "万象双拼PRO",
                }.get(c, c[-1] if n else c.upper())
                bg = color(key.get("key_back_color", "main_back_color"))
                fg = color(key.get("key_text_color", "key_text_color"))
                label = key.get("label", label)
                size = key.get("key_text_size", 15 if len(label) > 1 else 18) * scale
                dytext = key.get("key_text_offset_y", 0) * scale
                sym = key.get("long_click", "")
                if len(sym) > 1:
                    sym = ""
                h += f"""<div style="left:{x + gx / 2}px;top:{y + gy / 2}px;width:{dx - gx}px;height:{dy - gy}px;background:{bg};color:{fg};border-radius:{radius}px;font-size:{size}px;--hint:{color(key.get("key_symbol_color", "key_symbol_color"))}"><span style="transform:translateY({dytext}px)">{label}</span><i>{key.get("hint", "")}</i><b>{sym}</b></div>"""
            x += dx
        assert x < 481
        y += dy
    h += "</section></article>"

(out / "gallery.html").write_text(h)
