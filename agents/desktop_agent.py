import os

def open_notepad():
    os.system("notepad")
    return "Opening Notepad."

def shutdown():
    os.system("shutdown /s /t 5")
    return "System will shutdown in 5 seconds."