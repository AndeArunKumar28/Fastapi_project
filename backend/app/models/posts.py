import uuid
from sqlalchemy import Column, String, Integer, Boolean, DateTime
from app.database.database import Base
from datetime import datetime

def generate_post_id():
    return f"postid_{uuid.uuid4().hex[:6]}"

class Posts(Base):
    __tablename__ = "posts"

    id=Column(String(13),primary_key=True,index=True,default=generate_post_id)
    title=Column(String,nullable=False)
    content=Column(String,nullable=False)
    journal=Column(String,nullable=False)
    published_year = Column(Integer,nullable=False)
    good_content = Column(Boolean, default=True)
    created_at = Column(DateTime,default=datetime.utcnow())