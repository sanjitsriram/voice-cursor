import os
import psutil
import subprocess
import webbrowser

def open_application(app_name):
    """Opens common applications."""
    apps = {
        "chrome": r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        "notepad": "notepad.exe",
        "calculator": "calc.exe",
        "word": r"C:\Program Files\Microsoft Office\root\Office16\WINWORD.EXE",
        "excel": r"C:\Program Files\Microsoft Office\root\Office16\EXCEL.EXE",
        "vlc": r"C:\Program Files\VideoLAN\VLC\vlc.exe",
    }

    if app_name in apps:
        subprocess.Popen(apps[app_name])
        print(f"Opening {app_name}...")
    else:
        print(f"Application '{app_name}' not found.")

def close_application(app_name):
    """Closes an application by its process name."""
    process_names = {
        "chrome": "chrome.exe",
        "notepad": "notepad.exe",
        "calculator": "Calculator.exe",
        "word": "WINWORD.EXE",
        "excel": "EXCEL.EXE",
        "vlc": "vlc.exe",
    }

    if app_name in process_names:
        for process in psutil.process_iter(attrs=['pid', 'name']):
            if process.info['name'].lower() == process_names[app_name].lower():
                os.kill(process.info['pid'], 9)
                print(f"Closed {app_name}.")
                return
        print(f"{app_name} is not running.")
    else:
        print(f"Application '{app_name}' not found.")

def open_website(url):
    """Opens a website in the default browser."""
    webbrowser.open(url)
    print(f"Opening {url}...")

# Example Usage
if __name__ == "__main__":
    open_application("chrome")
    close_application("notepad")
    open_website("https://www.google.com")
