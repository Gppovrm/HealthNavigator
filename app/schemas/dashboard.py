from datetime import datetime

from pydantic import BaseModel

from app.schemas.diary import DiaryEntryRead
from app.schemas.metric import MetricRead, MetricSummary
from app.schemas.recommendation import RecommendationRead


class ChartPoint(BaseModel):
    date: str
    value: float
    value_secondary: float | None = None


class DashboardResponse(BaseModel):
    user_name: str
    summaries: list[MetricSummary]
    recent_metrics: list[MetricRead]
    recent_diary: list[DiaryEntryRead]
    recommendations: list[RecommendationRead]
    chart_data: dict[str, list[ChartPoint]]
