from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field

from app.models.metric import MetricType


class MetricCreate(BaseModel):
    metric_type: MetricType
    value: float = Field(..., gt=0)
    value_secondary: float | None = Field(None, gt=0)
    unit: str = Field(..., min_length=1, max_length=20)
    device_id: int | None = None
    recorded_at: datetime | None = None


class MetricRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    device_id: int | None
    metric_type: str
    value: float
    value_secondary: float | None
    unit: str
    recorded_at: datetime


class MetricSummary(BaseModel):
    metric_type: str
    latest_value: float
    latest_secondary: float | None = None
    unit: str
    recorded_at: datetime
    avg_7d: float | None = None
