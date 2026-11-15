# limitatioon for now we are only using english transcripts, but we can extend this to support multiple languages in the future.
import re
import logging


from youtube_transcript_api import (
    YouTubeTranscriptApi,
    TranscriptsDisabled,
    NoTranscriptFound,
    VideoUnavailable,
    RequestBlocked
)

from langchain_core.documents import Document

from app.utils.exceptions import TranscriptUnavailableError


logger = logging.getLogger(__name__)


def fetch_transcript(
    video_id: str,
    languages: tuple[str, ...] = ("en",)
) -> list[Document]:

    if not re.fullmatch(r"[A-Za-z0-9_-]{11}", video_id):
        raise ValueError("Invalid YouTube video ID.")

    try:
        youtube_api = YouTubeTranscriptApi()

        transcript = youtube_api.fetch(
            video_id,
            languages=list(languages)
        )

        documents = []

        for snippet in transcript:
            document = Document(
                page_content=snippet.text,
                metadata={
                    "video_id": video_id,
                    "start": snippet.start,
                    "duration": snippet.duration,
                    "source": "youtube"
                }
            )

            documents.append(document)

        if not documents:
            raise TranscriptUnavailableError(
                "No transcript content found."
            )

        logger.info(
            "Transcript fetched successfully for %s",
            video_id
        )

        return documents

    except TranscriptsDisabled as exc:
        raise TranscriptUnavailableError(
            "Captions are disabled for this video."
        ) from exc

    except NoTranscriptFound as exc:
        raise TranscriptUnavailableError(
            "No transcript is available in the requested language."
        ) from exc

    except VideoUnavailable as exc:
        raise TranscriptUnavailableError(
            "This YouTube video is unavailable."
        ) from exc

    except RequestBlocked as exc:
        raise TranscriptUnavailableError(
            "YouTube temporarily blocked transcript access."
        ) from exc

    except Exception:
        logger.exception(
            "Unexpected error while fetching transcript for %s",
            video_id
        )
        raise
