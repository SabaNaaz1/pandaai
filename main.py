import speech_recognition as sr
import os
import webbrowser
from openai import OpenAI
import datetime
import random
import numpy as np
import win32com.client

MY_REAL_API_KEY = "your-actual-openai-api-key-here"
speaker = win32com.client.Dispatch("SAPI.SpVoice")

client = OpenAI(api_key=MY_REAL_API_KEY)

chatStr = ""


def say(text):
    print(f"Panda: {text}")
    speaker.Speak(text)


def chat(query):
    global chatStr
    chatStr += f"User: {query}\n Panda: "

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": chatStr}],
            temperature=0.7,
            max_tokens=256
        )
        reply = response.choices[0].message.content.strip()
        say(reply)
        chatStr += f"{reply}\n"
        return reply
    except Exception as e:
        print(f"OpenAI Chat Error: {e}")
        say("I am having trouble connecting to my brain right now.")
        return ""


def ai(prompt):
    text = f"OpenAI response for Prompt: {prompt} \n *************************\n\n"
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7,
            max_tokens=256
        )
        reply = response.choices[0].message.content.strip()
        text += reply

        if not os.path.exists("Openai"):
            os.mkdir("Openai")

        safe_filename = "".join(x for x in prompt if x.isalnum() or x in "._- ").strip()[:50]
        if not safe_filename:
            safe_filename = f"prompt_{random.randint(1, 10000)}"

        with open(f"Openai/{safe_filename}.txt", "w", encoding="utf-8") as f:
            f.write(text)
        say("I have saved the AI generation to your files, sir.")
    except Exception as e:
        print(f"OpenAI AI Error: {e}")
        say("Failed to generate AI response.")


def takeCommand():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        r.adjust_for_ambient_noise(source, duration=0.5)
        r.pause_threshold = 1.0

        try:
            print("\nListening...")
            audio = r.listen(source)
            print("Recognizing...")
            query = r.recognize_google(audio, language="en-in")
            print(f"User said: {query}")
            return query
        except sr.UnknownValueError:
            return "None"
        except Exception as e:
            return "None"


if __name__ == '__main__':
    print('Welcome to Panda A.I')
    say("Welcome to Panda A.I")

    while True:
        query = takeCommand()

        if query == "None" or query.strip() == "":
            continue


        sites = [["youtube", "https://www.youtube.com"], ["wikipedia", "https://www.wikipedia.com"],
                 ["google", "https://www.google.com"], ]
        open_site_triggered = False
        for site in sites:
            if f"open {site[0]}" in query.lower():
                say(f"Opening {site[0]} sir...")
                webbrowser.open(site[1])
                open_site_triggered = True
                break

        if open_site_triggered:
            continue

        # Feature commands
        if "open music" in query.lower():
            say("Playing music sir...")
            webbrowser.open("https://www.youtube.com/watch?v=dQw4w9WgXcQ")

        elif "the time" in query.lower():
            hour = datetime.datetime.now().strftime("%H")
            minute = datetime.datetime.now().strftime("%M")
            say(f"Sir, the time is {hour} hours and {minute} minutes")

        elif "open notepad" in query.lower():
            os.system("notepad")

        elif "using artificial intelligence" in query.lower():
            ai(prompt=query)

        elif "panda quit" in query.lower():  # Changed Jarvis Quit -> Panda Quit
            say("Goodbye, sir.")
            exit()

        elif "reset chat" in query.lower():
            chatStr = ""
            say("Chat history has been reset.")

        else:
            print("Chatting...")
            chat(query)
