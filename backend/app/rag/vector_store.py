
from pathlib import Path

from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document

from app.rag.embeddings import get_embedding_model


VECTOR_STORE_PATH = (
    Path(__file__).resolve().parents[2]
    / "data"
    / "vector_stores"
)


def create_vector_store(
    chunks: list[Document],
    video_id: str
) -> FAISS:

    if not chunks:
        raise ValueError("No transcript chunks available.")

    # Get the embedding model
    embeddings = get_embedding_model()

    # Generate embeddings and create FAISS index
    vector_store = FAISS.from_documents(
        documents=chunks,
        embedding=embeddings
    )

    # Create a folder for this video's vector store
    video_path = VECTOR_STORE_PATH / video_id
    video_path.mkdir(parents=True, exist_ok=True)

    # Save the vector store , storing this locally so that anyone again opens the video no need to generate the embeddings again
    vector_store.save_local(str(video_path))

    return vector_store

def load_vector_store(video_id: str) -> FAISS | None:

    video_path = VECTOR_STORE_PATH / video_id

    if not (video_path / "index.faiss").exists():
        return None

    embeddings = get_embedding_model()

    vector_store = FAISS.load_local(
        str(video_path),
        embeddings,
        allow_dangerous_deserialization=True
    )

    return vector_store

# def get_or_create_vector_store(
#     chunks: list[Document],
#     video_id: str
# ) -> FAISS:

#     vector_store = load_vector_store(video_id)

#     if vector_store is not None:
#         return vector_store

#     return create_vector_store(chunks, video_id)