# ==============================
# ALFRED v3 — MAIN ENTRYPOINT
# ==============================

from speaker import speak
from core.controller import AlfredController
from memory import remember, recall
import os
import json

PASSWORD = "i am batman"
auth = False

# ------------------------------
# Ensure memory structure
# ------------------------------
def ensure_memory():

    if not os.path.exists("data"):
        os.makedirs("data")

    # conversation memory
    conv = recall("conversation")
    if not isinstance(conv, list):
        remember("conversation", [])

    # interaction counter
    count = recall("interaction_count")
    if not isinstance(count, int):
        remember("interaction_count", 0)

    # personality
    personality = recall("personality")
    if not isinstance(personality, str):
        remember("personality", "Calm assistant.")


# ------------------------------
# Authentication Loop
# ------------------------------
def authenticate():
    global auth

    speak("Alfred version three online. Awaiting authentication.")

    while not auth:
        cmd = input("You: ").lower()

        if PASSWORD in cmd:
            auth = True
            remember("auth", "success")
            speak("Access granted. Welcome back, Batman.")
        else:
            speak("Incorrect passphrase.")


# ------------------------------
# Main Execution Loop
# ------------------------------
def main():

    ensure_memory()
    authenticate()

    controller = AlfredController()

    speak("All systems operational.")

    while True:

        cmd = input("You: ").lower()

        if cmd in ["exit", "shutdown", "goodbye"]:
            speak("Shutting down Alfred v3.")
            break

        try:
            response = controller.route(cmd)
            controller.evolve()

            speak(response)

        except Exception as e:
            speak("System encountered an error.")
            print("DEBUG:", e)


# ------------------------------
if __name__ == "__main__":
    main()