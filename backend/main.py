from collectors.scheduler import start_scheduler


from fastapi import FastAPI
from core.database import Base, engine
from api.job_routes import router as job_router

app = FastAPI(title="Job Aggregator API")

@app.on_event("startup")
def on_startup():
    Base.metadata.create_all(bind=engine)
    try:
        start_scheduler()
    except Exception as e:
        import logging
        logging.getLogger("collectors").exception("Erreur démarrage scheduler: %s", e)

from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi import Request, Depends
from sqlalchemy.orm import Session
from core.database import get_db
import crud

templates = Jinja2Templates(directory="templates")

@app.get("/widget", response_class=HTMLResponse)
def widget(request: Request, db: Session = Depends(get_db)):
    jobs = crud.list_jobs(db, limit=50)
    return templates.TemplateResponse("widget.html", {"request": request, "jobs": jobs})

app.include_router(job_router)

@app.get("/")
def root():
    return {"message": "Welcome to Job Aggregator API"}


