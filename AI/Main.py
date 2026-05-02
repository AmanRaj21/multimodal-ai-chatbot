# Main.py
# Billie Final Main (Image Priority Fixed)

import os
import time
from threading import Thread

# -----------------------------
# IMPORT YOUR CURRENT FILES
# -----------------------------
from Frontend.GUI import GraphicalUserInterface
from Backend.TexttoSpeech import TextToSpeech as Speak
from Backend.Chatbot import ChatBot
from Backend.Model import FirstLayerDMM
from Backend.ImageGeneration import GenerateImage

# -----------------------------
# PATHS
# -----------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FRONT_DIR = os.path.join(BASE_DIR, "Frontend", "Files")
os.makedirs(FRONT_DIR, exist_ok=True)


# -----------------------------
# FILE HELPERS
# -----------------------------
def fpath(name):
    return os.path.join(FRONT_DIR, name)


def read_file(name):
    path = fpath(name)

    if not os.path.exists(path):
        with open(path, "w", encoding="utf-8") as f:
            f.write("")

    with open(path, "r", encoding="utf-8") as f:
        return f.read().strip()


def write_file(name, text):
    with open(fpath(name), "w", encoding="utf-8") as f:
        f.write(str(text))


# -----------------------------
# RESPONSE SYSTEM
# -----------------------------
def Reply(text):
    text = str(text).strip()

    if not text:
        return

    write_file("Responses.data", text)
    write_file("Status.data", "Speaking...")

    try:
        Speak(text)
    except Exception as e:
        print("Voice Error:", e)

    write_file("Status.data", "Ready")


# -----------------------------
# IMAGE MEMORY
# -----------------------------
pending = None
stored_prompt = ""


# -----------------------------
# ASK FOLLOW UPS
# -----------------------------
def ask_book():
    global pending
    pending = "book"

    Reply("""Genre?
1. Horror
2. Romance
3. Fantasy
4. Business
5. Other""")


def ask_thumbnail():
    global pending
    pending = "thumbnail"

    Reply("""Topic?
1. Gaming
2. Finance
3. Tech
4. Motivation
5. Other""")


# -----------------------------
# STYLE PARSER
# -----------------------------
def parse_style(ans):
    a = ans.lower().strip()

    if a in ["1", "horror", "gaming"]:
        return "horror"

    if a in ["2", "romance", "finance"]:
        return "romance"

    if a in ["3", "fantasy", "tech"]:
        return "fantasy"

    if a in ["4", "business", "motivation"]:
        return "business"

    return "creative"


# -----------------------------
# IMAGE PURPOSE
# -----------------------------
def detect_purpose(text):
    q = text.lower()

    if "book" in q or "cover" in q:
        return "book"

    if "thumbnail" in q or "youtube" in q:
        return "thumbnail"

    if "poster" in q:
        return "poster"

    if "logo" in q:
        return "logo"

    return "general"


# -----------------------------
# CREATE IMAGE
# -----------------------------
def MakeImages(prompt, purpose="general", style="creative"):

    write_file("Status.data", "Generating Images...")

    try:
        result = GenerateImage(
            prompt,
            purpose=purpose,
            style=style
        )

        Reply(result)

    except Exception as e:
        print("Image Error:", e)
        Reply("Image generation failed.")

    write_file("Status.data", "Ready")


# -----------------------------
# TASK ROUTER
# -----------------------------
def ProcessTask(task, original_query):
    global pending
    global stored_prompt

    task = task.lower().strip()

    # IMAGE
    if task.startswith("generate image"):

        stored_prompt = original_query
        purpose = detect_purpose(original_query)

        if purpose == "book":
            ask_book()
            return

        elif purpose == "thumbnail":
            ask_thumbnail()
            return

        else:
            MakeImages(original_query, purpose, "creative")
            return

    # OPEN
    elif task.startswith("open"):
        Reply("Opening now.")
        return

    # CLOSE
    elif task.startswith("close"):
        Reply("Closing now.")
        return

    # PLAY
    elif task.startswith("play"):
        Reply("Playing now.")
        return

    # REALTIME
    elif task.startswith("realtime"):
        Reply("Checking latest info.")
        return

    # CONTENT
    elif task.startswith("content"):
        Reply("Creating that for you.")
        return

    # GENERAL CHAT
    else:
        try:
            answer = ChatBot(original_query)
            Reply(answer)
        except:
            Reply("I'm here, Master.")


# -----------------------------
# MAIN LOOP
# -----------------------------
def BillieLoop():
    global pending
    global stored_prompt

    Reply("Systems online.")

    old_query = ""

    while True:
        try:
            query = read_file("Query.data")

            if query and query != old_query:

                old_query = query
                low = query.lower()

                # -----------------------------
                # ANSWER IMAGE FOLLOWUP
                # -----------------------------
                if pending:
                    style = parse_style(query)
                    purpose = pending
                    pending = None

                    MakeImages(
                        stored_prompt,
                        purpose,
                        style
                    )
                    continue

                # -----------------------------
                # DIRECT IMAGE PRIORITY
                # -----------------------------
                if any(x in low for x in [
                    "image",
                    "photo",
                    "picture",
                    "wallpaper",
                    "thumbnail",
                    "poster",
                    "logo",
                    "cover",
                    "generate"
                ]):
                    ProcessTask("generate image " + query, query)
                    continue

                # -----------------------------
                # NORMAL MODEL ROUTING
                # -----------------------------
                tasks = FirstLayerDMM(query)

                if isinstance(tasks, list):
                    for task in tasks:
                        ProcessTask(task, query)
                else:
                    ProcessTask(str(tasks), query)

            time.sleep(0.5)

        except Exception as e:
            print("Main Error:", e)
            time.sleep(1)


# -----------------------------
# START SYSTEM
# -----------------------------
if __name__ == "__main__":

    gui_thread = Thread(
        target=GraphicalUserInterface,
        daemon=True
    )
    gui_thread.start()

    BillieLoop()