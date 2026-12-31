"""检查可以交付给用户的压缩包和 APK，不读取开发者的输入法目录。"""

import configparser
from pathlib import Path
import re
import sys
from zipfile import ZipFile
import yaml

root = Path(__file__).resolve().parents[1]
out = root / "dist"
load = lambda raw: yaml.load(raw, Loader=getattr(yaml, "CSafeLoader", yaml.SafeLoader))
with ZipFile(out / "fcitx5.zip") as z:
    configs = [n for n in z.namelist() if n.endswith("/theme.conf")]
    assert configs == ["kitsune-tea/theme.conf"]
    assert {"install.sh", "INSTALL.md", "preview.png"} <= set(z.namelist())
    for conf in configs:
        cfg = configparser.ConfigParser(interpolation=None)
        cfg.read_string(z.read(conf).decode())
        for section in cfg.sections():
            for k, v in cfg[section].items():
                if k in ("image", "overlay"):
                    assert z.read(conf.split("/")[0] + "/" + v).startswith(b"\x89PNG")
with ZipFile(out / "fcitx5-moon-pup.zip") as z:
    cfg = configparser.ConfigParser(interpolation=None)
    cfg.read_string(z.read("moon-pup/theme.conf").decode())
    for section in cfg.sections():
        for key, name in cfg[section].items():
            if key in ("image", "overlay"):
                assert z.read("moon-pup/" + name).startswith(b"\x89PNG")
with ZipFile(out / "fcitx5-moon-pup-animated.zip") as z:
    prefix = "themes/gnome/moon-pup@fcitx.local/"
    css = z.read(prefix + "stylesheet.css").decode()
    for layer in re.findall(r'url\("([^"]+)"\)', css):
        assert z.read(prefix + layer).startswith(b"<svg")
    assert not any("kimpanel@kde.org/" in n for n in z.namelist())
with ZipFile(out / "trime.zip") as z:
    skins = [n for n in z.namelist() if n.endswith(".trime.yaml")]
    assert len(skins) == 11 and not z.testzip()
    for n in skins:
        raw = z.read(n)
        assert "简纯".encode() not in raw and b"__build_info:" not in raw
        d = load(raw)
        assert d["name"] + ".trime.yaml" == n
        assert d["preset_keys"]["trime_switch_schema"]["send"] == "Shift+space"
        if d["style"]["key_font"] == "CloudMistRound.ttf":
            assert z.read("fonts/CloudMistRound.ttf") and z.read(
                "fonts/Comfortaa-OFL.txt"
            )
        for value in d["preset_color_schemes"]["default"].values():
            if str(value).endswith(".png"):
                assert z.read("backgrounds/" + value)
        for name in ["wanxiang_pro", "wanxiang_pro_pinyin"]:
            layout = d["preset_keyboards"][name]
            keys = layout["keys"]
            assert len(keys) == 47 and layout["keyboard_height"] == 256
            assert (
                "".join(d["preset_keys"][i["click"]]["send"] for i in keys[:10])
                == "1234567890"
            )
            assert (
                keys[42]["long_click"] == "trime_switch_schema"
                and keys[42]["click"] == "space"
            )
            assert keys[10].get("hint") == ("iu" if name == "wanxiang_pro" else None)
            for k in keys:
                if "key_back_color" in k:
                    assert (
                        k["key_back_color"] in d["preset_color_schemes"]["default"]
                    ), (n, k)
            for a, b in [(0, 10), (10, 20), (20, 30), (30, 39), (39, 46)]:
                assert 95 <= sum(k["width"] for k in keys[a:b]) <= 100
with ZipFile(out / "schemas.zip") as z:
    for mode, suffix, dest in [
        ("wanxiang_pro", "zrm", "wanxiang_pro_pinyin"),
        ("wanxiang_pro_pinyin", "pinyin", "wanxiang_pro"),
    ]:
        d = load(z.read(mode + ".schema.yaml"))
        ref = "wanxiang_reverse_" + suffix
        assert (
            ref in d["schema"]["dependencies"] and d["wanxiang_reverse"]["prism"] == ref
        )
        assert load(z.read(ref + ".schema.yaml"))["translator"]["prism"] == ref
        assert any(
            k.get("select") == dest and k.get("accept") == "Shift+space"
            for k in d["key_binder"]["bindings"]
        )
if len(sys.argv) > 1:
    with ZipFile(sys.argv[1]) as apk:
        assert not apk.testzip()
        assert not any(
            n.endswith((".zip", ".gram", ".keystore", ".jks")) for n in apk.namelist()
        )
        files = {f.name for f in (out / "assets").iterdir()}
        assert {n[7:] for n in apk.namelist() if n.startswith("assets/")} == files
        java = next((root / "android/src").rglob("MainActivity.java")).read_text()
        for name in files:
            assert apk.read("assets/" + name) == (out / "assets" / name).read_bytes()
            if name.startswith("skin_"):
                assert name in java and name.encode() in apk.read("classes.dex")
        java = java.split("String[][] skins = {", 1)[1].split("};", 1)[0]
        for file in re.findall(r'\{"([^"]+)", "(?:backgrounds/|fonts/)?[^"]+"\}', java):
            assert file in files
print("星野小狗和茶狐桌面主题、11 套移动主题、4 份方案校验通过")
