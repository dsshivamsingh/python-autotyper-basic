import pyautogui
import time

time.sleep(4)  # Wait for 3 seconds before starting
with open('input.txt', 'r',encoding="utf-8") as f:
    lines = f.readlines()
    for line in lines:
        time.sleep(0.50)  # Adjust delay for average typing speed
        pyautogui.write(line.lstrip(), interval=0.3)  # Write with interval for typing speed
