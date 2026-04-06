import keyboard

def listen_hotkey(callback):
    print("🎯 Press CTRL + SPACE to start dictation")
    keyboard.add_hotkey("ctrl+space", callback)
    keyboard.wait()