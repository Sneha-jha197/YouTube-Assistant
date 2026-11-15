
import logging

from fastapi import APIRouter, HTTPException

from app.schemas.video import VideoRequest, VideoResponse
from app.rag.rag_pipeline import process_video
from app.utils.exceptions import TranscriptUnavailableError

logger = logging.getLogger(__name__)

router = APIRouter()


@router.post("/videos", response_model=VideoResponse)
def process_youtube_video(request: VideoRequest):
    try:
        process_video(request.video_id)

        return VideoResponse(
            video_id=request.video_id,
            status="completed",
            message="Video processed successfully."
        )

    except TranscriptUnavailableError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc

    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    except Exception as exc:
        logger.exception("Video processing failed: %s", request.video_id)
        raise HTTPException(
            status_code=500,
            detail="Failed to process video."
        ) from exc
