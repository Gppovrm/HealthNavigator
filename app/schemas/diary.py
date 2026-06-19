from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field

from app.models.diary import Mood


class DiaryEntryCreate(BaseModel):
    mood: Mood
    symptoms: str | None = Field(None, max_length=500)
    notes: str | None = None


class DiaryEntryUpdate(BaseModel):
    mood: Mood | None = None
    symptoms: str | None = Field(None, max_length=500)
    notes: str | None = None


class DiaryEntryRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    mood: str
    symptoms: str | None
    notes: str | None
    created_at: datetime
