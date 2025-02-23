import pyautogui

def type_text(text):
    """Types the given text."""
    pyautogui.write(text, interval=0.1)
    print(f"Typed: {text}")

def press_key(key):
    """Presses a single key."""
    pyautogui.press(key)
    print(f"Pressed key: {key}")

def hotkey(*keys):
    """Presses a combination of keys."""
    pyautogui.hotkey(*keys)
    print(f"Pressed hotkey: {' + '.join(keys)}")

# Example usage
if __name__ == "__main__":
    type_text("Hello, this is a test")
    press_key("enter")
    hotkey("ctrl", "s")
