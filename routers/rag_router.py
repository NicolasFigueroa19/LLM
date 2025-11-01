from fastapi import APIRouter, Form, File, UploadFile
from services import rag_service

router = APIRouter()

@router.post("/rag-chat")
async def rag_chat(message: str = Form(...), file: UploadFile = File(...)):
    # Leer el contenido del archivo
    content = await file.read()
    text = content.decode("utf-8")

    # Llamar al servicio RAG
    response = rag_service.get_rag_response(message, text)

    return {"response": response}
