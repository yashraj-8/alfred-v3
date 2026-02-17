from memory import remember, recall
from config import MAX_MEMORY
from services.ollama_service import generate_response

def think(cmd):

    conversation = recall("conversation") or []

    if not isinstance(conversation, list):
        conversation = []

    conversation.append({"role": "user", "content": cmd})
    conversation = conversation[-MAX_MEMORY:]

    remember("conversation", conversation)

    personality = recall("personality") or "Calm, strategic, intelligent."

    system_prompt = f"""
You are Alfred, Batman's elite AI assistant.
Personality: {personality}
Respond intelligently and concisely.
"""

    full_prompt = system_prompt + "\nUser: " + cmd

    response = generate_response(full_prompt)

    conversation.append({"role": "assistant", "content": response})
    remember("conversation", conversation)

    return response