import os
import pyautogui

def automate(cmd):
    cmd = cmd.lower()

    if "screenshot" in cmd:
        pyautogui.screenshot("batman_screen.png")
        return "Screenshot taken, Batman."

    elif "open chrome" in cmd:
        os.system("start chrome")
        return "Opening Chrome, Batman."

    else:
        return "I don't know how to do that yet, Batman."