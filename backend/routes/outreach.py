from fastapi import APIRouter

router = APIRouter()

@router.post("/outreach/draft")
def draft_outreach(persona: str):
    return {
        "linkedin_dm": f"Hi {persona}, would love to connect!",
        "email": "Sharing a quick idea that may help you."
    }
