"""从同文默认主题、独立配色和万象键位生成可直接部署的皮肤。"""

from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parents[1]
THEMES = ROOT / "themes/trime"
TEMPLATE = ROOT / "vendor/trime/trime.yaml"
HINTS = dict(
    zip(
        "qwertyuiopasdfghjklzxcvbnm",
        "iu|ia ua|e|uan van|ve ue|ing uai|u|i|o uo|vn un|a|ong iong|iang uang|en|eng|ang|an|ao|ai|ei|ie|iao|v ui|ou|in|ian".split(
            "|"
        ),
    )
)
HOLD = dict(
    zip(
        HINTS,
        list('!@#$%^&*"')
        + [
            "danyinhao",
            "select_all",
            "shenglue",
            "pozhe",
            "-",
            "=",
            "[",
            "]",
            ":",
            ";",
            "rev",
            "cut",
            "copy",
            "paste",
            "/",
            chr(92),
            chr(96),
        ],
    )
)
NUMBERS = "1234567890"
EXTRA = {
    "trime_switch_schema": {"send": "Shift+space", "label": ""},
    "BS": {"send": "BackSpace", "repeatable": True, "label": "⌫"},
    "rev": {"send": "Control+z", "label": "↶"},
    "kb_edit": {"send": "Eisu_toggle", "select": "edit", "label": "编辑"},
    "kb_func": {"send": "Eisu_toggle", "select": "func", "label": "工具"},
    "liquid_keyboard_clipboard": {
        "send": "FUNCTION",
        "command": "clipboard_window",
        "option": "0",
        "label": "剪贴",
    },
}
for k, v in zip(
    ("douhao", "juhao", "xiegang", "shenglue", "pozhe", "danyinhao"),
    [",", ".", "/", "……", "——", "'"],
):
    EXTRA[k] = {"label": v[0], "text": v}
for digit in NUMBERS:
    EXTRA["num" + digit] = {"label": digit, "send": digit}


def panel(actions):
    return {"width": 25, "keys": [{"click": a} for a in actions.split()]}


def keyboard(slug, double):
    mist = slug in ("mist", "round", "biscuit")
    keys = []

    def add(click, width=10, color="main_back_color", **attrs):
        key = dict(
            click=click,
            width=width,
            key_back_color=color,
            hilited_key_back_color="hilited_main_back_color",
            **attrs,
        )
        keys.append(key)
        return key

    for d in NUMBERS:
        add("num" + d, color="mist_number" if mist else "off_key_back_color", height=35)
    for row, letters in enumerate(("qwertyuiop", "asdfghjkl", "zxcvbnm")):
        if row == 1:
            keys.append({"width": 5})
        if row == 2:
            add("Shift_L", 15, "main_back_color" if mist else "off_key_back_color")
        for letter in letters:
            color = (
                ("main_back_color", "mist_middle", "mist_lower")[row]
                if mist
                else "main_back_color"
            )
            key = add(letter, color=color, long_click=HOLD[letter])
            if letter == "g":
                key["swipe_down"] = "kb_edit"
                if not double:
                    key["hint"] = "<ɪ>"
            if double:
                key.update(
                    hint=HINTS[letter], symbol_text_size=7 if letter in "sd" else 8
                )
    add(
        "BS", 15, "main_back_color" if mist else "off_key_back_color", swipe_up="Escape"
    )
    add(
        "Keyboard_symbols",
        11,
        "mist_number" if mist else "off_key_back_color",
        composing="Tab",
        long_click="Color_switch",
        label="符",
    )
    add("Keyboard_number", 11, "off_key_back_color", label="123", height=50)
    punctuation = "off_key_back_color" if mist else "main_back_color"
    add("douhao", color=punctuation, label="，", long_click="、")
    add(
        "space",
        32,
        "space_back_color",
        long_click="trime_switch_schema",
        swipe_down="liquid_keyboard_clipboard",
        swipe_up="Clear",
        hint="长按切换全拼/双拼",
        symbol_text_size=8,
    ).update(hilited_key_back_color="hilited_space_back_color")
    add("juhao", color=punctuation, label="。", long_click="?")
    add("xiegang", 11, "off_key_back_color")
    add(
        "Return",
        15,
        "enter_back_color",
        long_click="kb_func",
        swipe_up="CommitScriptText",
        key_text_color="enter_text_color",
    ).update(hilited_key_back_color="hilited_enter_back_color")
    keys.append({"click": "", "height": 2, "width": 98})
    if slug == "biscuit":
        # 给插画留出下半键帽，避免功能标签遮住脸部。
        pets = {
            "Keyboard_symbols": ("pet_bun", 10),
            "BS": ("pet_pup", 13),
            "Return": ("pet_dog", 11),
            "space": ("pet_friends", 10),
            "Shift_L": ("caramel", 13),
        }
        for key in keys:
            c = key.get("click")
            if c in pets:
                bg, size = pets[c]
                key.update(key_back_color=bg, key_text_size=size)
                if c in ("space", "Shift_L"):
                    key.update(
                        key_text_color="cream_label", key_symbol_color="cream_label"
                    )
                else:
                    key["key_text_offset_y"] = -12
                if c == "Return":
                    key["label"] = "回车"
    return dict(
        name="万象双拼" if double else "万象全拼",
        ascii_mode=0,
        lock=True,
        label_transform="uppercase",
        keyboard_height=256,
        keyboard_height_land=200,
        horizontal_gap=7,
        vertical_gap=8,
        round_corner=10 if mist else 6,
        key_symbol_offset_x=9,
        key_hint_offset_y=-0.5,
        key_press_offset_y=3,
        height=50,
        width=10,
        keys=keys,
    )


def generate():
    # 保留上游词法写法。颜色十六进制、特殊字符及引用不经 YAML 二次序列化。
    raw = TEMPLATE.read_text()
    head, tail = raw.split("preset_color_schemes:\n", 1)
    tail = "liquid_keyboard:" + tail.split("\nliquid_keyboard:", 1)[1]
    for file in sorted((THEMES / "palettes").glob("*.yaml")):
        slug = file.stem
        palette = file.read_text()
        name = yaml.safe_load(palette)["default"]["name"]
        start = (
            head[: head.index("name:")]
            + "# Rime Wardrobe 2026-12-29 修改配色、键盘与方案切换\n"
        )
        start += (
            "name: "
            + name
            + "\nauthor: Rime Wardrobe\n\nstyle:\n  color_scheme: default\n"
        )
        start += head.split("\nstyle:\n", 1)[1]
        if slug in ("round", "biscuit"):
            start = start.replace(
                "key_font: symbol.ttf", "key_font: CloudMistRound.ttf"
            )
        start = start.replace("key_text_size: 22", "key_text_size: 20").replace(
            "keyboard_height: 250", "keyboard_height: 256"
        )
        layouts = {
            "wanxiang_pro": keyboard(slug, True),
            "wanxiang_pro_pinyin": keyboard(slug, False),
            "edit": panel(
                "Home Up End Keyboard_default Left Down Right BackSpace select_all cut copy paste"
            ),
            "func": panel(
                "Menu Settings Theme_settings Keyboard_default Mode_switch IME_switch clipboard_window Hide"
            ),
        }
        text = start + "preset_color_schemes:\n" + palette.rstrip() + "\n" + tail
        for section, data in [("preset_keys", EXTRA), ("preset_keyboards", layouts)]:
            marker = section + ":\n"
            block = yaml.safe_dump(
                data, sort_keys=False, allow_unicode=True, width=1000
            )
            text = text.replace(
                marker,
                marker + "".join("  " + line + "\n" for line in block.splitlines()),
                1,
            )
        yield slug, name, text
