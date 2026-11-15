
from pydantic import BaseModel, Field


class VideoRequest(BaseModel):
    video_id: str = Field(
        min_length=11,
        max_length=11,
        pattern=r"^[A-Za-z0-9_-]{11}$"
    )


class VideoResponse(BaseModel):
    video_id: str
    status: str
    message: str
