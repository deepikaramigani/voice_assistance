# Jarvis AI Voice Assistant

This is a Python-based voice assistant that can recognize your speech, respond with text-to-speech, play music, tell jokes, and perform web searches.

## Features
- Voice recognition using `speech_recognition`
- Text-to-speech using `pyttsx3`
- Play music from a local `songs` folder using `pygame`
- Tell jokes
- Open websites (YouTube, Google, Stack Overflow)
- Search Google

## How to Use
1. **Install dependencies:**
   - Install Python 3.8+
   - Install required packages:
     ```bash
     pip install -r requirements.txt
     ```
     Or install individually:
     ```bash
     pip install speechrecognition pyttsx3 pygame
     ```
2. **Add your songs:**
   - Place your `.mp3` or `.wav` files in the `songs` folder.

3. **Run the assistant:**
   ```bash
   python voice_assistant.py
   ```

4. **Commands you can say:**
   - "play music" (plays a random song from the `songs` folder)
   - "tell me a joke"
   - "open youtube"
   - "open google"
   - "open stack overflow"
   - "search for [your query]"
   - "what time is it"
   - "exit", "quit", or "stop" to close the assistant

## Notes
- Make sure your microphone is connected and working.
- If you have issues with speech recognition, try increasing the timeout in the code.
- For music playback, `pygame` is used so no external player will open.

## License
This project is for educational purposes.
