
from app.rag.ingestion import fetch_transcript
from app.rag.splitting import split_transcript
from app.rag.vector_store import (
    create_vector_store,
    load_vector_store
)
from app.rag.retriever import get_retriever
from app.rag.generation import generate_answer


def process_video(video_id: str):
    # Reuse an existing vector store if available.
    vector_store = load_vector_store(video_id)

    if vector_store is not None:
        return vector_store

    # Fetch and process transcript.
    transcript_documents = fetch_transcript(video_id)
    chunks = split_transcript(transcript_documents)

    # Create and save FAISS vector store.
    return create_vector_store(chunks, video_id)


def ask_question(video_id: str, question: str) -> str:
    # A video must be processed before questions can be asked.
    vector_store = load_vector_store(video_id)

    if vector_store is None:
        raise ValueError(
            "Video has not been processed. Process it first."
        )

    retriever = get_retriever(vector_store)
    relevant_documents = retriever.invoke(question)

    if not relevant_documents:
        raise ValueError("No relevant transcript content found.")

    return generate_answer(question, relevant_documents)
