
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document


def split_transcript(documents: list[Document]) -> list[Document]:
    if not documents:
        raise ValueError("Transcript documents cannot be empty.")

    transcript_parts = []
    segment_ranges = []
    position = 0

    # Combine transcript snippets and track their character positions.
    for document in documents:
        text = document.page_content.strip()

        if not text:
            continue

        if transcript_parts:
            position += 1  # Account for the space between snippets.

        start = position
        end = start + len(text)

        segment_ranges.append({
            "start": start,
            "end": end,
            "start_time": document.metadata["start"],
            "end_time": (
                document.metadata["start"]
                + document.metadata.get("duration", 0)
            )
        })

        transcript_parts.append(text)
        position = end

    if not transcript_parts:
        raise ValueError("Transcript contains no usable text.")

    transcript_text = " ".join(transcript_parts)

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        add_start_index=True
    )

    chunks = splitter.create_documents(
        [transcript_text],
        metadatas=[{
            "video_id": documents[0].metadata["video_id"],
            "source": "youtube"
        }]
    )

    chunk_documents = []

    for chunk in chunks:
        chunk_start = chunk.metadata["start_index"]
        chunk_end = chunk_start + len(chunk.page_content)

        # Find transcript snippets overlapping this chunk.
        overlapping_segments = [
            segment
            for segment in segment_ranges
            if segment["start"] < chunk_end
            and segment["end"] > chunk_start
        ]

        if not overlapping_segments:
            raise ValueError("Could not map chunk to transcript timestamps.")

        chunk.metadata.update({
            "start": overlapping_segments[0]["start_time"],
            "end": overlapping_segments[-1]["end_time"]
        })

        chunk_documents.append(chunk)

    return chunk_documents
