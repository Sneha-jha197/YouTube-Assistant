
from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    video_id: str = Field(
        min_length=11,
        max_length=11,
        pattern=r"^[A-Za-z0-9_-]{11}$"
    )
    question: str = Field(min_length=1, max_length=2000)


class ChatResponse(BaseModel):
    video_id: str
    question: str
    answer: str
