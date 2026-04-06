import tkinter as tk
from services.deepgram_service import get_balance
from services.groq_service import get_groq_balance

def start_ui():
    root = tk.Tk()
    root.title("VocalFlow Windows")
    root.geometry("300x200")

    title = tk.Label(root, text="🎤 VocalFlow", font=("Arial", 16))
    title.pack(pady=10)

    instruction = tk.Label(root, text="Press Ctrl+Space to Speak")
    instruction.pack(pady=5)

    # Fetch balances
    try:
        dg_data = get_balance()
        dg_balance = "Fetched"
    except:
        dg_balance = "Error"

    groq_balance = get_groq_balance()

    dg_label = tk.Label(root, text=f"Deepgram: {dg_balance}")
    dg_label.pack(pady=5)

    groq_label = tk.Label(root, text=f"Groq: {groq_balance}")
    groq_label.pack(pady=5)

    root.mainloop()