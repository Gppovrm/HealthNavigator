from sqlalchemy import func
from sqlalchemy.orm import Session

from app.models import DiaryEntry, Metric, Recommendation
from app.models.metric import MetricType


def generate_recommendations(db: Session, user_id: int) -> list[Recommendation]:
    """Генерирует персональные рекомендации на основе последних показателей."""
    new_recommendations: list[Recommendation] = []

    avg_steps = (
        db.query(func.avg(Metric.value))
        .filter(Metric.user_id == user_id, Metric.metric_type == MetricType.STEPS.value)
        .scalar()
    )
    if avg_steps and avg_steps < 8000:
        new_recommendations.append(
            Recommendation(
                user_id=user_id,
                title="Больше движения в течение дня",
                description=f"Среднее количество шагов — {int(avg_steps)}. "
                "Рекомендуемая норма — 8000+ шагов в день.",
                category="activity",
            )
        )

    avg_sleep = (
        db.query(func.avg(Metric.value))
        .filter(Metric.user_id == user_id, Metric.metric_type == MetricType.SLEEP.value)
        .scalar()
    )
    if avg_sleep and avg_sleep < 7:
        new_recommendations.append(
            Recommendation(
                user_id=user_id,
                title="Недостаточный сон",
                description=f"Средняя продолжительность сна — {avg_sleep:.1f} ч. "
                "Рекомендуется спать не менее 7–8 часов.",
                category="sleep",
            )
        )

    latest_mood = (
        db.query(DiaryEntry)
        .filter(DiaryEntry.user_id == user_id)
        .order_by(DiaryEntry.created_at.desc())
        .first()
    )
    if latest_mood and latest_mood.mood in ("bad", "terrible"):
        new_recommendations.append(
            Recommendation(
                user_id=user_id,
                title="Обратите внимание на самочувствие",
                description="Последняя запись в дневнике указывает на плохое настроение. "
                "Рекомендуем отдых и консультацию со специалистом при сохранении симптомов.",
                category="wellness",
            )
        )

    if new_recommendations:
        db.add_all(new_recommendations)
        db.commit()
        for rec in new_recommendations:
            db.refresh(rec)

    return new_recommendations