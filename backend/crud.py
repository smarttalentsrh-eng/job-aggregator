from sqlalchemy.orm import Session
from sqlalchemy import or_
from core import models
from schemas import JobCreate
from typing import List, Optional

def create_job(db: Session, job_in: JobCreate) -> models.Job:
    db_job = models.Job(**job_in.dict())
    db.add(db_job)
    db.commit()
    db.refresh(db_job)
    return db_job

def list_jobs(db: Session, skip: int = 0, limit: int = 100) -> List[models.Job]:
    return db.query(models.Job).offset(skip).limit(limit).all()

def get_job(db: Session, job_id: int) -> Optional[models.Job]:
    return db.query(models.Job).filter(models.Job.id == job_id).first()

def update_job(db: Session, job_id: int, job_in: JobCreate) -> Optional[models.Job]:
    job = get_job(db, job_id)
    if not job:
        return None
    for key, value in job_in.dict().items():
        setattr(job, key, value)
    db.commit()
    db.refresh(job)
    return job

def delete_job(db: Session, job_id: int) -> bool:
    job = get_job(db, job_id)
    if not job:
        return False
    db.delete(job)
    db.commit()
    return True

def search_jobs(db: Session, query: str) -> List[models.Job]:
    return db.query(models.Job).filter(
        or_(
            models.Job.titre.ilike(f"%{query}%"),
            models.Job.description.ilike(f"%{query}%"),
            models.Job.entreprise.ilike(f"%{query}%"),
            models.Job.lieu.ilike(f"%{query}%")
        )
    ).all()
