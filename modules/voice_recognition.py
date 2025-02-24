import speech_recognition as sr
import pyttsx3

# Initialize speech engine
engine = pyttsx3.init()

def speak(text):
    """Converts text to speech quickly."""
    engine.say(text)
    engine.runAndWait()

def recognize_speech():
    """Listens to the user's voice and converts it to text with fast response time."""
    recognizer = sr.Recognizer()
    recognizer.energy_threshold = 300  # Adjust to prevent background noise interference
    recognizer.dynamic_energy_threshold = True  # Enables adaptive thresholding

    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source, duration=0.1)  # Fast adjustment
        try:
            audio = recognizer.listen(source, timeout=1, phrase_time_limit=3)  # Faster response
            command = recognizer.recognize_google(audio).lower()
            print(f"Recognized: {command}")
            return command
        except sr.UnknownValueError:
            print("Sorry, I couldn't understand.")
            return None
        except sr.RequestError:
            print("Internet connection issue.")
            return None
        except sr.WaitTimeoutError:
            print("No speech detected. Try again.")
            return None

# Example Usage
if __name__ == "__main__":
    speak("Say a command.")
    while True:
        command = recognize_speech()
        if command:
            speak(f"You said: {command}")
