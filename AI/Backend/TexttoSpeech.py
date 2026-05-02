import os
import asyncio
import pygame
import edge_tts
from dotenv import dotenv_values

env = dotenv_values(".env")

VOICE_PROVIDER = env.get("VOICE_PROVIDER", "Edge")
AssistantVoice = env.get("AssistantVoice", "en-US-AriaNeural")

os.makedirs("Data", exist_ok=True)
AUDIO_FILE = "Data/speech.mp3"


async def edge_voice(text):
    communicate = edge_tts.Communicate(
        text=text,
        voice=AssistantVoice
    )
    await communicate.save(AUDIO_FILE)


def play_audio():
    pygame.mixer.init()
    pygame.mixer.music.load(AUDIO_FILE)
    pygame.mixer.music.play()

    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)

    pygame.mixer.quit()


def TextToSpeech(text):
    try:
        text = str(text).strip()

        if not text:
            return

        # Always use Edge for now
        asyncio.run(edge_voice(text))
        play_audio()

    except Exception as e:
        print("Voice Error:", e)