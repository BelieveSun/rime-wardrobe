#!/usr/bin/env python3
"""
fcitx5 花边主题图片生成器 — 古典如意纹风格 (v2)
更精美的多层角花 + 纹理背景 + 优雅配色
"""

import math
import os
import random
from PIL import Image, ImageDraw

OUT_DIR = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "themes",
    "fcitx5",
    "floral-lace",
)
OUT_DIR_LIGHT = os.path.join(os.path.dirname(OUT_DIR), "floral-lace-light")
os.makedirs(OUT_DIR, exist_ok=True)
os.makedirs(OUT_DIR_LIGHT, exist_ok=True)


# ── 配色方案 v2 ───────────────────────────────────────────


class PaletteDark:
    """深色版 — 紫禁城夜"""

    BG_CENTER = (35, 30, 55)  # 中心略亮
    BG_EDGE = (22, 18, 38)  # 边缘更深
    BORDER = (212, 175, 55)  # 古铜金 #d4af37
    BORDER_SOFT = (180, 150, 80, 80)
    ACCENT = (255, 215, 100)  # 亮金 #ffd764
    CORNER_MAIN = (200, 165, 70)  # 主角花色
    CORNER_GLOW = (255, 220, 120, 40)
    CORNER_DOT = (240, 200, 90)
    HIGHLIGHT_FILL = (50, 42, 72)
    HIGHLIGHT_BORDER = (180, 145, 60, 120)
    HIGHLIGHT_BAR = (212, 175, 55)
    TEXT_DIM = (200, 190, 220)


class PaletteLight:
    """浅色版 — 晨雾花朝"""

    BG_CENTER = (255, 252, 248)  # 暖白中心
    BG_EDGE = (240, 235, 228)  # 边缘微暖
    BORDER = (180, 120, 140)  # 玫瑰褐
    BORDER_SOFT = (200, 160, 170, 60)
    ACCENT = (160, 80, 110)  # 玫瑰红
    CORNER_MAIN = (170, 110, 130)  # 主角花色
    CORNER_GLOW = (200, 150, 160, 35)
    CORNER_DOT = (190, 130, 150)
    HIGHLIGHT_FILL = (245, 235, 240)
    HIGHLIGHT_BORDER = (180, 130, 150, 100)
    HIGHLIGHT_BAR = (180, 110, 135)
    TEXT_DIM = (100, 75, 85)


# ── 工具函数 ──────────────────────────────────────────────


def rgba(c, a):
    """组合 RGB 和 alpha"""
    if len(c) == 4:
        return c[:3] + (a,)
    return c + (a,)


def draw_radial_gradient(
    draw, cx, cy, r_inner, r_outer, color_inner, color_outer, size
):
    """绘制径向渐变"""
    w, h = size
    for y in range(h):
        for x in range(0, w, 2):  # 步进 2 加速
            dx, dy = x - cx, y - cy
            dist = math.sqrt(dx * dx + dy * dy)
            if dist > r_outer:
                t = 1.0
            elif dist < r_inner:
                t = 0.0
            else:
                t = (dist - r_inner) / (r_outer - r_inner)
            r = int(color_inner[0] + (color_outer[0] - color_inner[0]) * t)
            g = int(color_inner[1] + (color_outer[1] - color_inner[1]) * t)
            b = int(color_inner[2] + (color_outer[2] - color_inner[2]) * t)
            draw.point((x, y), fill=(r, g, b))
            if x + 1 < w:
                draw.point((x + 1, y), fill=(r, g, b))


def draw_corner_flower(draw, x, y, pal, mx=False, my=False, size=28):
    """
    绘制精美的如意纹角花
    mx/my: 是否镜像翻转
    """
    mr = -1 if mx else 1
    mb = -1 if my else 1
    s = size

    # 1. 外层大弧线 — 主轮廓
    for r, w, alpha in [(s, 3, 200), (s - 4, 2, 150), (s - 8, 1, 100)]:
        bbox = [x - r, y - r, x + r, y + r]
        start = 180 if mx else 270
        start = (start + 90) if my else start
        draw.arc(
            bbox,
            start=start,
            end=start + 90,
            fill=rgba(pal.CORNER_MAIN, alpha),
            width=w,
        )

    # 2. 中层向内卷曲的弧线
    cx = x + mr * (s * 0.5)
    cy = y + mb * (s * 0.5)
    for r, w, alpha in [(s * 0.4, 2, 180), (s * 0.3, 1, 120)]:
        bbox = [cx - r, cy - r, cx + r, cy + r]
        # 反向弧线
        start = 0 if mx else 90
        start = (start + 90) if my else start
        draw.arc(
            bbox,
            start=start,
            end=start + 90,
            fill=rgba(pal.CORNER_MAIN, alpha),
            width=w,
        )

    # 3. 放射状装饰线 — 模拟花瓣
    for angle_deg in [20, 45, 70]:
        rad = math.radians(angle_deg)
        # 从角向外放射
        x1 = x + mr * int(s * 0.3 * math.cos(rad))
        y1 = y + mb * int(s * 0.3 * math.sin(rad))
        x2 = x + mr * int(s * 0.9 * math.cos(rad))
        y2 = y + mb * int(s * 0.9 * math.sin(rad))
        draw.line([(x1, y1), (x2, y2)], fill=rgba(pal.CORNER_MAIN, 120), width=1)
        # 末端小圆点
        draw.ellipse(
            [(x2 - 2, y2 - 2), (x2 + 2, y2 + 2)], fill=rgba(pal.CORNER_DOT, 160)
        )

    # 4. 中心亮点
    cx = x + mr * int(s * 0.25)
    cy = y + mb * int(s * 0.25)
    draw.ellipse(
        [(cx - 3, cy - 3), (cx + 3, cy + 3)], fill=rgba(pal.CORNER_GLOW[:3], 60)
    )
    draw.ellipse([(cx - 1, cy - 1), (cx + 1, cy + 1)], fill=rgba(pal.ACCENT, 200))

    # 5. 小星芒装饰
    for angle_deg in [30, 60]:
        rad = math.radians(angle_deg)
        px = x + mr * int((s - 2) * math.cos(rad))
        py = y + mb * int((s - 2) * math.sin(rad))
        draw.ellipse([(px - 1, py - 1), (px + 1, py + 1)], fill=rgba(pal.ACCENT, 180))


def add_noise(img, intensity=8):
    """添加微妙的颗粒纹理"""
    w, h = img.size
    pixels = img.load()
    for y in range(0, h, 2):
        for x in range(0, w, 2):
            r, g, b, a = pixels[x, y]
            noise = random.randint(-intensity, intensity)
            pixels[x, y] = (
                max(0, min(255, r + noise)),
                max(0, min(255, g + noise)),
                max(0, min(255, b + noise)),
                a,
            )
    return img


def create_background(size, margin, pal, radius=18):
    """创建精美的九宫格背景图"""
    w, h = size
    ml, mt, mr, mb = margin

    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # ── 径向渐变背景 ──
    cx, cy = w // 2, h // 2
    r_max = int(math.sqrt(cx * cx + cy * cy))
    draw_radial_gradient(
        draw, cx, cy, r_max * 0.3, r_max, pal.BG_CENTER, pal.BG_EDGE, size
    )

    # 圆角 alpha 蒙版
    alpha = Image.new("L", size, 0)
    a_draw = ImageDraw.Draw(alpha)
    a_draw.rounded_rectangle([(0, 0), (w - 1, h - 1)], radius=radius, fill=240)
    img.putalpha(alpha)

    # 添加微妙纹理
    img = add_noise(img, intensity=5)

    # ── 装饰叠加层 ──
    overlay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    odraw = ImageDraw.Draw(overlay)

    # 外边框 — 双线
    odraw.rounded_rectangle(
        [(0, 0), (w - 1, h - 1)],
        radius=radius,
        outline=rgba(pal.BORDER, 230),
        width=2,
    )
    odraw.rounded_rectangle(
        [(2, 2), (w - 3, h - 3)],
        radius=radius - 2,
        outline=rgba(pal.BORDER, 120),
        width=1,
    )

    # 内边框光晕
    odraw.rounded_rectangle(
        [(5, 5), (w - 6, h - 6)],
        radius=radius - 4,
        outline=rgba(pal.BORDER_SOFT[:3], 60),
        width=1,
    )

    # 四个角的大如意纹
    corner_size = 30
    draw_corner_flower(odraw, ml, mt, pal, mx=False, my=False, size=corner_size)
    draw_corner_flower(odraw, w - mr, mt, pal, mx=True, my=False, size=corner_size)
    draw_corner_flower(odraw, ml, h - mb, pal, mx=False, my=True, size=corner_size)
    draw_corner_flower(odraw, w - mr, h - mb, pal, mx=True, my=True, size=corner_size)

    # 顶部装饰横条
    bar_w = w - ml - mr - 20
    bar_x = ml + 10
    odraw.rounded_rectangle(
        [(bar_x, mt - 6), (bar_x + bar_w, mt + 2)],
        radius=3,
        fill=rgba(pal.CORNER_GLOW[:3], 50),
    )

    # 底部装饰横条
    odraw.rounded_rectangle(
        [(bar_x, h - mb - 2), (bar_x + bar_w, h - mb + 6)],
        radius=3,
        fill=rgba(pal.CORNER_GLOW[:3], 50),
    )

    # 合并
    result = Image.alpha_composite(img, overlay)
    return result


def create_highlight(size, pal, radius=14):
    """创建高亮背景图"""
    w, h = size

    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # 主填充 — 微渐变
    for y in range(h):
        t = y / max(h - 1, 1)
        r = int(pal.HIGHLIGHT_FILL[0] + 8 * math.sin(t * math.pi))
        g = int(pal.HIGHLIGHT_FILL[1] + 6 * math.sin(t * math.pi))
        b = int(pal.HIGHLIGHT_FILL[2] + 10 * math.sin(t * math.pi))
        draw.line([(0, y), (w, y)], fill=(r, g, b))

    # 圆角蒙版
    alpha = Image.new("L", size, 0)
    a_draw = ImageDraw.Draw(alpha)
    a_draw.rounded_rectangle([(0, 0), (w - 1, h - 1)], radius=radius, fill=200)
    img.putalpha(alpha)

    overlay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    odraw = ImageDraw.Draw(overlay)

    # 高亮边框
    odraw.rounded_rectangle(
        [(1, 1), (w - 2, h - 2)],
        radius=radius,
        outline=rgba(pal.HIGHLIGHT_BORDER[:3], 100),
        width=2,
    )

    # 左侧金色竖条
    odraw.rounded_rectangle(
        [(3, 8), (7, h - 8)],
        radius=3,
        fill=rgba(pal.HIGHLIGHT_BAR, 180),
    )

    # 右侧淡线
    odraw.line(
        [(w - 4, 10), (w - 4, h - 10)], fill=rgba(pal.HIGHLIGHT_BAR, 60), width=1
    )

    return Image.alpha_composite(img, overlay)


def create_arrow(size, pal, direction="right"):
    """箭头图标"""
    w, h = size
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    cx, cy = w // 2, h // 2
    s = min(w, h) * 0.32

    if direction == "left":
        pts = [(cx + s, cy - s), (cx - s * 0.5, cy), (cx + s, cy + s)]
    else:
        pts = [(cx - s, cy - s), (cx + s * 0.5, cy), (cx - s, cy + s)]

    draw.polygon(pts, fill=rgba(pal.ACCENT, 220))
    # 小高光
    if direction == "right":
        draw.polygon(
            [
                (cx - s * 0.3, cy - s * 0.3),
                (cx + s * 0.2, cy),
                (cx - s * 0.3, cy + s * 0.3),
            ],
            fill=rgba(pal.ACCENT, 80),
        )
    else:
        draw.polygon(
            [
                (cx + s * 0.3, cy - s * 0.3),
                (cx - s * 0.2, cy),
                (cx + s * 0.3, cy + s * 0.3),
            ],
            fill=rgba(pal.ACCENT, 80),
        )

    return img


def create_radio(size, pal):
    """单选框图标"""
    w, h = size
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    cx, cy = w // 2, h // 2
    r = min(w, h) * 0.38

    # 外圆 — 双线
    draw.ellipse(
        [(cx - r, cy - r), (cx + r, cy + r)],
        outline=rgba(pal.BORDER, 200),
        width=2,
    )
    draw.ellipse(
        [(cx - r + 2, cy - r + 2), (cx + r - 2, cy + r - 2)],
        outline=rgba(pal.BORDER, 100),
        width=1,
    )

    # 内圆填充
    ir = r * 0.42
    draw.ellipse(
        [(cx - ir, cy - ir), (cx + ir, cy + ir)],
        fill=rgba(pal.ACCENT, 210),
    )
    # 内圆高光
    hr = ir * 0.4
    hx, hy = cx - ir * 0.2, cy - ir * 0.2
    draw.ellipse(
        [(hx - hr, hy - hr), (hx + hr, hy + hr)],
        fill=rgba((255, 255, 255), 40),
    )

    return img


# ── 主流程 ──────────────────────────────────────────────


def generate_theme(out_dir, pal, label):
    """生成一套主题图片"""
    print(f"🎨 生成 {label}...")

    margin = (52, 42, 52, 42)

    # 背景图
    bg = create_background((320, 220), margin, pal, radius=18)
    bg.save(os.path.join(out_dir, "background.png"))
    print(f"  ✅ background.png")

    # 高亮图
    hl = create_highlight((220, 64), pal, radius=14)
    hl.save(os.path.join(out_dir, "highlight.png"))
    print(f"  ✅ highlight.png")

    # 箭头
    arrow = create_arrow((24, 24), pal, "right")
    arrow.save(os.path.join(out_dir, "arrow.png"))
    print(f"  ✅ arrow.png")

    # 翻页按钮
    prev = create_arrow((24, 24), pal, "left")
    prev.save(os.path.join(out_dir, "prev.png"))
    next_btn = create_arrow((24, 24), pal, "right")
    next_btn.save(os.path.join(out_dir, "next.png"))
    print(f"  ✅ prev.png, next.png")

    # 单选框
    radio = create_radio((24, 24), pal)
    radio.save(os.path.join(out_dir, "radio.png"))
    print(f"  ✅ radio.png")

    print(f"  📁 {out_dir}/ 完成\n")


if __name__ == "__main__":
    random.seed(2026)
    generate_theme(OUT_DIR, PaletteDark(), "深色：紫禁城夜")
    # 浅色版不用外部背景，留出右下角的九宫格保护区。
    for name in ["arrow", "prev", "next", "radio"]:
        direction = {"prev": "left", "next": "right", "arrow": "right"}
        img = (
            create_radio((24, 24), PaletteLight())
            if name == "radio"
            else create_arrow((24, 24), PaletteLight(), direction[name])
        )
        img.save(os.path.join(OUT_DIR_LIGHT, name + ".png"))
    for name, size, fill in [
        ("highlight", (220, 64), "#ebdfd2"),
        ("background", (320, 220), "#fffaf4"),
    ]:
        img = Image.new("RGBA", size)
        d = ImageDraw.Draw(img)
        d.rounded_rectangle(
            (0, 0, size[0] - 1, size[1] - 1), radius=12, fill=fill, outline="#d5b999"
        )
        if name == "background":
            ink = "#745344"
            for x in (261, 291):
                d.ellipse((x - 8, 187, x + 8, 216), "#fffdfb", ink, 2)
            for x in (252, 298):
                d.ellipse((x - 8, 174, x + 8, 198), "#c18b6a", ink, 2)
            d.rounded_rectangle((253, 169, 298, 204), 17, "#fffdfb", ink, 2)
            for x in (267, 284):
                d.ellipse((x - 2, 183, x + 2, 188), ink)
                d.ellipse((x - 4, 190, x + 4, 193), "#ffbfb3")
            d.ellipse((273, 188, 278, 192), ink)
            d.arc((271, 189, 280, 197), 0, 180, ink, 2)
        img.save(os.path.join(OUT_DIR_LIGHT, name + ".png"))
