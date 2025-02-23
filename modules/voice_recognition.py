import speech_recognition as sr
import pyttsx3

# Initialize speech engine
engine = pyttsx3.init()

def speak(text):
    """Converts text to speech."""
    engine.say(text)
    engine.runAndWait()

def recognize_speech():
    """Listens to the user's voice and converts it to text."""
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source)
        try:
            audio = recognizer.listen(source)
            command = recognizer.recognize_google(audio).lower()
            print(f"Recognized: {command}")
            return command
        except sr.UnknownValueError:
            print("Sorry, could not understand.")
            return None
        except sr.RequestError:
            print("Could not request results. Check internet connection.")
            return None

# Example Usage
if __name__ == "__main__":
    speak("Hello, I am ready to take commands.")
    command = recognize_speech()
    if command:
        print(f"You said: {command}")
