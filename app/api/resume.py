import uuid

from fastapi import APIRouter, Depends, HTTPException, UploadFile, status

from app.core.dependencies import get_rag_service
from app.schemas.resume import (
    JobMatchRequest,
    JobMatchResponse,
    ResumeFeedbackResponse,
    ResumeResponse,
    ResumeUploadResponse,
)
from app.services.ingestion import ingest_pdf
from app.services.rag import RAGService

router = APIRouter(prefix="/api/resume", tags=["Resume"])


@router.get("")
async def get_resume_list(
    rag_service: RAGService = Depends(get_rag_service),
) -> list[ResumeResponse]:
    return rag_service.vectorstore_service.list_resumes()


@router.post("/upload")
async def upload_resume(
    file: UploadFile, rag_service: RAGService = Depends(get_rag_service)
) -> ResumeUploadResponse:
    if file.content_type != "application/pdf":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Only PDF files are accepted",
        )

    resume_id = str(uuid.uuid4())
    file_bytes = await file.read()
    chunks = ingest_pdf(file_bytes)
    rag_service.vectorstore_service.add_documents(chunks, resume_id, file.filename)

    return ResumeUploadResponse(
        resume_id=resume_id,
        filename=file.filename,
        num_chunks=len(chunks),
        message="File successfully uploaded!",
    )


@router.get("/{resume_id}/feedback")
async def get_resume_feedback(
    resume_id: str, rag_service: RAGService = Depends(get_rag_service)
) -> ResumeFeedbackResponse:
    feedback = await rag_service.get_resume_feedback(resume_id)
    return ResumeFeedbackResponse(resume_id=resume_id, feedback=feedback)


@router.post("/{resume_id}/job-match")
async def get_job_match(
    resume_id: str,
    request: JobMatchRequest,
    rag_service: RAGService = Depends(get_rag_service),
) -> JobMatchResponse:
    result = await rag_service.get_job_match(resume_id, request.job_description)
    return result
