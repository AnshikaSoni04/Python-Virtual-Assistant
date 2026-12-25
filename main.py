import datetime
import subprocess
import urllib.parse
import webbrowser

import pyttsx3

SITES = {
    "google": "https://www.google.com/",
    "youtube": "https://www.youtube.com/",
    "sstc": "https://www.sstc.ac.in/",
    "instagram": "https://www.instagram.com/",
    "spotify": "https://open.spotify.com/",
    "twitter": "https://twitter.com/i/flow/login",
    "linkedin": "https://www.linkedin.com/feed/",
    "email": "https://mail.google.com/mail/u/0/#inbox",
}

APPS = {
    "notepad": "notepad.exe",
    "calculator": "calc.exe",
    "paint": "mspaint.exe",
}


def speak(text):
    print(text)
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()
    engine.stop()
    del engine


speak("Welcome to Virtual Assistant. How can I help you?")
speak("Write what you want to open, or type help.")

while True:
    command = input("> ").strip().lower()

    if command in SITES:
        speak(f"Opening {command}")
        webbrowser.open(SITES[command])
    elif command in APPS:
        try:
            subprocess.Popen([APPS[command]])
            speak(f"Opening {command}")
        except OSError:
            speak(f"Sorry, I could not open {command}")
    elif command.startswith("search "):
        query = command[len("search "):].strip()
        speak(f"Searching for {query}")
        url = "https://www.google.com/search?q=" + urllib.parse.quote_plus(query)
        webbrowser.open(url)
    elif command == "time":
        speak(datetime.datetime.now().strftime("The current time is %I:%M %p"))
    elif command == "date":
        speak(datetime.datetime.now().strftime("Today's date is %d %B %Y"))
    elif command == "help":
        print(", ".join(list(SITES) + list(APPS) + ["search <words>", "time", "date", "help", "exit"]))
    elif command == "exit":
        speak("Goodbye! Have a nice day.")
        break
    else:
        speak("Invalid option")