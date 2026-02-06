from fastapi import APIRouter
from backend.models.content import Content
from backend.models.outreach import Outreach
from backend.database import SessionLocal

router = APIRouter(prefix="/analytics")

@router.get("/")
def analytics():
    db = SessionLocal()
    return {
        "content_count": db.query(Content).count(),
        "outreach_count": db.query(Outreach).count()
    }
