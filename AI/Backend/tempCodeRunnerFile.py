import pygame
import random
import asyncio
import edge_tts
import os
from dotenv import dotenv_values




env_vars = dotenv_values(".env")


AssistantVoice = env_vars.get(
    "AssistantVoice",
    "en-US-JennyNeural"
)




os.makedirs("Data", exist_ok=True)

AUDIO_FILE = r"Data\speech.mp3"





async def TextToAudioFile(text):

    if os.path.exists(AUDIO_FILE):
        try:
            os.remove(AUDIO_FILE)
        except:
            pass

    communicate = edge_tts.Communicate(
        text=text,
        voice=AssistantVoice,
        pitch="+0Hz",
        rate="+8%"
    )

    await communicate.save(AUDIO_FILE)





def TTS(Text, func=lambda r=None: True):

    try:
        asyncio.run(TextToAudioFile(Text))

        pygame.mixer.init()
        pygame.mixer.music.load(AUDIO_FILE)
        pygame.mixer.music.set_volume(1.0)
        pygame.mixer.music.play()

        while pygame.mixer.music.get_busy():

            if func() == False:
                break

            pygame.time.Clock().tick(10)

        return True

    except Exception as e:
        print("TTS Error:", e)
        return False

    finally:
        try:
            func(False)
            pygame.mixer.music.stop()
            pygame.mixer.quit()
        except:
            pass





def TextToSpeech(Text, func=lambda r=None: True):

    Text = str(Text).strip()

    if not Text:
        return

    responses = [
        "The rest of the answer is on the chat screen, sir.",
        "Please check the chat screen for more details.",
        "The remaining information is visible on the screen.",
        "You can read the rest on the chat screen, sir.",
        "More details are available on the display."
    ]

    Data = Text.split(".")

    
    if len(Data) > 4 and len(Text) > 250:

        short_text = ". ".join(Data[:2]).strip() + ". "
        short_text += random.choice(responses)

        TTS(short_text, func)

    else:
        TTS(Text, func)





if __name__ == "__main__":

    while True:
        text = input("Enter text: ")
        TextToSpeech(text)