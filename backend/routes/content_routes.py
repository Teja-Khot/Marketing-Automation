from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from backend.database import SessionLocal
from backend.models.content import Content
from backend.schemas.content_schema import ContentRequest, ReviewRequest
from backend.services.content_agent import generate_content

router = APIRouter(prefix="/content")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/generate")
def generate(req: ContentRequest, db: Session = Depends(get_db)):
    text = generate_content(req.topic, req.icp, req.tone)
    content = Content(topic=req.topic, icp=req.icp, tone=req.tone, text=text)
    db.add(content)
    db.commit()
    return {"id": content.id, "text": text}

@router.post("/{content_id}/review")
def review(content_id: int, req: ReviewRequest, db: Session = Depends(get_db)):
    content = db.query(Content).get(content_id)
    content.status = "approved" if req.approved else "rejected"
    db.commit()
    return {"status": content.status}
