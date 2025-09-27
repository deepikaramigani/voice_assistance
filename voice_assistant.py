import speech_recognition as sr
import pyttsx3
import datetime
import os
import time
import random
import sys
import webbrowser
import pygame

def init_tts(prefer_female=True,rate=150):
    engine = pyttsx3.init()
    voices = engine.getProperty('voices')
    voice_index = 1 if prefer_female and len(voices) > 1 else 0
    try:
        engine.setProperty('voice', voices[voice_index].id)
    except Exception:
        engine.setProperty('voice', voices[0].id)
    engine.setProperty('rate', rate)
    return engine
engine = init_tts()

def speak(text):
    print(f"Assistant: {text}")
    engine.say(text)
    engine.runAndWait()

#Greeting
def greet_user():
    hour = datetime.datetime.now().hour
    if 0 <= hour < 12:
        speak("Good Morning!")
    elif 12 <= hour < 18:
        speak("Good Afternoon!")
    else:
        speak("Good Evening!")
    speak("I am your voice assistant. How can I help you today?")
def take_command(timeout=10, phrase_time_limit=10):
    import speech_recognition as sr
    r = sr.Recognizer()
    mic_available = True
    try:
        with sr.Microphone() as source:
            print("Please wait. Calibrating microphone...")
            r.adjust_for_ambient_noise(source, duration=3)
            print("Microphone calibrated")
            speak("Listening...")
            try:
                audio = r.listen(source, timeout=timeout, phrase_time_limit=phrase_time_limit)
            except sr.WaitTimeoutError:
                speak("Listening timed out. Please try speaking again.")
                return None
    except sr.RequestError:
        speak("Sorry, I am having trouble connecting to the microphone service.")
        mic_available = False
    if not mic_available:
        typed = input("Type your command: ")
        return typed.lower()
    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language='en-in')
        print(f"You said: {query}")
        return query.lower()
    except sr.UnknownValueError:
        speak("Sorry, I did not catch that. Could you please repeat?")
        return None
    except sr.RequestError as e:
        speak("Sorry, I am having trouble connecting to the recognition service.", str(e))
        return None
    except Exception as e:
        speak("An error occurred while processing your request.", str(e))
        return None
def main():
    speak("Initializing voice assistant...")
    time.sleep(0.5)
    greet_user()
    music_dir = "C:\\Music"
    jokes = [
        "Why don't scientists trust atoms? Because they make up everything!",
        "Why did the scarecrow win an award? Because he was outstanding in his field!",
        "Why don't skeletons fight each other? They don't have the guts.",
        "What do you call fake spaghetti? An impasta!",
        "Why did the bicycle fall over? Because it was two-tired!"
    ] 
    # List of OG movie songs
    og_songs = [
        "songs/OG-HUNGRY CHEETAH TELUGU LYRICS(THEY CALL HIM OG) 4K EDIT #pawankalyan #theycallhimog #hungryche.mp3",
        "songs/Guns N Roses - #TheyCallHimOG  Pawan Kalyan  Emraan Hashmi  Sujeeth  Thaman S  DVV Danayya.mp3",
        "songs/They Call Him OG - Firestorm Lyric Video  Pawan Kalyan  Sujeeth  Thaman S  DVV Danayya.mp3",
        "songs/Trance of OMI - #TheyCallHimOG  Pawan Kalyan  Emraan Hashmi  Sujeeth  Thaman S  DVV Danayya.mp3",
        "songs/WASHI YO WASHI - They Call Him OG  Pawan Kalyan  Emraan Hashmi  Sujeeth  Thaman S  Dvv Danayya.mp3"
    ]

    # List of Gang Leader movie songs
    gang_leader_songs = [
        "songs/Gang Leader - Hoyna Hoyna Video Telugu  Nani  Anirudh  Vikram K Kumar.mp3",
        "songs/Gang Leader - Ninnu Chuse Anandamlo Video Telugu  Nani  Anirudh.mp3",
        "songs/Gang Leader - Ra Ra Video Telugu  Nani  Anirudh  Vikram K Kumar.mp3"
    ]

    # Example: Combine all songs if needed
    all_songs = og_songs + gang_leader_songs
    music_dir = "songs"  # Set to the songs folder

    # Initialize pygame mixer once
    pygame.mixer.init()

    while True:
        query = take_command()
        if query is None:
            continue
        if 'time' in query:
            strTime = datetime.datetime.now().strftime("%H:%M:%S")
            speak(f"The time is {strTime}")
        elif 'open youtube' in query:
            speak("Opening YouTube")
            webbrowser.open("https://www.youtube.com")
        elif 'open google' in query:
            speak("Opening Google")
            webbrowser.open("https://www.google.com")
        elif 'open stack overflow' in query:
            speak("Opening Stack Overflow")
            webbrowser.open("https://stackoverflow.com")
        elif query.startswith('search for'):
            search_term = query.replace('search for', '').strip()
            if search_term:
                speak(f"Searching for {search_term}")
                webbrowser.open(f"https://www.google.com/search?q={search_term}")
            else:
                speak("Please specify what you want to search for.")
        elif 'play music' in query:
            speak("Playing music")
            try:
                songs = [f for f in os.listdir(music_dir) if f.endswith(('.mp3', '.wav'))]
                if songs:
                    song = random.choice(songs)
                    song_path = os.path.join(music_dir, song)
                    pygame.mixer.music.load(song_path)
                    pygame.mixer.music.play()
                    speak(f"Now playing: {song}")
                    print(f"Playing: {song_path}")
                    # Wait for the music to finish
                    while pygame.mixer.music.get_busy():
                        time.sleep(1)
                else:
                    speak("No music files found in the directory.")
            except Exception as e:
                speak("Sorry, I couldn't play music right now.", str(e))
        elif 'tell me a joke' in query:
            joke = random.choice(jokes)
            speak(joke)
        else:
            speak("I am sorry, I don't have a response for that.")
        if 'exit' in query or 'quit' in query or 'stop' in query:
            speak("Goodbye! Have a great day.")
            sys.exit()
if __name__ == "__main__":
    try:
       main()
    except KeyboardInterrupt:
         speak("Voice assistant terminated. Goodbye!")
         sys.exit(0)