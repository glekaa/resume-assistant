from pydantic import BaseModel, Field


class ResumeUploadResponse(BaseModel):
    resume_id: str
    filename: str
    num_chunks: int
    message: str


class ResumeResponse(BaseModel):
    resume_id: str
    filename: str | None = None


class ResumeFeedbackResponse(BaseModel):
    resume_id: str
    feedback: str


class JobMatchRequest(BaseModel):
    job_description: str


class JobMatchResponse(BaseModel):
    match_score: float = Field(ge=0, le=100)
    strengths: list[str]
    gaps: list[str]
    recommendations: list[str]
