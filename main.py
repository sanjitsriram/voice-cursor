import time
import webbrowser
from modules.mouse_control import move_cursor, click, right_click, double_click, scroll_up, scroll_down
from modules.keyboard_control import type_text, press_key, hotkey
from modules.app_control import open_application, close_application, open_website
from modules.voice_recognition import recognize_speech, speak

def process_command(command):
    """Processes voice commands and performs corresponding actions."""
    
    try:
        if "open" in command:
            app = command.replace("open ", "").strip()
            open_application(app)
            speak(f"Opening {app}")

        elif "close" in command:
            app = command.replace("close ", "").strip()
            close_application(app)
            speak(f"Closing {app}")

        elif "search" in command:
            query = command.replace("search ", "").strip()
            open_website(f"https://www.google.com/search?q={query}")
            speak(f"Searching for {query}")
            time.sleep(3)

        elif "select first website" in command or "pick the first site" in command:
            hotkey("ctrl", "l")
            press_key("enter")
            time.sleep(2)
            scroll_down(300)

            for _ in range(6):
                press_key("tab")
                time.sleep(0.5)

            press_key("enter")
            speak("Opening the first website.")

        elif "new tab" in command:
            webbrowser.open_new_tab("https://www.google.com")
            speak("Opened a new tab in Google")

        elif "search in new tab" in command:
            query = command.replace("search in new tab ", "").strip()
            webbrowser.open_new_tab(f"https://www.google.com/search?q={query}")
            speak(f"Searching for {query} in a new tab")

        elif "type" in command:
            text = command.replace("type ", "").strip()
            type_text(text)
            speak(f"Typing: {text}")

        elif "press" in command:
            key = command.replace("press ", "").strip()
            press_key(key)
            speak(f"Pressed {key}")

        elif "move mouse" in command:
            if "to" in command:
                try:
                    coords = command.split("to")[-1].strip()
                    x, y = map(int, coords.split())
                    move_cursor(x, y)
                    speak(f"Moved mouse to {x}, {y}")
                except ValueError:
                    speak("Please provide valid coordinates.")
            else:
                move_cursor(500, 500)
                speak("Moving the cursor to default position")

        elif "click" in command:
            click()
            speak("Clicked")

        elif "right click" in command:
            right_click()
            speak("Right clicked")

        elif "double click" in command:
            double_click()
            speak("Double clicked")

        elif "scroll down" in command:
            scroll_down(500)
            speak("Scrolling down")

        elif "scroll up" in command:
            scroll_up(500)
            speak("Scrolling up")

        elif "exit" in command or "stop" in command:
            speak("Exiting voice control.")
            exit()

        else:
            speak("Sorry, I didn't understand the command.")
    
    except Exception as e:
        speak("An error occurred while processing the command.")
        print(f"Error: {e}")

if __name__ == "__main__":
    speak("Voice Cursor Activated. Say a command.")
    while True:
        command = recognize_speech()
        if command:
            process_command(command)
