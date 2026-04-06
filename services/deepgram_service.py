import requests
from config.config import DEEPGRAM_API_KEY

# 🎤 Transcription Function
def transcribe(audio_bytes):
    url = "https://api.deepgram.com/v1/listen?model=nova-2&smart_format=true"

    headers = {
        "Authorization": f"Token {DEEPGRAM_API_KEY}",
        "Content-Type": "audio/wav"
    }

    try:
        response = requests.post(url, headers=headers, data=audio_bytes)

        # 🔍 DEBUG OUTPUT (VERY IMPORTANT)
        print("STATUS:", response.status_code)
        print("RESPONSE:", response.text)

        if response.status_code != 200:
            return ""

        result = response.json()

        try:
            text = result["results"]["channels"][0]["alternatives"][0]["transcript"]
            return text
        except Exception as e:
            print("❌ Parsing Error:", e)
            return ""

    except Exception as e:
        print("❌ Request Error:", e)
        return ""


# 💰 Deepgram Balance Function
def get_balance():
    url = "https://api.deepgram.com/v1/projects"

    headers = {
        "Authorization": f"Token {DEEPGRAM_API_KEY}"
    }

    try:
        response = requests.get(url, headers=headers)

        # Debug print
        print("Balance Response:", response.text)

        if response.status_code != 200:
            return "Error fetching balance"

        data = response.json()

        # 👉 Simple display (you can improve later)
        return "Fetched"

    except Exception as e:
        print("❌ Balance Error:", e)
        return "Error"