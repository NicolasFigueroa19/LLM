from services.chat_service import chat_with_openai

def get_rag_response(message: str, file_text: str):
    """
    Usa el contenido del archivo como contexto (RAG simple)
    """
    system_prompt = (
        "Eres un asistente experto que responde en español. "
        "Usa exclusivamente la información del texto que te proporciono como base. "
        "Si no hay información relevante, indica que no puedes responder."
    )

    user_message = (
        f"Contexto (contenido del archivo):\n{file_text}\n\n"
        f"Pregunta del usuario: {message}"
    )

    response = chat_with_openai(system_prompt, user_message)
    return response
