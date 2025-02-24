import pyautogui

def type_text(text):
    """Simulates typing text."""
    pyautogui.write(text)
    print(f"Typed: {text}")

def press_key(key):
    """Simulates pressing a key."""
    pyautogui.press(key)
    print(f"Pressed key: {key}")

def hotkey(*keys):
    """Simulates pressing a hotkey combination."""
    pyautogui.hotkey(*keys)
    print(f"Hotkey pressed: {keys}")
