import os
import speech_recognition as sr
from gtts import gTTS
from tempfile import gettempdir
from .config import SPEECH_LANG, TTS_LANG, TTS_SPEED

def recognize_speech():
    recognizer = sr.Recognizer()
    mic = sr.Microphone()
    with mic as source:
        print("🎙️ กำลังฟัง . . .")
        recognizer.adjust_for_ambient_noise(source, duration=0.3)
        audio = recognizer.listen(source)
    try:
        text = recognizer.recognize_google(audio, language=SPEECH_LANG)
        print(f"🗣️ : {text}")
        return text
    except sr.UnknownValueError:
        print("❌ ไม่ได้ยินเสียง ลองพูดใหม่อีกครั้ง...")
        return None
    except sr.RequestError as e:
        print(f"⚠️ ปัญหาเชื่อมต่อ Speech-to-Text: {e}")
        return None

def text_to_speech(text: str, filename: str = "output.mp3", speed: float = None):
    if speed is None:
        speed = TTS_SPEED
    filepath = os.path.join(gettempdir(), filename)
    tts = gTTS(text=text, lang=TTS_LANG)
    tts.save(filepath)
    # Uses ffplay for simple playback; ensure ffmpeg is installed
    os.system(f'ffplay -nodisp -autoexit -loglevel quiet -af "atempo={speed}" "{filepath}"')
