from fastapi import APIRouter
from ..models import CompanyBrief

router = APIRouter()

@router.post("/campaign/create")
def create_campaign(company: CompanyBrief):
    return {
        "message": "Campaign created",
        "company": company
    }

