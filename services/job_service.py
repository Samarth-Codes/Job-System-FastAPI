import asyncio
import random
from sqlalchemy.orm import Session
from models import Job, JobStatus
from database import SessionLocal

def create_job(db: Session) -> Job:
    new_job = Job(status=JobStatus.pending.value)
    db.add(new_job)
    db.commit()
    db.refresh(new_job)
    return new_job

def get_job(db: Session, job_id: str) -> Job:
    return db.query(Job).filter(Job.id == job_id).first()

def get_jobs(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Job).offset(skip).limit(limit).all()

async def process_job_background(job_id: str):
    """
    Background task to process a job.
    Uses its own db session because the request session has closed.
    """
    db = SessionLocal()
    try:
        job = db.query(Job).filter(Job.id == job_id).first()
        if not job:
            return  # Job not found

        job.status = JobStatus.in_progress.value
        db.commit()

        # Simulate processing time
        delay = random.uniform(5, 10)
        await asyncio.sleep(delay)
        
        # Simulate a 10% chance of failure to demonstrate error handling
        if random.random() < 0.1:
            raise Exception("Random simulated failure occurred")
        
        job.status = JobStatus.completed.value
        job.result = "Processed successfully"
        db.commit()
    except Exception as e:
        db.rollback()
        # Re-fetch just in case the previous commit failed
        job = db.query(Job).filter(Job.id == job_id).first()
        if job:
            job.status = JobStatus.failed.value
            job.result = f"Failed: {str(e)}"
            db.commit()
    finally:
        db.close()
