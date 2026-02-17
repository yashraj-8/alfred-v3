from memory import recall, remember

def evolve_personality():

    data = recall("interaction_count") or 0
    data += 1
    remember("interaction_count", data)

    if data > 100:
        personality = "More tactical and assertive."
    elif data > 50:
        personality = "Balanced strategist."
    else:
        personality = "Calm assistant."

    remember("personality", personality)