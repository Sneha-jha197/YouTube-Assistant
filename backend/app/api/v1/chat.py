
import logging

from fastapi import APIRouter, HTTPException

from app.schemas.chat import ChatRequest, ChatResponse
from app.rag.rag_pipeline import ask_question

logger = logging.getLogger(__name__)

router = APIRouter()


@router.post("/chat", response_model=ChatResponse)
def chat_with_video(request: ChatRequest):
    try:
        answer = ask_question(
            request.video_id,
            request.question
        )

        return ChatResponse(
            video_id=request.video_id,
            question=request.question,
            answer=answer
        )

    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc

    except Exception as exc:
        logger.exception("Chat generation failed for %s", request.video_id)
        raise HTTPException(
            status_code=500,
            detail="Failed to generate answer."
        ) from exc
