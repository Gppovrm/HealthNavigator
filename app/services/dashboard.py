from datetime import datetime, timedelta, timezone

from sqlalchemy import func
from sqlalchemy.orm import Session

from app.models import DiaryEntry, Metric, MetricType, User
from app.schemas.dashboard import ChartPoint, DashboardResponse
from app.schemas.metric import MetricSummary


def _latest_metric(db: Session, user_id: int, metric_type: str) -> Metric | None:
    return (
        db.query(Metric)
        .filter(Metric.user_id == user_id, Metric.metric_type == metric_type)
        .order_by(Metric.recorded_at.desc())
        .first()
    )


def _avg_7d(db: Session, user_id: int, metric_type: str) -> float | None:
    since = datetime.now(timezone.utc) - timedelta(days=7)
    return (
        db.query(func.avg(Metric.value))
        .filter(
            Metric.user_id == user_id,
            Metric.metric_type == metric_type,
            Metric.recorded_at >= since,
        )
        .scalar()
    )


def build_dashboard(db: Session, user: User) -> DashboardResponse:
    metric_types = [
        MetricType.HEART_RATE.value,
        MetricType.STEPS.value,
        MetricType.SLEEP.value,
        MetricType.BLOOD_PRESSURE.value,
    ]

    summaries: list[MetricSummary] = []
    for mtype in metric_types:
        latest = _latest_metric(db, user.id, mtype)
        if latest:
            summaries.append(
                MetricSummary(
                    metric_type=mtype,
                    latest_value=latest.value,
                    latest_secondary=latest.value_secondary,
                    unit=latest.unit,
                    recorded_at=latest.recorded_at,
                    avg_7d=_avg_7d(db, user.id, mtype),
                )
            )

    recent_metrics = (
        db.query(Metric)
        .filter(Metric.user_id == user.id)
        .order_by(Metric.recorded_at.desc())
        .limit(20)
        .all()
    )

    recent_diary = (
        db.query(DiaryEntry)
        .filter(DiaryEntry.user_id == user.id)
        .order_by(DiaryEntry.created_at.desc())
        .limit(5)
        .all()
    )

    from app.models import Recommendation

    recommendations = (
        db.query(Recommendation)
        .filter(Recommendation.user_id == user.id)
        .order_by(Recommendation.created_at.desc())
        .limit(5)
        .all()
    )

    since = datetime.now(timezone.utc) - timedelta(days=7)
    chart_data: dict[str, list[ChartPoint]] = {}
    for mtype in metric_types:
        rows = (
            db.query(Metric)
            .filter(
                Metric.user_id == user.id,
                Metric.metric_type == mtype,
                Metric.recorded_at >= since,
            )
            .order_by(Metric.recorded_at.asc())
            .all()
        )
        chart_data[mtype] = [
            ChartPoint(
                date=m.recorded_at.strftime("%d.%m"),
                value=m.value,
                value_secondary=m.value_secondary,
            )
            for m in rows
        ]

    return DashboardResponse(
        user_name=user.name,
        summaries=summaries,
        recent_metrics=recent_metrics,
        recent_diary=recent_diary,
        recommendations=recommendations,
        chart_data=chart_data,
    )
