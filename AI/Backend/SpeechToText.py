import speech_recognition as sr
import os
from dotenv import dotenv_values

env = dotenv_values(".env")
InputLanguage = env.get("InputLanguage", "en-US")

def SpeechRecognition():
    r = sr.Recognizer()

    try:
        mic = sr.Microphone()

        with mic as source:
            print("Using mic...")
            r.adjust_for_ambient_noise(source, duration=1)

            r.energy_threshold = 200
            r.pause_threshold = 1.2
            r.dynamic_energy_threshold = True

            audio = r.listen(
                source,
                timeout=10,
                phrase_time_limit=8
            )

        text = r.recognize_google(
            audio,
            language=InputLanguage
        )

        print("HEARD:", text)

        return text.strip()

    except Exception as e:
        print("Speech Error:", e)
        return ""