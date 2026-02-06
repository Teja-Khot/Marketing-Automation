from pydantic import BaseModel

class OutreachRequest(BaseModel):
    content_id: int
    persona: str
