from core.controller import AlfredController
from speaker import speak

controller = AlfredController()

speak("Alfred v3 online.")

while True:

    cmd = input("You: ").lower()

    if cmd == "exit":
        speak("Shutting down.")
        break

    response = controller.route(cmd)
    controller.evolve()

    speak(response)