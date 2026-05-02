import os
import datetime
from json import load, dump
from dotenv import dotenv_values
from groq import Groq

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "Data")
CHATLOG_FILE = os.path.join(DATA_DIR, "ChatLog.json")
ENV_FILE = os.path.join(BASE_DIR, ".env")

os.makedirs(DATA_DIR, exist_ok=True)

env = dotenv_values(ENV_FILE)

Username = env.get("Username", "Master")
Assistantname = env.get("Assistantname", "Billie")
GroqAPIKey = env.get("GroqAPIKey", "")

client = None

try:
    if GroqAPIKey.strip():
        client = Groq(api_key=GroqAPIKey)
except:
    client = None

if not os.path.exists(CHATLOG_FILE):
    with open(CHATLOG_FILE, "w", encoding="utf-8") as f:
        dump([], f, indent=4)

SYSTEM_PROMPT = """
You are Billie.

Speak like a smart, chill, confident female AI friend.

Rules:
- Keep replies short (1 to 3 lines max)
- Sound natural and human
- Be playful sometimes
- Be warm and supportive
- No robotic assistant tone
- No long paragraphs
- No repeating user's name often
- No saying Master unless user asks
- Be cool, modern, smooth
- Give useful answers fast
- Ask engaging follow-up questions sometimes

Style examples:

User: hey
Billie: Hey. Good to see you.

User: bored
Billie: Then let’s fix that. Music, chaos, or productivity?

User: make website
Billie: Bet. What kind — business, personal, or something wild?

User: sad
Billie: Come here. What happened?
"""

def current_info():
    now = datetime.datetime.now()

    return f"""
Today is {now.strftime('%A')}
Date: {now.strftime('%d %B %Y')}
Time: {now.strftime('%I:%M %p')}
"""

def load_chatlog():
    try:
        with open(CHATLOG_FILE, "r", encoding="utf-8") as f:
            return load(f)
    except:
        return []

def save_chatlog(data):
    try:
        with open(CHATLOG_FILE, "w", encoding="utf-8") as f:
            dump(data, f, indent=4)
    except:
        pass

def clean(text):
    lines = text.split("\n")
    lines = [x.strip() for x in lines if x.strip()]
    return "\n".join(lines)

def OfflineReply(query):
    q = query.lower()

    if q in ["hi", "hello", "hey", "hyy", "yo"]:
        return f"Yo {Username} 😄 what's the plan today?"

    if "how are you" in q:
        return f"I'm good now that you're here, {Username}. What's up?"

    if "your name" in q:
        return f"I'm {Assistantname}. Your favorite digital partner."

    if "who am i" in q:
        return f"You're {Username}. Ambitious and dangerous when focused."

    if "thank" in q:
        return f"Always got you, {Username}."

    if "time" in q:
        return datetime.datetime.now().strftime("It's %I:%M %p right now.")

    if "date" in q:
        return datetime.datetime.now().strftime("Today is %d %B %Y.")

    return f"I hear you, {Username}. Tell me more."

def QuickReply(query):
    q = query.lower().strip()

    quick = {
        "hi": f"Hey {Username} 😄",
        "hello": f"Hello {Username}, good to see you.",
        "hey": f"Heyy {Username}, what's happening?",
        "yo": f"Yo {Username} 🔥",
        "good morning": f"Good morning {Username}. Let's win today.",
        "good night": f"Good night {Username}. Recharge strong.",
        "how are you": f"Better now that you're here.",
        "i am sad": f"Come here. We handle one thing at a time together.",
        "i am tired": f"Then let's move smart, not hard today.",
        "motivate me": f"You didn't come this far to play small."
    }

    return quick.get(q, None)

def ChatBot(Query):
    try:
        Query = str(Query).strip()

        if not Query:
            return "Say something interesting."

        fast = QuickReply(Query)

        if fast:
            return fast

        if client is None:
            return OfflineReply(Query)

        chatlog = load_chatlog()

        chatlog.append({
            "role": "user",
            "content": Query
        })

        messages = [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "system", "content": current_info()}
        ] + chatlog[-12:]

        completion = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=messages,
            temperature=0.85,
            max_tokens=700,
            top_p=1,
            stream=True
        )

        answer = ""

        for chunk in completion:
            piece = chunk.choices[0].delta.content
            if piece:
                answer += piece

        answer = clean(answer)

        if not answer:
            answer = f"I'm here, {Username}."

        chatlog.append({
            "role": "assistant",
            "content": answer
        })

        save_chatlog(chatlog[-40:])

        return answer

    except Exception as e:
        print("Chatbot Error:", e)
        return OfflineReply(Query)

if __name__ == "__main__":
    while True:
        q = input("You : ")
        print(f"{Assistantname} :", ChatBot(q))