# fastapi endpoint for processing YouTube videos and generating answers to questions about them.
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.v1 import video, chat

app = FastAPI(
    title="YouTube AI Assistant",
    description="Ask questions about YouTube videos using AI",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origin_regex=r"chrome-extension://[a-p]{32}",
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(video.router, prefix="/api/v1", tags=["Videos"])
app.include_router(chat.router, prefix="/api/v1", tags=["Chat"])


@app.get("/api/v1/health")
def health_check():
    return {
        "status": "healthy",
        "message": "YouTube AI Assistant API is running"
    }
