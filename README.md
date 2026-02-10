# Resume Assistant 

AI-powered resume analysis tool built with **RAG** (Retrieval-Augmented Generation). Upload your resume as a PDF and get:

- **General Feedback** — Detailed, actionable advice on formatting, content, structure, and impact.
- **Job-Match Analysis** — Compare your resume against a specific job description to get a match score, strengths, gaps, and recommendations.

## Tech Stack

| Component | Technology |
|-----------|------------|
| **API Framework** | FastAPI |
| **Validation** | Pydantic |
| **LLM Orchestration** | LangChain |
| **LLM Runtime** | Ollama (local) |
| **Vector Database** | ChromaDB |
| **LLM Model** | qwen3:14b (configurable) |
| **Embedding Model** | bge-m3 (configurable) |

## Architecture

```
app/
├── api/            # FastAPI routers (HTTP layer)
│   └── resume.py   # Upload, feedback, and job-match endpoints
├── core/           # Cross-cutting concerns
│   ├── config.py   # Pydantic Settings (env vars)
│   ├── dependencies.py  # FastAPI dependency injection
│   └── prompts.py  # LLM prompt templates
├── schemas/        # Pydantic request/response models
│   └── resume.py
├── services/       # Business logic
│   ├── ingestion.py    # PDF parsing and text splitting
│   ├── vectorstore.py  # ChromaDB operations
│   └── rag.py          # RAG chain orchestration
└── main.py         # App entrypoint
```

**Layered Architecture**: `API → Services → Core`. Each layer only depends on the layers below it.

## Prerequisites

- **Python** 3.13+
- **uv**
- **Ollama**

Pull the desired models, for example:

```bash
ollama pull qwen3:14b   # LLM for generating analysis
ollama pull bge-m3       # Embedding model for vector search
```

## Setup

```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/resume-assistant.git
cd resume-assistant

# Install dependencies
uv sync

# (Optional) Create a .env file to override defaults
cp .env.example .env

# Start the server
uv run uvicorn main:app --reload
```

The API will be available at `http://localhost:8000`.
Interactive docs at `http://localhost:8000/docs`.

## API Endpoints

| Method | Path | Description |
|--------|------|-------------|
| `POST` | `/api/resume/upload` | Upload a PDF resume |
| `GET` | `/api/resume/{resume_id}/feedback` | Get general resume feedback |
| `POST` | `/api/resume/{resume_id}/job-match` | Compare resume against a job description |

### Upload a Resume

```bash
curl -X POST http://localhost:8000/api/resume/upload \
  -F "file=@your_resume.pdf"
```

Response:
```json
{
  "resume_id": "c0247d5c-1371-46d0-b77c-fa5babe8d2cb",
  "filename": "your_resume.pdf",
  "num_chunks": 12,
  "message": "File successfully uploaded!"
}
```

### Get Resume Feedback

```bash
curl http://localhost:8000/api/resume/{resume_id}/feedback
```

### Job-Match Analysis

```bash
curl -X POST http://localhost:8000/api/resume/{resume_id}/job-match \
  -H "Content-Type: application/json" \
  -d '{"job_description": "We are looking for a Python developer with 3+ years of experience..."}'
```

Response:
```json
{
  "match_score": 82,
  "strengths": ["Strong Python skills with FastAPI and Django experience"],
  "gaps": ["No mention of required cloud platform experience (AWS/GCP)"],
  "recommendations": ["Add cloud experience section highlighting any relevant projects"]
}
```

## Configuration

All settings can be overridden via environment variables or a `.env` file:

| Variable | Default | Description |
|----------|---------|-------------|
| `OLLAMA__BASE_URL` | `http://localhost:11434` | Ollama server URL |
| `OLLAMA__LLM_MODEL` | `qwen3:14b` | LLM model name |
| `OLLAMA__EMBEDDING_MODEL` | `bge-m3` | Embedding model name |
| `CHROMA__PERSIST_DIR` | `./chroma_data` | ChromaDB storage directory |
| `CHROMA__CHUNK_SIZE` | `1000` | Text chunk size (characters) |
| `CHROMA__CHUNK_OVERLAP` | `200` | Overlap between chunks |
| `APP__UPLOAD_DIR` | `./uploads` | Upload directory |
