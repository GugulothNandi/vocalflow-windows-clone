import pyperclip
import keyboard
import time

def paste_text(text):
    if not text:
        print("⚠️ No text to paste")
        return

    pyperclip.copy(text)
    time.sleep(0.2)
    keyboard.press_and_release("ctrl+v")