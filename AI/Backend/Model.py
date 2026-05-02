# Backend/Model.py
# Billie Safe Fallback Decision Model
# Works with or without Cohere API key

import os
import cohere
from dotenv import dotenv_values

env = dotenv_values(".env")

CohereAPIKey = env.get("CohereAPIKey", "").strip()

co = None

# -----------------------------------
# TRY COHERE
# -----------------------------------
if CohereAPIKey:
    try:
        co = cohere.Client(api_key=CohereAPIKey)
    except:
        co = None


# -----------------------------------
# LOCAL FALLBACK ROUTER
# -----------------------------------
def LocalDecision(Query):

    q = Query.lower().strip()

    # IMAGE
    if any(x in q for x in [
        "make image",
        "create image",
        "generate image",
        "thumbnail",
        "poster",
        "logo",
        "wallpaper",
        "book cover",
        "cover"
    ]):
        return [f"generate image {Query}"]

    # OPEN
    if q.startswith("open "):
        return [Query]

    # CLOSE
    if q.startswith("close "):
        return [Query]

    # PLAY
    if q.startswith("play "):
        return [Query]

    # CONTENT
    if any(x in q for x in [
        "write",
        "create article",
        "make code",
        "email",
        "blog"
    ]):
        return [f"content {Query}"]

    # REALTIME
    if any(x in q for x in [
        "news",
        "today",
        "weather",
        "price",
        "score",
        "latest"
    ]):
        return [f"realtime {Query}"]

    # DEFAULT CHAT
    return [f"general {Query}"]


# -----------------------------------
# MAIN DECISION FUNCTION
# -----------------------------------
def FirstLayerDMM(Query):

    Query = str(Query).strip()

    if not Query:
        return ["general hello"]

    # -----------------------------
    # USE COHERE IF AVAILABLE
    # -----------------------------
    if co:

        try:
            prompt = f"""
You are a command classifier AI.

User Query: {Query}

Reply ONLY with one of these formats:

open <app/site>
close <app>
play <song/video>
generate image <prompt>
content <request>
realtime <question>
general <chat>

No explanation.
"""

            response = co.chat(
                model="command-r-plus",
                message=prompt
            )

            text = response.text.strip()

            if text:
                return [text]

        except:
            pass

    # -----------------------------
    # FALLBACK LOCAL LOGIC
    # -----------------------------
    return LocalDecision(Query)