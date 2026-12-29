import {Extension} from 'resource:///org/gnome/shell/extensions/extension.js';
import {start} from './skin.js';

export default class Kitsune extends Extension {
    enable() {
        this.stop = start(this.path);
    }

    disable() {
        this.stop?.();
        this.stop = null;
    }
}
