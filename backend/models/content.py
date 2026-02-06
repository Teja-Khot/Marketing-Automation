from sqlalchemy import Column, Integer, String, Text
from backend.database import Base

class Content(Base):
    __tablename__ = "contents"

    id = Column(Integer, primary_key=True, index=True)
    topic = Column(String)
    icp = Column(String)
    tone = Column(String)
    text = Column(Text)
    status = Column(String, default="pending_review")
