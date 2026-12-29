from pathlib import Path
import gi,cairo
gi.require_version('Rsvg','2.0')
from gi.repository import Rsvg
# 从原始矢量路径拆出尾巴和头部，避免摆动时牵动身体。
base=Path(__file__).resolve().parent
out=base.parent.parent/'themes/gnome/kitsune@fcitx.local'
src=(base/'art.txt').read_text()
defs=src.split('</defs>')[0]+'</defs>'
group=src[src.index('<g stroke='):].split('>')[0]+'>'
def save(name,s):
    xml=f'<svg xmlns="http://www.w3.org/2000/svg" width="144" height="128">{defs}<g transform="translate(-344 12)">{group}{s}</g></g></svg>'
    canvas=cairo.ImageSurface(cairo.FORMAT_ARGB32,288,256)
    c=cairo.Context(canvas)
    c.scale(2,2)
    Rsvg.Handle.new_from_data(xml.encode()).render_cairo(c)
    canvas.write_to_png(str(out/(name+'.png')))
a=src.index('<path fill="url(#fur)"')
b=src.index('<path fill="url(#fur)"',a+1)
d=src.index('<path fill="#3a9381"')
save('tail',src[a:b])
save('bud','<g transform="translate(322 -10)">'+src[d:src.index('</g>',d)]+'</g>')
save('stars','<g stroke="none">'+src[src.index('<path fill="#ef9845"'):]+'</g>')
for i in range(3):
    face=src[b:d]
    if i==1:
        face=face.replace('ry="4"','ry="1"')
    if i==2:
        face=face.replace('385 21 390 4 Q402 4','379 24 382 9 Q397 6').replace('393 10','386 14').replace('444 4 454 4 Q459 20','447 8 461 10 Q464 23').replace('451 10','457 15')
    save('fox'+str(i),face)
