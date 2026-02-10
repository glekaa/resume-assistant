from pydantic import BaseModel

class ResumeAnalysisRequest(BaseModel):
    job_description: str

class ResumeAnalysisResponse(BaseModel):
    feedback: str
    match_score: float | None = None
