import {frame, loadArt} from './frame.js';
import Clutter from 'gi://Clutter';
import GLib from 'gi://GLib';
import St from 'gi://St';
import * as Main from 'resource:///org/gnome/shell/ui/main.js';

function paint(area, art, time) {
    const [width, height] = area.get_surface_size();
    if (width < 1 || height < 1) return;
    const c = area.get_context();
    try {
        const scale = St.ThemeContext.get_for_stage(global.stage).scale_factor;
        c.scale(scale, scale);
        const w = width / scale, h = height / scale;
        frame(c, w, h, art, time);
    } finally {
        c.$dispose();
    }
}

export function start(path) {
    const art = loadArt(path);
    const panels = new Map();
    function attach(panel) {
        if (!panel.has_style_class_name?.('kimpanel-popup-boxpointer') || panels.has(panel)) return;
        const bin = panel.bin, body = bin?.get_child();
        if (!body?.has_style_class_name?.('kimpanel-popup-content')) return;
        // 绘图层没有固有尺寸，候选区独自决定首选宽高和点击范围。
        const stack = new St.Widget({layout_manager: new Clutter.BinLayout()});
        // 桌面菜单主题会强制覆盖候选项的选中颜色。
        const groups = new Map();
        const strip = item => {
            if (item.has_style_class_name?.('kimpanel-candidate-item'))
                item.remove_style_class_name('popup-menu-item');
        };
        const watch = list => {
            if (groups.has(list)) return;
            list.get_children().forEach(strip);
            groups.set(list, list.connect('child-added', (_, item) => strip(item)));
        };
        body.get_children().forEach(watch);
        const added = body.connect('child-added', (_, list) => watch(list));
        const canvas = new St.DrawingArea({reactive:false, x_expand:true, y_expand:true});
        stack.add_child(canvas);
        let timer = 0, t = 0;
        canvas.connect('repaint', a => paint(a, art, t));
        const stop = () => {
            if (timer) GLib.Source.remove(timer);
            timer = 0;
        };
        function animate() {
            stop();
            if (!stack.mapped || !St.Settings.get().enable_animations) return;
            t = 0;
            const startTime = GLib.get_monotonic_time();
            stack.set_pivot_point(.2, .5);
            stack.set_scale(.97, .9);
            stack.ease({scale_x:1, scale_y:1, duration:185, mode:Clutter.AnimationMode.EASE_OUT_CUBIC});
            timer = GLib.timeout_add(GLib.PRIORITY_DEFAULT, 50, () => {
                t = (GLib.get_monotonic_time()-startTime)/1000;
                canvas.queue_repaint();
                return GLib.SOURCE_CONTINUE;
            });
        }
        const settings = St.Settings.get();
        const changed = settings.connect('notify::enable-animations', () => {
            stack.remove_all_transitions();
            stack.set_scale(1, 1);
            t = 0;
            animate();
            canvas.queue_repaint();
        });
        const mapped = stack.connect('notify::mapped', animate);
        const destroyed = panel.connect('destroy', () => { stop(); settings.disconnect(changed); panels.delete(panel); });
        // 使用 Blur My Shell 的局部排除标记，保留耳朵周围的透明区域。
        panel.add_style_class_name("bms-popup-blur-skip");
        body.add_style_class_name("bms-popup-blur-skip");
        panel.remove_style_class_name("popup-menu");
        body.remove_style_class_name("popup-menu-content");
        panel.add_style_class_name('kitsune');
        bin.set_child(null);
        stack.add_child(body);
        bin.set_child(stack);
        if (stack.mapped) animate();
        panels.set(panel, () => {
            stop();
            settings.disconnect(changed);
            stack.disconnect(mapped);
            body.disconnect(added);
            for (const [list, id] of groups) {
                list.disconnect(id);
                for (const item of list.get_children())
                    if (item.has_style_class_name?.('kimpanel-candidate-item'))
                        item.add_style_class_name('popup-menu-item');
            }
            panel.disconnect(destroyed);
            panel.remove_style_class_name('kitsune');
            body.add_style_class_name("popup-menu-content");
            panel.remove_style_class_name("bms-popup-blur-skip");
            body.remove_style_class_name("bms-popup-blur-skip");
            panel.add_style_class_name("popup-menu");
            stack.remove_child(body);
            bin.set_child(body);
            stack.destroy();
        });
    }
    for (const actor of Main.uiGroup.get_children()) attach(actor);
    const id = Main.uiGroup.connect('child-added', (_, a) => attach(a));
    return () => {
        Main.uiGroup.disconnect(id);
        for (const undo of panels.values()) undo();
        panels.clear();
    };
}
