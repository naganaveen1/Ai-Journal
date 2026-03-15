from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional

class JournalCreate(BaseModel):
    userId: str = Field(..., min_length=1, description="The ID of the user creating the entry")
    ambience: str = Field(..., description="The context or setting of the journal entry (e.g. forest, ocean)")
    text: str = Field(..., min_length=5, description="The actual text content of the journal entry")
class JournalResponse(BaseModel):
    id: int
    user_id: str
    ambience: str
    text: str
    created_at: datetime

    class Config:
        orm_mode = True