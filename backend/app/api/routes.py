from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from sqlalchemy.orm import Session
from typing import List
from app.core.database import get_db
from app.models.domain import Job, Application, UserProfile
from app.schemas.dto import JobOut, ApplicationOut, MatchRequest, ApplyRequest
from app.services.orchestrator import AgentOrchestrator

router = APIRouter()
orchestrator = AgentOrchestrator()

@router.get("/jobs", response_model=List[JobOut])
def get_jobs(db: Session = Depends(get_db)):
    return db.query(Job).all()

@router.post("/hunt")
async def start_hunt(query: str, location: str, background_tasks: BackgroundTasks, db: Session = Depends(get_db)):
    """
    Trigger the background hunting pipeline (Crawling + Matching).
    """
    background_tasks.add_task(orchestrator.run_hunt_pipeline, db, query, location)
    return {"message": "Job hunt pipeline started in the background."}

@router.post("/jobs/{job_id}/approve", response_model=JobOut)
def approve_job(job_id: int, db: Session = Depends(get_db)):
    """
    Human-in-the-loop: Approve a job for auto-application.
    """
    job = db.query(Job).filter(Job.id == job_id).first()
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    job.status = "APPROVED"
    db.commit()
    db.refresh(job)
    return job

@router.post("/jobs/{job_id}/apply", response_model=ApplicationOut)
async def auto_apply(job_id: int, db: Session = Depends(get_db)):
    """
    Trigger the Applier Agent to apply for the job.
    """
    try:
        app = await orchestrator.apply_to_job(db=db, job_id=job_id)
        return app
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/profile")
def get_profile(db: Session = Depends(get_db)):
    profile = db.query(UserProfile).first()
    if not profile:
        raise HTTPException(status_code=404, detail="Profile not found")
    return profile
