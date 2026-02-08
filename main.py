import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
import threading
import time

# ---------- Voice Engine ----------
engine = pyttsx3.init()
engine.setProperty("rate", 180)

def speak(text):
    print("Jarvis:", text)
    engine.say(text)
    engine.runAndWait()

# ---------- Listening ----------
def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        r.adjust_for_ambient_noise(source)
        print("Listening...")
        audio = r.listen(source)

    try:
        command = r.recognize_google(audio).lower()
        print("You:", command)
        return command
    except:
        return ""

# ---------- Command System ----------
def handle_command(command):
    if "time" in command:
        speak(datetime.datetime.now().strftime("The time is %H:%M"))

    elif "date" in command:
        speak(datetime.datetime.now().strftime("Today is %B %d"))

    elif "open youtube" in command:
        speak("Opening YouTube")
        webbrowser.open("https://youtube.com")

    elif "search" in command:
        query = command.replace("search", "").strip()
        speak("Searching")
        webbrowser.open(f"https://www.google.com/search?q={query}")

    elif "hello" in command:
        speak("Hello. Systems are running normally.")

    elif "stop" in command or "shutdown" in command:
        speak("Shutting down.")
        return False

    else:
        speak("Command not recognized.")

    return True

# ---------- Assistant Loop ----------
def assistant_loop():
    speak("Jarvis online.")
    running = True

    while running:
        cmd = listen()
        if cmd:
            running = handle_command(cmd)

# ---------- Background Status Thread ----------
def system_status():
    while True:
        print("[System] Assistant running...")
        time.sleep(15)

# ---------- Start ----------
status_thread = threading.Thread(target=system_status, daemon=True)
status_thread.start()

assistant_loop()
