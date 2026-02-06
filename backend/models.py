from pydantic import BaseModel
from typing import List

class CompanyBrief(BaseModel):
    company_name: str
    product: str
    target_customer: str
    problem: str
    tone: str

class ContentRequest(BaseModel):
    topic: str
    content_type: str
    goal: str
    persona: str

class ContentDraft(BaseModel):
    headline: str
    body: str
    status: str = "pending"
