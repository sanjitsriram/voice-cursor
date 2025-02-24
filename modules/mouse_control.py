import pyautogui

# Disable PyAutoGUI fail-safe to prevent abrupt script termination
pyautogui.FAILSAFE = False

def move_cursor(x, y, duration=0):
    """Moves the cursor to the specified (x, y) position quickly."""
    screen_width, screen_height = pyautogui.size()  # Get screen resolution

    # Ensure x and y are within screen bounds
    x = max(0, min(x, screen_width - 1))
    y = max(0, min(y, screen_height - 1))

    pyautogui.moveTo(x, y, duration=duration)
    print(f"Cursor moved to ({x}, {y})")

def move_cursor_right(pixels=100):
    """Moves the cursor to the right by a given number of pixels quickly."""
    pyautogui.moveRel(pixels, 0, duration=0)

def move_cursor_left(pixels=100):
    """Moves the cursor to the left by a given number of pixels quickly."""
    pyautogui.moveRel(-pixels, 0, duration=0)

def move_cursor_up(pixels=100):
    """Moves the cursor up by a given number of pixels quickly."""
    pyautogui.moveRel(0, -pixels, duration=0)

def move_cursor_down(pixels=100):
    """Moves the cursor down by a given number of pixels quickly."""
    pyautogui.moveRel(0, pixels, duration=0)

def click():
    """Performs a left mouse click instantly."""
    pyautogui.click()

def right_click():
    """Performs a right mouse click instantly."""
    pyautogui.rightClick()

def double_click():
    """Performs a double click instantly."""
    pyautogui.doubleClick()

def scroll_up(amount=500):
    """Scrolls up quickly by a specified amount."""
    pyautogui.scroll(amount)

def scroll_down(amount=500):
    """Scrolls down quickly by a specified amount."""
    pyautogui.scroll(-amount)

# Example Usage
if __name__ == "__main__":
    move_cursor(500, 500)  # Moves cursor instantly
    move_cursor_right(200) # Moves cursor right instantly
    move_cursor_left(200)  # Moves cursor left instantly
    move_cursor_up(200)    # Moves cursor up instantly
    move_cursor_down(200)  # Moves cursor down instantly
    click()                # Performs left click instantly
    right_click()          # Performs right click instantly
    double_click()         # Performs double click instantly
    scroll_up(300)         # Scrolls up instantly
    scroll_down(300)       # Scrolls down instantly
