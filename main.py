from utils.audio import record_audio
from services.deepgram_service import transcribe
from services.groq_service import process_text
from utils.injector import paste_text
from utils.hotkey import listen_hotkey
import threading

def run_pipeline():
    audio_bytes = record_audio(5)

    text = transcribe(audio_bytes)
    print("📝 Raw:", text)

    text = process_text(text)
    print("✨ Final:", text)

    paste_text(text)

def start():
    # Run UI in separate thread
    from ui.app_ui import start_ui
    threading.Thread(target=start_ui).start()

    # Listen for hotkey
    listen_hotkey(run_pipeline)

if __name__ == "__main__":
    start()