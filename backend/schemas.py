from pydantic import BaseModel, HttpUrl
from typing import Optional
from datetime import datetime

class JobCreate(BaseModel):
    source: str
    source_id: Optional[str] = None
    titre: str
    entreprise: Optional[str] = None
    lieu: Optional[str] = None
    description: Optional[str] = None
    date_publication: Optional[datetime] = None
    url_source: Optional[str] = None

class JobOut(JobCreate):
    id: int
    created_at: Optional[datetime]

    class Config:
        from_attributes = True

