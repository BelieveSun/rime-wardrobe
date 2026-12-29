import Cairo from 'cairo';

export function loadArt(path) {
    const art = {};
    for (const key of ['bud','tail','stars','fox0','fox1','fox2'])
        art[key] = Cairo.ImageSurface.createFromPNG(path + '/' + key + '.png');
    return art;
}

// 预览图和桌面共用绘制函数，时间单位为毫秒。
export function frame(c, w, h, art, time) {
    if (w < 60 || h < 25) return;
    const right = w - 8, bottom = h - 2, r = Math.min(12, (bottom - 10) / 2);
    c.arc(right-r, 10+r, r, -Math.PI/2, 0);
    c.arc(right-r, bottom-r, r, 0, Math.PI/2);
    c.arc(2+r, bottom-r, r, Math.PI/2, Math.PI);
    c.arc(2+r, 10+r, r, Math.PI, 1.5*Math.PI);
    c.closePath();
    const paper = new Cairo.LinearGradient(0, 10, 0, bottom);
    paper.addColorStopRGB(0, 1, .995, .97);
    paper.addColorStopRGB(1, 1, .94, .86);
    c.setSource(paper);
    c.fillPreserve();
    c.setLineWidth(1.2);
    c.setSourceRGB(.51, .27, .21);
    c.stroke();
    c.save();
    c.translate(13, -4);
    c.scale(.295, .295);
    c.setSourceSurface(art.bud, 0, 0);
    c.paint();
    c.restore();
    const s = Math.min(.64, (h-2)/106);
    c.translate(w - 132*s, bottom - 115*s);
    c.scale(s, s);
    const draw = img => {
        c.save();
        c.scale(.5, .5);
        c.setSourceSurface(img, 0, 0);
        c.paint();
        c.restore();
    };
    c.save();
    c.translate(62, 101);
    c.rotate(.105 * Math.sin(time * .004));
    c.translate(-62, -101);
    draw(art.tail);
    c.restore();
    const ear = time % 3700;
    draw(time % 2850 > 2720 ? art.fox1 :
        (ear > 620 && ear < 770 || ear > 850 && ear < 960) ? art.fox2 : art.fox0);
    draw(art.stars);
}
