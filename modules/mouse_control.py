import pyautogui

def move_cursor(x, y):
    """Moves the cursor to the specified (x, y) position."""
    pyautogui.moveTo(x, y)
    print(f"Moved cursor to ({x}, {y})")

def click():
    """Performs a left mouse click."""
    pyautogui.click()
    print("Mouse clicked")

def right_click():
    """Performs a right mouse click."""
    pyautogui.rightClick()
    print("Right-clicked")

def double_click():
    """Performs a double click."""
    pyautogui.doubleClick()
    print("Double clicked")

def scroll_up(amount=500):
    """Scrolls up by a specified amount."""
    pyautogui.scroll(amount)
    print(f"Scrolled up {amount} units")

def scroll_down(amount=500):
    """Scrolls down by a specified amount."""
    pyautogui.scroll(-amount)
    print(f"Scrolled down {amount} units")

# Example usage
if __name__ == "__main__":
    move_cursor(500, 500)
    click()
    right_click()
    double_click()
    scroll_up()
    scroll_down()
