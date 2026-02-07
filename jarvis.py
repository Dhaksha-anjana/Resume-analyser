import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
import cv2
import numpy as np
import time
import os
# ---------------- SPEAK FUNCTION (FIXED) ----------------
def speak(text):
    engine = pyttsx3.init(driverName='sapi5')
    engine.setProperty('rate', 170)
    engine.setProperty('volume', 1.0)
    engine.say(text)
    engine.runAndWait()
    engine.stop()

# ---------------- SPEECH RECOGNIZER ----------------
r = sr.Recognizer()
r.pause_threshold = 0.8
r.energy_threshold = 300

with sr.Microphone() as source:
    print("Calibrating microphone...")
    r.adjust_for_ambient_noise(source, duration=1)

def take_command():
    with sr.Microphone() as source:
        print("Listening...")
        try:
            audio = r.listen(source, timeout=5, phrase_time_limit=6)
        except sr.WaitTimeoutError:
            return ""

    try:
        command = r.recognize_google(audio)
        print("You said:", command)
        return command.lower()
    except:
        return ""

# ---------------- JARVIS UI ----------------
def jarvis_ui(text="JARVIS ONLINE"):
    img = np.zeros((500, 800, 3), np.uint8)
    cv2.putText(img, text, (50, 250),
                cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 255, 0), 3)
    cv2.imshow("JARVIS", img)
    cv2.waitKey(1)

# ---------------- START JARVIS ----------------
speak("Jarvis Activated.Hi Dhaksha  How can I help you?")
jarvis_ui("JARVIS ACTIVATED")

while True:
    command = take_command()

    if "time" in command:
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        speak("Current time is " + current_time)
        jarvis_ui("TIME: " + current_time)

    elif "open youtube" in command:
        speak("Opening YouTube")
        webbrowser.open("https://youtube.com")
        jarvis_ui("OPENING YOUTUBE")

    elif "open google" in command:
        speak("Opening Google")
        webbrowser.open("https://google.com")
        jarvis_ui("OPENING GOOGLE")

    elif "play music" in command:
        speak("Playing music")
        webbrowser.open("https://open.spotify.com")
        jarvis_ui("PLAYING MUSIC")

    elif "who are you" in command:
        speak("I am Jarvis, your AI assistant")
        jarvis_ui("I AM JARVIS")

    elif "open gmail" in command:
        speak("Opening Gmail")
        webbrowser.open("https://mail.google.com")
        jarvis_ui("OPENING GMAIL")
    elif "open github" in command:
        speak("Opening GitHub")
        webbrowser.open("https://github.com")
        jarvis_ui("OPENING GITHUB")
    elif "open find" in command:
        speak("What should I search?")
        query = take_command()
        webbrowser.open(f"https://www.google.com/search?q={query}")
        jarvis_ui("SEARCHING: " + query)

    elif "open notepad" in command:
        speak("Opening Notepad")
        os.system("notepad")
        jarvis_ui("OPENING NOTEPAD")

    elif "open calculator" in command:
        speak("Opening Calculator")
        os.system("calc")
        jarvis_ui("OPENING CALCULATOR")


    elif "bye" in command or "exit" in command:
        speak("Goodbye boss")
        jarvis_ui("SYSTEM SHUTDOWN")
        break

    elif command != "":
        speak("Sorry, I didn't understand")
        jarvis_ui("UNKNOWN COMMAND")

cv2.destroyAllWindows()
