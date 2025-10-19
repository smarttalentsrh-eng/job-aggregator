from apscheduler.schedulers.background import BackgroundScheduler
from collectors.france_travail import fetch_france_travail
from collectors.indeed import fetch_indeed
from collectors.hellowork import fetch_hellowork
import crud
from core.database import SessionLocal
from sqlalchemy.orm import Session
from datetime import datetime
import time
import logging

logger = logging.getLogger("collectors")
logger.setLevel(logging.INFO)

def store_offers(offers: list, db: Session):
    for o in offers:
        # simple dedup based on source + source_id or url
        source = o.get("source")
        source_id = o.get("source_id")
        url = o.get("url_source")
        # TODO: adapt selon ton modèle : utiliser une requête pour vérifier si l'offre existe
        # Exemple basique :
        exists = False
        if source_id:
            exists = db.query(crud.models.Job).filter_by(source=source, source_id=source_id).first()
        elif url:
            exists = db.query(crud.models.Job).filter_by(url_source=url).first()

        if exists:
            continue

        job_in = crud.schemas.JobCreate(
            source=source,
            source_id=source_id,
            titre=o.get("titre") or "Titre inconnu",
            entreprise=o.get("entreprise"),
            lieu=o.get("lieu"),
            description=o.get("description"),
            date_publication=o.get("date_publication"),
            url_source=url
        )
        try:
            crud.create_job(db, job_in)
        except Exception as e:
            logger.exception("Erreur lors de l'insertion en DB: %s", e)

def run_collection_cycle():
    db = SessionLocal()
    try:
        logger.info("Lancement collecte: France Travail")
        ft = fetch_france_travail(query="developpeur", limit=30)
        store_offers(ft, db)

        logger.info("Lancement collecte: Indeed")
        ind = fetch_indeed(query="developpeur", limit=30)
        store_offers(ind, db)

        logger.info("Lancement collecte: HelloWork")
        hw = fetch_hellowork(query="developpeur", limit=30)
        store_offers(hw, db)

    finally:
        db.close()

def start_scheduler():
    scheduler = BackgroundScheduler()
    # run every hour :
    scheduler.add_job(run_collection_cycle, 'interval', minutes=60, id="collect_jobs")
    scheduler.start()
    logger.info("Scheduler started")
