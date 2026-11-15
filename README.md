 
# YouTube AI Assistant 🎥🤖

An AI-powered Chrome Extension that lets users interact with YouTube videos through natural language questions. It uses **Retrieval-Augmented Generation (RAG)** to retrieve relevant information from video transcripts and generate context-aware answers with clickable YouTube timestamps.

## 🚀 Overview

Watching long YouTube videos to find specific information can be time-consuming.

YouTube AI Assistant solves this problem by allowing users to process a YouTube video and ask questions about its content directly through a Chrome Extension.

Instead of relying on the language model's general knowledge, the application retrieves relevant transcript segments and uses them as context to generate grounded responses.

## ✨ Features

- **YouTube Video Processing:** Extracts video IDs and fetches available English transcripts using the YouTube Transcript API.
- **Conversational Question Answering:** Allows users to ask natural language questions about processed videos.
- **Retrieval-Augmented Generation (RAG):** Retrieves relevant transcript chunks using semantic search before generating answers.
- **Timestamp-Based Answers:** Provides clickable YouTube timestamps to help users navigate directly to relevant parts of a video.
- **Vector Storage:** Uses FAISS to generate and persist video-specific vector indexes.
- **Processing Validation:** Prevents users from asking questions before video processing has completed.
- **Error Handling:** Handles invalid video IDs, unavailable transcripts, and unprocessed videos.

## 🏗️ Architecture

The application follows a client-server architecture with a RAG-based backend.

### System Workflow

1. The user opens a YouTube video and launches the Chrome Extension.
2. The extension extracts the YouTube video ID.
3. The user clicks **Process Video**.
4. The FastAPI backend fetches the available transcript.
5. The transcript is divided into smaller overlapping chunks.
6. OpenAI embeddings are generated for the chunks.
7. FAISS stores the embeddings in a video-specific vector index.
8. Once processing is successful, the extension enables the chat interface.
9. When the user asks a question, relevant transcript chunks are retrieved.
10. The retrieved context is passed to the LLM, which generates an answer with relevant timestamps.

### RAG Pipeline

```text
YouTube Video
      |
      v
YouTube Transcript API
      |
      v
Transcript Extraction
      |
      v
Text Splitting
(Chunk Size: 1000)
(Overlap: 200)
      |
      v
OpenAI Embeddings
(text-embedding-3-small)
      |
      v
FAISS Vector Store
      |
      v
User Question
      |
      v
MMR-Based Retrieval
      |
      v
Relevant Transcript Chunks
      |
      v
GPT-4o-mini
      |
      v
Context-Grounded Answer
with YouTube Timestamps
```

## 🛠️ Tech Stack

| Component | Technology |
|---|---|
| Programming Language | Python, JavaScript |
| Backend Framework | FastAPI |
| AI Framework | LangChain |
| Language Model | OpenAI GPT-4o-mini |
| Embedding Model | OpenAI text-embedding-3-small |
| Vector Database | FAISS |
| Transcript Extraction | YouTube Transcript API |
| Frontend | HTML, CSS, JavaScript |
| Browser Integration | Chrome Extension (Manifest V3) |
| API Communication | REST APIs |

## 📁 Project Structure

```text
youtube-ai-assistant/
│
├── backend/
│   ├── app/
│   │   ├── api/
│   │   │   └── v1/
│   │   │       ├── chat.py
│   │   │       └── video.py
│   │   │
│   │   ├── rag/
│   │   │   ├── embeddings.py
│   │   │   ├── generation.py
│   │   │   ├── ingestion.py
│   │   │   ├── rag_pipeline.py
│   │   │   ├── retriever.py
│   │   │   ├── splitting.py
│   │   │   └── vector_store.py
│   │   │
│   │   ├── schemas/
│   │   │   ├── chat.py
│   │   │   └── video.py
│   │   │
│   │   ├── utils/
│   │   │   └── exceptions.py
│   │   │
│   │   └── main.py
│   │
│   ├── data/
│   │   └── vector_stores/
│   │
│   └── requirements.txt
│
├── chrome-extension/
│   ├── manifest.json
│   ├── popup.html
│   └── popup.js
│
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.10+
- Google Chrome
- Git
- An OpenAI API key

### 1. Clone the Repository

```bash
git clone https://github.com/Sneha-jha197/YouTube-Assistant.git

cd YouTube-Assistant
```

### 2. Set Up the Backend

Navigate to the backend directory:

```bash
cd backend
```

Create a virtual environment:

```bash
python3 -m venv venv
```

Activate it on macOS/Linux:

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

### 3. Configure Environment Variables

Create a
