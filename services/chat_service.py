from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPEN_ROUTER_API_KEY"),
    base_url=os.getenv("OPENAI_API_BASE")
)

def chat_with_openai(system_prompt: str, user_message: str):
    """
    Envía un mensaje al modelo de OpenAI con un system prompt y un mensaje del usuario.
    """
    try:
        completion = client.chat.completions.create(
            model="openai/gpt-oss-20b:free",  # o el modelo que uses
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_message}
            ]
        )

        response = completion.choices[0].message.content
        return response
    except Exception as e:
        print(f"Error communicating with OpenAI: {e}")
        return "Error comunicando con OpenAI"
