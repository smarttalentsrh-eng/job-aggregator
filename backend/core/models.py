from sqlalchemy import Column, Integer, String, Text, DateTime
from sqlalchemy.sql import func
from core.database import Base

class Job(Base):
    __tablename__ = "jobs"

    id = Column(Integer, primary_key=True, index=True)
    source = Column(String(50), nullable=False)          # ex: pole_emploi
    source_id = Column(String(200), nullable=True, index=True)
    titre = Column(String(300), nullable=False)
    entreprise = Column(String(200), nullable=True)
    lieu = Column(String(200), nullable=True)
    description = Column(Text, nullable=True)
    date_publication = Column(DateTime(timezone=True), server_default=func.now())
    url_source = Column(String(1000), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
