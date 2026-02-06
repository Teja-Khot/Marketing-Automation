from sqlalchemy import Column, Integer, Text, String
from backend.database import Base

class Outreach(Base):
    __tablename__ = "outreach"

    id = Column(Integer, primary_key=True, index=True)
    content_id = Column(Integer)
    email_body = Column(Text)
    status = Column(String, default="pending_review")
