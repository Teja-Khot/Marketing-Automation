from pydantic import BaseModel

class ContentRequest(BaseModel):
    topic: str
    icp: str
    tone: str

class ReviewRequest(BaseModel):
    approved: bool
