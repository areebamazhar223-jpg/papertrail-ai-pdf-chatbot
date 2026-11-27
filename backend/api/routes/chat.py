
from fastapi import APIRouter, HTTPException

from backend.services.rag_pipeline import get_answer
from backend.schemas.chat import ChatRequest

router = APIRouter()


@router.post("/chat")
async def chat_with_pdf(request: ChatRequest):

    try:

        result = get_answer(
            question=request.question,
            chat_history=request.chat_history
        )

        return {
            "question": request.question,
            "answer": result["answer"],
            "sources": result["sources"]
        }

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=str(error)
        )
