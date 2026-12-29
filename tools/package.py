"""按白名单打包，避免把本机用户目录和签名材料带进发布包。"""

from zipfile import ZipFile, ZIP_DEFLATED
from themes import ROOT, THEMES, generate

OUT = ROOT / "dist"
LEGAL = {
    p.name: p.read_bytes()
    for p in [
        ROOT / "NOTICE.md",
        ROOT / "LICENSE",
        ROOT / "licenses/CC-BY-4.0.txt",
        THEMES / "fonts/Comfortaa-OFL.txt",
    ]
}


def archive(name, files):
    with ZipFile(OUT / name, "w", ZIP_DEFLATED) as z:
        for key, data in sorted({**LEGAL, **files}.items()):
            z.writestr(key, data)


def package():
    OUT.mkdir(exist_ok=True)
    assets = dict(LEGAL)
    mobile = {}
    for slug, name, text in generate():
        assets["skin_" + slug + ".trime.yaml"] = mobile[name + ".trime.yaml"] = (
            text.encode()
        )
    for pattern in ["backgrounds/*.png", "fonts/*.ttf", "fonts/*-OFL.txt"]:
        for p in THEMES.glob(pattern):
            assets[p.name] = mobile[str(p.relative_to(THEMES))] = p.read_bytes()
    schemas = {p.name: p.read_bytes() for p in (ROOT / "schemas").glob("*.yaml")}
    assets.update(schemas)
    target = OUT / "assets"
    target.mkdir(exist_ok=True)
    for f in target.iterdir():
        if f.name not in assets or f.is_symlink():
            raise ValueError("发现未登记的构建文件，请检查 " + str(f))
    for name, data in assets.items():
        (target / name).write_bytes(data)
    archive("trime.zip", mobile)
    archive("schemas.zip", schemas)
    fcitx = ROOT / "themes/fcitx5"
    archive(
        "fcitx5.zip",
        {
            "install.sh": (ROOT / "tools/install.sh").read_bytes(),
            "INSTALL.md": (ROOT / "docs/FCITX5.md").read_bytes(),
            "preview.png": (ROOT / "docs/tea.png").read_bytes(),
            **{
                str(p.relative_to(fcitx)): p.read_bytes()
                for pattern in ["kitsune-tea/theme.conf", "kitsune-tea/*.png"]
                for p in fcitx.glob(pattern)
            },
        },
    )


if __name__ == "__main__":
    package()
