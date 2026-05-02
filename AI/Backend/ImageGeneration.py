# Backend/ImageGeneration.py
# Billie Creative Director Mode - Pollinations AI

import os
import requests
import random
import urllib.parse

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "Data", "Images")
os.makedirs(DATA_DIR, exist_ok=True)


def random_phrase():
    lines = [
        "Your creations are ready ✨",
        "Fresh visuals prepared.",
        "Your concept set is complete.",
        "New designs are waiting for you.",
        "The gallery is ready, Master."
    ]
    return random.choice(lines)


def build_prompt(user_prompt, purpose="", style="", detail=""):

    extra = ""

    if purpose == "book":
        extra += "vertical premium book cover, title space, dramatic composition, "

    elif purpose == "thumbnail":
        extra += "youtube thumbnail, bold subject, clickable, cinematic, 16:9, "

    elif purpose == "poster":
        extra += "epic poster, premium ad design, dramatic lighting, "

    elif purpose == "logo":
        extra += "clean logo concept, branding, minimal, premium, "

    if style == "horror":
        extra += "dark horror atmosphere, fog, cinematic terror, "

    elif style == "romance":
        extra += "romantic elegant atmosphere, warm cinematic lighting, "

    elif style == "fantasy":
        extra += "fantasy magical world, cinematic masterpiece, "

    elif style == "business":
        extra += "professional modern premium corporate style, "

    return f"{user_prompt}, {extra} ultra detailed, realistic cinematic, masterpiece, 8k"


def GenerateImage(user_prompt, purpose="", style="", detail=""):

    final_prompt = build_prompt(user_prompt, purpose, style, detail)

    for i in range(1, 5):

        seed = random.randint(1, 999999)

        url_prompt = urllib.parse.quote(final_prompt)

        url = (
            f"https://image.pollinations.ai/prompt/"
            f"{url_prompt}?width=1024&height=1024&seed={seed}&nologo=true"
        )

        try:
            response = requests.get(url, timeout=120)

            if response.status_code == 200:

                path = os.path.join(
                    DATA_DIR,
                    f"generated{i}.png"
                )

                with open(path, "wb") as f:
                    f.write(response.content)

        except:
            pass

    return random_phrase()