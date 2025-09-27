import speech_recognition as sr

r = sr.Recognizer()
try:
    with sr.Microphone() as source:
        print("Please wait. Calibrating microphone...")
        r.adjust_for_ambient_noise(source, duration=5)
        print("Microphone calibrated")
        print("Say something!")
        audio = r.listen(source)
    print("Got it! Now to recognize it...")
    print("You said: " + r.recognize_google(audio))
except Exception as e:
    print("Mic err"+str(e))