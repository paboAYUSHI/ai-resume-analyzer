from fastapi import APIRouter
from pydantic import BaseModel
from ..ai_service import analyze_resume

router = APIRouter(prefix="/job")

class MatchRequest(BaseModel):
    resume_text: str
    job_description: str

@router.post("/match")
def match_resume(data: MatchRequest):
    result = analyze_resume(
        resume=data.resume_text,
        job=data.job_description
    )
    return result
