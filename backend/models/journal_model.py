from sqlalchemy import Column, Integer, String, Text, DateTime
from datetime import datetime
from database import Base


class JournalEntry(Base):
    __tablename__ = "journal_entries"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(String)
    ambience = Column(String)
    text = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)