import Cairo from 'cairo';
import {loadArt, frame} from '../../themes/gnome/kitsune@fcitx.local/frame.js';

const art = loadArt('themes/gnome/kitsune@fcitx.local');
const width = 416, height = 78;
for (let i = 0; i < 63; i++) {
    const time = i * 50;
    const surface = new Cairo.ImageSurface(Cairo.Format.ARGB32, 896, 220);
    const c = new Cairo.Context(surface);
    c.setSourceRGB(.975, .973, .96);
    c.paint();
    c.scale(2, 2);
    c.translate(16, 16);
    const k = Math.pow(1 - Math.min(1, time / 185), 3);
    c.translate(.2 * width, .5 * height);
    c.scale(1 - .03 * k, 1 - .1 * k);
    c.translate(-.2 * width, -.5 * height);
    c.save();
    frame(c, width, height, art, time);
    c.restore();
    c.selectFontFace('Noto Sans CJK SC', Cairo.FontSlant.NORMAL, Cairo.FontWeight.NORMAL);
    c.setFontSize(15);
    c.setSourceRGB(.40,.23,.19);
    c.moveTo(19, 35);
    c.showText('hu li');
    c.setSourceRGB(.08,.41,.36);
    c.rectangle(14,42,64,27);
    c.fill();
    ['狐狸', '护理', '互利', '湖里', '壶里'].forEach((word, j) => {
        if (j === 0) c.setSourceRGB(1,1,1);
        else c.setSourceRGB(.34,.19,.14);
        c.moveTo(21 + 63*j, 61);
        c.showText((j+1)+' '+word);
    });
    surface.writeToPNG(ARGV[0]+'/'+i+'.png');
    c.$dispose();
}
