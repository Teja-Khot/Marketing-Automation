from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from backend.database import SessionLocal
from backend.models.outreach import Outreach
from backend.models.content import Content
from backend.schemas.outreach_schema import OutreachRequest
from backend.services.reach_agent import generate_email

router = APIRouter(prefix="/outreach")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/generate")
def generate(req: OutreachRequest, db: Session = Depends(get_db)):
    content = db.query(Content).get(req.content_id)
    email = generate_email(content.text, req.persona)
    outreach = Outreach(content_id=req.content_id, email_body=email)
    db.add(outreach)
    db.commit()
    return {"id": outreach.id, "email": email}
