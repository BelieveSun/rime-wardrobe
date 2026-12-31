import {Extension} from 'resource:///org/gnome/shell/extensions/extension.js';
import * as Main from 'resource:///org/gnome/shell/ui/main.js';
import Clutter from 'gi://Clutter';
import GLib from 'gi://GLib';
import St from 'gi://St';

class MoonPup {
    constructor(root) {
        this.root = root;
        this.parts = [];
        const part = (parent, name, x = 0.5, y = 0.5) => {
            const actor = new St.Widget({
                layout_manager: new Clutter.BinLayout(),
                style_class: name ? 'night-' + name : '',
                x_expand: true, y_expand: true,
            });
            actor.set_pivot_point(x, y);
            parent.add_child(actor);
            this.parts.push(actor);
            return actor;
        };
        this.stars = part(root, 'stars');
        this.head = part(root, 'head', 0.5, 0.7);
        this.ears = part(this.head, 'ears', 0.5, 0.32);
        this.eyes = part(this.head, 'eyes', 0.5, 0.49);
        this.mouth = part(this.head, 'mouth');
        this.smile = part(this.head, 'smile');
        this.nap = part(this.head, 'nap');
        this.sleep = part(root, 'sleep');
        part(root, 'paws');
        this.stop();
    }

    stop() {
        if (this.timer)
            GLib.Source.remove(this.timer);
        this.timer = 0; this.angle = 0;
        for (const actor of this.parts) {
            actor.remove_all_transitions();
            actor.translation_y = actor.translation_x = actor.rotation_angle_z = 0;
            actor.scale_x = actor.scale_y = 1;
            actor.opacity = 255;
        }
        this.sleep.opacity = this.smile.opacity = this.nap.opacity = 0;
    }

    start() {
        this.stop();
        if (!St.Settings.get().enable_animations)
            return;
        this.last = GLib.get_monotonic_time() / 1000;
        this.nextBlink = this.last + 1300;
        this.streak = this.happyUntil = this.beat = 0;
        this.head.translation_y = 7;
        this.head.ease({translation_y: 0, duration: 360, mode: Clutter.AnimationMode.EASE_OUT_BACK});
        this.timer = GLib.timeout_add(GLib.PRIORITY_DEFAULT, 100, () => {
            this.tick(GLib.get_monotonic_time() / 1000);
            return GLib.SOURCE_CONTINUE;
        });
    }

    react(index, count, typing) {
        if (!this.timer)
            return;
        const now = GLib.get_monotonic_time() / 1000;
        if (typing) {
            this.streak = now - this.last < 290 ? this.streak + 1 : 1;
            if (this.streak >= 4)
                this.happyUntil = now + 430;
        }
        this.last = now;
        this.eyes.ease({translation_x: -2.6 + 3.6 * index / Math.max(1, count - 1), duration: 145});
        if (now - this.beat < 125)
            return;
        this.beat = now; this.angle = 0;
        this.ears.scale_x = 1.09;
        this.ears.scale_y = 0.79;
        this.ears.ease({scale_x: 1, scale_y: 1, duration: 325, mode: Clutter.AnimationMode.EASE_OUT_BACK});
        this.head.translation_y = -2.5;
        this.head.ease({translation_y: 0, rotation_angle_z: 0, duration: 225});
    }

    tick(now) {
        const idle = now - this.last;
        const asleep = idle > 8500;
        const happy = now < this.happyUntil;
        this.eyes.opacity = asleep || happy ? 0 : 255;
        this.smile.opacity = happy ? 255 : 0;
        this.nap.opacity = asleep ? 255 : 0;
        this.mouth.opacity = asleep ? 0 : 255;
        if (now >= this.nextBlink) {
            this.nextBlink = now + 2500 + Math.random() * 2100;
            this.eyes.scale_y = 0.08;
            this.eyes.ease({scale_y: 1, duration: 165});
        }
        if (idle > 500) {
            const angle = asleep ? -4 : idle > 2200 ? 12 : 0;
            if (this.angle !== angle) {
                this.angle = angle;
                this.head.ease({rotation_angle_z: angle, duration: 450});
            }
        }
        this.stars.opacity = Math.round(148 + 100 * Math.sin(now / 480));
        this.sleep.opacity = asleep ? 255 : 0;
        if (asleep) {
            this.sleep.translation_x = -5; this.sleep.translation_y = 3 * Math.sin(now / 600);
            this.head.translation_y = 4 + Math.sin(now / 600);
        }
    }
}

// Decorate stock Kimpanel only. Leave its cursor, text and input handlers intact.
export function start() {
    const panels = new Map();
    function attach(panel) {
        if (panels.has(panel) || !panel.has_style_class_name?.('kimpanel-popup-boxpointer'))
            return;
        const bin = panel.bin;
        const body = bin?.get_child();
        if (!body?.has_style_class_name?.('kimpanel-popup-content'))
            return;
        const row = new St.BoxLayout({style_class: 'moon-row'});
        const dog = new St.Widget({style_class: 'moon-dog',
            layout_manager: new Clutter.BinLayout(), y_align: Clutter.ActorAlign.END});
        const pet = new MoonPup(dog);
        const settings = St.Settings.get();
        const sync = () => row.mapped ? pet.start() : pet.stop();
        const changed = settings.connect('notify::enable-animations', sync);
        const mapped = row.connect('notify::mapped', sync);
        // Observe changes, never read or retain the user's text.
        const watch = item => {
            if (item.has_style_class_name?.('kimpanel-label')) {
                const candidate = item.has_style_class_name('kimpanel-candidate-item');
                item.connectObject('notify::text', () => {
                    if (!candidate || item.get_parent()?.get_first_child() === item)
                        pet.react(0, 1, true);
                }, row);
                if (candidate) {
                    item.connectObject('notify::pseudo-class', () => {
                        const list = item.get_parent();
                        if (list && item.has_style_pseudo_class('active'))
                            pet.react(list.get_children().indexOf(item), list.get_n_children(), false);
                    }, row);
                }
            }
            item.connectObject('child-added', (_, child) => watch(child),
                'child-removed', (_, child) => unwatch(child), row);
            item.get_children().forEach(watch);
        };
        function unwatch(item) {
            item.disconnectObject(row);
            item.get_children().forEach(unwatch);
        }
        watch(body);
        panel.add_style_class_name('moon-pup');
        bin.set_child(null);
        row.add_child(body);
        row.add_child(dog);
        bin.set_child(row);
        function cleanup() {
            settings.disconnect(changed);
            pet.stop();
            panels.delete(panel);
        }
        const destroyed = panel.connect('destroy', cleanup);
        panels.set(panel, () => {
            panel.disconnect(destroyed);
            row.disconnect(mapped);
            unwatch(body);
            cleanup();
            panel.remove_style_class_name('moon-pup');
            row.remove_child(body);
            bin.set_child(body);
            row.destroy();
        });
    }
    Main.uiGroup.get_children().forEach(attach);
    const id = Main.uiGroup.connect('child-added', (_, panel) => attach(panel));
    return () => {
        Main.uiGroup.disconnect(id);
        for (const undo of panels.values())
            undo();
    };
}

export default class MoonPupExtension extends Extension {
    enable() { this.stop = start(); }
    disable() { this.stop?.(); this.stop = null; }
}
