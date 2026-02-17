from services.ollama_service import generate_response

def research_mode(query):
    prompt = f"""
You are an AI research assistant.
Explain clearly with technical depth:
{query}
"""
    return generate_response(prompt)