from datetime import datetime, timedelta, timezone
from app.models import Device, DiaryEntry, Metric, Recommendation, User
from app.models.device import DeviceStatus, DeviceType
from app.models.diary import Mood
from app.models.metric import MetricType  # <--- добавьте эту строку
from sqlalchemy.orm import Session

from app.config import settings
from app.models import (
    Device,
    DeviceStatus,
    DeviceType,
    DiaryEntry,
    Metric,
    MetricType,
    Mood,
    Recommendation,
    User,
)


def seed_database(db: Session) -> None:
    user = db.get(User, settings.demo_user_id)
    if user:
        if user.email != settings.demo_user_email:
            user.email = settings.demo_user_email
            db.commit()
        return

    user = User(
        id=settings.demo_user_id,
        name=settings.demo_user_name,
        email=settings.demo_user_email,
    )
    db.add(user)
    db.flush()

    devices = [
        Device(
            user_id=user.id,
            name="Apple Watch Series 9",
            device_type=DeviceType.SMARTWATCH.value,
            status=DeviceStatus.CONNECTED.value,
        ),
        Device(
            user_id=user.id,
            name="Fitbit Charge 6",
            device_type=DeviceType.FITNESS_BAND.value,
            status=DeviceStatus.CONNECTED.value,
        ),
        Device(
            user_id=user.id,
            name="Omron M7",
            device_type=DeviceType.BLOOD_PRESSURE_MONITOR.value,
            status=DeviceStatus.DISCONNECTED.value,
        ),
    ]
    db.add_all(devices)
    db.flush()

    now = datetime.now(timezone.utc)
    metrics: list[Metric] = []

    for day_offset in range(7, -1, -1):
        recorded_at = now - timedelta(days=day_offset)
        metrics.extend(
            [
                Metric(
                    user_id=user.id,
                    device_id=devices[0].id,
                    metric_type=MetricType.HEART_RATE.value,
                    value=68 + (day_offset % 5) * 3,
                    unit="bpm",
                    recorded_at=recorded_at,
                ),
                Metric(
                    user_id=user.id,
                    device_id=devices[1].id,
                    metric_type=MetricType.STEPS.value,
                    value=6500 + day_offset * 420,
                    unit="steps",
                    recorded_at=recorded_at,
                ),
                Metric(
                    user_id=user.id,
                    device_id=devices[0].id,
                    metric_type=MetricType.SLEEP.value,
                    value=6.5 + (day_offset % 3) * 0.5,
                    unit="hours",
                    recorded_at=recorded_at,
                ),
                Metric(
                    user_id=user.id,
                    device_id=devices[2].id,
                    metric_type=MetricType.BLOOD_PRESSURE.value,
                    value=118 + (day_offset % 4),
                    value_secondary=76 + (day_offset % 3),
                    unit="mmHg",
                    recorded_at=recorded_at,
                ),
            ]
        )

    db.add_all(metrics)

    diary_entries = [
        DiaryEntry(
            user_id=user.id,
            mood=Mood.GOOD.value,
            symptoms="Лёгкая усталость",
            notes="Хорошо выспался, немного устал после тренировки.",
            created_at=now - timedelta(days=2),
        ),
        DiaryEntry(
            user_id=user.id,
            mood=Mood.NEUTRAL.value,
            symptoms="Головная боль",
            notes="Рабочий день был напряжённым.",
            created_at=now - timedelta(days=1),
        ),
        DiaryEntry(
            user_id=user.id,
            mood=Mood.EXCELLENT.value,
            symptoms=None,
            notes="Отличное самочувствие, много прогулок.",
            created_at=now,
        ),
    ]
    db.add_all(diary_entries)

    recommendations = [
        Recommendation(
            user_id=user.id,
            title="Увеличьте физическую активность",
            description="Ваша средняя дневная активность ниже рекомендуемой нормы. "
            "Попробуйте добавить 20–30 минут ходьбы после обеда.",
            category="activity",
        ),
        Recommendation(
            user_id=user.id,
            title="Следите за качеством сна",
            description="Средняя продолжительность сна за неделю — 7 часов. "
            "Старайтесь ложиться спать в одно и то же время.",
            category="sleep",
        ),
        Recommendation(
            user_id=user.id,
            title="Контроль артериального давления",
            description="Показатели давления в пределах нормы. "
            "Продолжайте регулярные измерения утром и вечером.",
            category="cardiovascular",
        ),
    ]
    db.add_all(recommendations)
    db.commit()
