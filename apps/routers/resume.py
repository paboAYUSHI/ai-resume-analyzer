from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..database import SessionLocal
from ..models import Resume
from ..schemas import ResumeCreate
from ..dependencies import get_current_user

router = APIRouter(prefix="/resume")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/")
def upload_resume(
    resume: ResumeCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    db_resume = Resume(
        content=resume.content,
        owner_id=current_user.id
    )
    db.add(db_resume)
    db.commit()
    db.refresh(db_resume)

    return {
        "resume_id": db_resume.id,
        "user_id": current_user.id
    }
