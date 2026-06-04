import os
from google import genai

api_key = os.getenv("GEMINI_API_KEY")

def gemini_search(query: str):
    try:
        client = genai.Client(api_key=api_key)
        response = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=f"Answer under 1800 characters: {query}"
        )
        return response.text
    except Exception as e:
        return f"Erro ao processar sua pergunta. Tente novamente em alguns segundos."