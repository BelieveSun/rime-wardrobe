from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

base = Path(__file__).resolve().parent
root = base.parent.parent
(root/'dist').mkdir(exist_ok=True)
with ZipFile(root/'dist/fcitx5-kitsune-animated.zip','w',ZIP_DEFLATED) as z:
    for name in ['LICENSE','NOTICE.md','docs/tea.gif','docs/KITSUNE.md']:
        z.write(root/name,'INSTALL.md' if name.endswith('KITSUNE.md') else name)
    for name in ['install.sh','uninstall.sh','preview.js','preview.sh','art.txt','render.py']:
        z.write(base/name,name if name in ('install.sh','uninstall.sh') else 'tools/kitsune/'+name)
    for name in 'extension.js skin.js frame.js metadata.json stylesheet.css bud.png stars.png tail.png fox0.png fox1.png fox2.png'.split():
        path = 'themes/gnome/kitsune@fcitx.local/'+name
        z.write(root/path,path)
