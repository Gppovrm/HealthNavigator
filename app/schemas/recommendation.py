from datetime import datetime

from pydantic import BaseModel, ConfigDict


class RecommendationRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    title: str
    description: str
    category: str
    is_read: bool
    created_at: datetime


class RecommendationUpdate(BaseModel):
    is_read: bool
