from fastapi import FastAPI, Depends, BackgroundTasks, HTTPException
from sqlalchemy.orm import Session
from typing import List

import models
import schemas
from database import engine, get_db
from services import job_service

# Create DB tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Async Job Processing API",
    description="A production-ready FastAPI backend for an asynchronous job processing system.",
    version="1.0.0"
)

@app.post("/jobs", response_model=schemas.JobResponse, status_code=202)
def create_job(background_tasks: BackgroundTasks, db: Session = Depends(get_db)):
    """
    Submit a new job for asynchronous processing.
    Returns the initial job state (pending) and enqueues the background task.
    """
    job = job_service.create_job(db=db)
    background_tasks.add_task(job_service.process_job_background, job.id)
    return job

@app.get("/jobs", response_model=List[schemas.JobResponse])
def list_jobs(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """
    List all jobs with optional pagination.
    """
    jobs = job_service.get_jobs(db=db, skip=skip, limit=limit)
    return jobs

@app.get("/jobs/{job_id}", response_model=schemas.JobResponse)
def get_job(job_id: str, db: Session = Depends(get_db)):
    """
    Get the status and details of a specific job by its ID.
    """
    job = job_service.get_job(db=db, job_id=job_id)
    if job is None:
        raise HTTPException(status_code=404, detail="Job not found")
    return job
