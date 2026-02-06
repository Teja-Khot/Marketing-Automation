from fastapi import APIRouter
from backend.models import ContentRequest, ContentDraft

router = APIRouter()

@router.post("/content/generate")
def generate_content(req: ContentRequest):
    return ContentDraft(
        headline="Sample headline",
        body="Sample body",
        status="pending"
    )
