import time
from modules.mouse_control import move_cursor, click, scroll_down
from modules.keyboard_control import type_text, press_key, hotkey
from modules.app_control import open_application, close_application, open_website
from modules.voice_recognition import recognize_speech, speak
import webbrowser

def process_command(command):
    """Processes voice commands and performs corresponding actions."""
    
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
        time.sleep(3)  # Wait for search results to load

    elif "select first website" in command or "pick the first site" in command:
        # Ensure focus is on the search results
        hotkey("ctrl", "l")  # Focus on the address bar
        press_key("enter")    # Refresh the page
        time.sleep(2)         # Wait for the page to load
        scroll_down(300)      # Scroll down slightly

        # Simulate pressing "Tab" multiple times to reach the first search result
        for _ in range(6):  
            press_key("tab")
            time.sleep(0.5)

        # Press "Enter" to open the first link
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
        move_cursor(500, 500)
        speak("Moving the cursor")

    elif "click" in command:
        click()
        speak("Clicked")

    elif "scroll down" in command:
        scroll_down(500)  # Scroll down smoothly
        speak("Scrolling down")

    elif "exit" in command or "stop" in command:
        speak("Exiting voice control.")
        exit()

    else:
        speak("Sorry, I didn't understand the command.")

# Run voice commands
if __name__ == "__main__":
    speak("Voice Cursor Activated. Say a command.")
    while True:
        command = recognize_speech()
        if command:
            process_command(command)
