from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

f = instantiateVariableFont(TTFont("Comfortaa.ttf"), {"wght": 650})
n = f["name"]
n.names = [
    r for r in n.names if r.nameID not in [1, 2, 3, 4, 6, 16, 17, 25] and r.nameID < 256
]
for i, v in {
    1: "Cloud Mist Round",
    2: "Regular",
    3: "CloudMistRound-650-1.0",
    4: "Cloud Mist Round",
    6: "CloudMistRound-Regular",
}.items():
    n.setName(v, i, 3, 1, 1033)
f.save("themes/trime/fonts/CloudMistRound.ttf")
