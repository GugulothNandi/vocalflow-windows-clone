# 🎤 VocalFlow Windows Clone

## 📌 Overview
This project is a Windows clone of VocalFlow, a lightweight voice dictation app. It allows users to convert speech into text and automatically paste it into any application using a global hotkey.

---

## 🚀 Features

- 🎤 Hold-to-record voice input (Ctrl + Space)
- 🧠 Speech-to-text using Deepgram API
- 📋 Automatic text pasting into any application
- 🖥️ Simple UI with status display
- 💰 Deepgram balance display
- 🤖 Groq balance display (simulated)

---

## 🛠️ Tech Stack

- Python
- Deepgram API (Speech-to-Text)
- Tkinter (UI)
- sounddevice (Audio capture)
- keyboard (Hotkey detection)
- pyperclip (Clipboard control)

---

## ⚙️ Setup Instructions

### 1. Clone the repository

git clone https://github.com/GugulothNandi/vocalflow-windows-clone.git

cd vocalflow-windows-clone


### 2. Install dependencies

pip install -r requirements.txt


### 3. Add API Keys
Edit:

config/config.py


Add:

DEEPGRAM_API_KEY = "your_key_here"
GROQ_API_KEY = "your_key_here"


---

## ▶️ Run the Application


python main.py


---

## 🧪 How to Use

1. Open any text editor (Notepad, Word, etc.)
2. Press **Ctrl + Space**
3. Speak clearly
4. Text will automatically appear

---

## 🔐 Security Note

API keys included in this project are temporary and used only for assignment purposes. They will be revoked after evaluation.

---

## 📂 Project Structure


vocalflow-windows/
├── main.py
├── config/
├── services/
├── utils/
├── ui/
├── README.md
└── requirements.txt


---

## 🙌 Acknowledgment

Inspired by the original VocalFlow macOS application.

---

## 📧 Author

**Guguloth Nandi**  
B.Tech, IIT Kharagpur
