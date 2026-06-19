from datetime import datetime, timezone

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies import get_demo_user
from app.models import Device, Metric
from app.schemas.metric import MetricCreate, MetricRead

router = APIRouter(prefix="/metrics", tags=["metrics"])


@router.get("/", response_model=list[MetricRead], summary="Список показателей")
def list_metrics(
        metric_type: str | None = Query(None, description="Фильтр по типу показателя"),
        limit: int = Query(50, ge=1, le=200),
        db: Session = Depends(get_db),
):
    user = get_demo_user(db)
    query = db.query(Metric).filter(Metric.user_id == user.id)
    if metric_type:
        query = query.filter(Metric.metric_type == metric_type)
    return query.order_by(Metric.recorded_at.desc()).limit(limit).all()


@router.post("/", response_model=MetricRead, status_code=status.HTTP_201_CREATED, summary="Добавить показатель")
def create_metric(payload: MetricCreate, db: Session = Depends(get_db)):
    user = get_demo_user(db)

    if payload.device_id:
        device = (
            db.query(Device)
            .filter(Device.id == payload.device_id, Device.user_id == user.id)
            .first()
        )
        if not device:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Устройство не найдено")

    metric = Metric(
        user_id=user.id,
        device_id=payload.device_id,
        metric_type=payload.metric_type.value,
        value=payload.value,
        value_secondary=payload.value_secondary,
        unit=payload.unit,
        recorded_at=payload.recorded_at or datetime.now(timezone.utc),
    )
    db.add(metric)
    db.commit()
    db.refresh(metric)
    return metric


@router.get("/{metric_id}", response_model=MetricRead, summary="Получить показатель")
def get_metric(metric_id: int, db: Session = Depends(get_db)):
    user = get_demo_user(db)
    metric = db.query(Metric).filter(Metric.id == metric_id, Metric.user_id == user.id).first()
    if not metric:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Показатель не найден")
    return metric


@router.delete("/{metric_id}", status_code=status.HTTP_204_NO_CONTENT, summary="Удалить показатель")
def delete_metric(metric_id: int, db: Session = Depends(get_db)):
    user = get_demo_user(db)
    metric = db.query(Metric).filter(Metric.id == metric_id, Metric.user_id == user.id).first()
    if not metric:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Показатель не найден")
    db.delete(metric)
    db.commit()


@router.post("/generate", summary="Сгенерировать случайные показатели", operation_id="generate_metrics")
def generate_random_metrics(db: Session = Depends(get_db)):
    import random
    from datetime import datetime, timedelta
    from app.models.metric import MetricType

    user = get_demo_user(db)

    # Получаем первое устройство пользователя
    device = db.query(Device).filter(Device.user_id == user.id).first()
    if not device:
        raise HTTPException(status_code=404, detail="Устройство не найдено")

    generated = []

    # Генерируем показатели за последние 7 дней (по одному на день)
    for day in range(7, -1, -1):
        date = datetime.now() - timedelta(days=day)

        # Пульс: 60-90
        heart_rate = random.randint(60, 90)
        metric = Metric(
            user_id=user.id,
            device_id=device.id,
            metric_type=MetricType.HEART_RATE.value,
            value=heart_rate,
            unit="bpm",
            recorded_at=date.replace(hour=random.randint(8, 20), minute=random.randint(0, 59))
        )
        db.add(metric)
        generated.append(metric)

        # Шаги: 5000-12000
        steps = random.randint(5000, 12000)
        metric = Metric(
            user_id=user.id,
            device_id=device.id,
            metric_type=MetricType.STEPS.value,
            value=steps,
            unit="steps",
            recorded_at=date.replace(hour=random.randint(20, 23), minute=random.randint(0, 59))
        )
        db.add(metric)
        generated.append(metric)

        # Сон: 6-8.5 часов
        sleep = round(random.uniform(6.0, 8.5), 1)
        metric = Metric(
            user_id=user.id,
            device_id=device.id,
            metric_type=MetricType.SLEEP.value,
            value=sleep,
            unit="hours",
            recorded_at=date.replace(hour=random.randint(6, 8), minute=random.randint(0, 59))
        )
        db.add(metric)
        generated.append(metric)

        # Давление: систолическое 110-135, диастолическое 70-85
        systolic = random.randint(110, 135)
        diastolic = random.randint(70, 85)
        metric = Metric(
            user_id=user.id,
            device_id=device.id,
            metric_type=MetricType.BLOOD_PRESSURE.value,
            value=systolic,
            value_secondary=diastolic,
            unit="mmHg",
            recorded_at=date.replace(hour=random.randint(7, 9), minute=random.randint(0, 59))
        )
        db.add(metric)
        generated.append(metric)

    db.commit()

    return {
        "status": "success",
        "generated": len(generated),
        "message": f"Сгенерировано {len(generated)} показателей за 7 дней"
    }


@router.post("/generate", summary="Сгенерировать случайные показатели")
def generate_random_metrics(db: Session = Depends(get_db)):
    import random
    from datetime import datetime, timedelta
    from app.models.metric import MetricType

    user = get_demo_user(db)
    device = db.query(Device).filter(Device.user_id == user.id).first()
    if not device:
        raise HTTPException(status_code=404, detail="Устройство не найдено")

    generated = []
    for day in range(7, -1, -1):
        date = datetime.now() - timedelta(days=day)
        heart_rate = random.randint(60, 90)
        metric = Metric(
            user_id=user.id,
            device_id=device.id,
            metric_type=MetricType.HEART_RATE.value,
            value=heart_rate,
            unit="bpm",
            recorded_at=date.replace(hour=random.randint(8, 20), minute=random.randint(0, 59))
        )
        db.add(metric)
        generated.append(metric)
        steps = random.randint(5000, 12000)
        metric = Metric(
            user_id=user.id,
            device_id=device.id,
            metric_type=MetricType.STEPS.value,
            value=steps,
            unit="steps",
            recorded_at=date.replace(hour=random.randint(20, 23), minute=random.randint(0, 59))
        )
        db.add(metric)
        generated.append(metric)
        sleep = round(random.uniform(6.0, 8.5), 1)
        metric = Metric(
            user_id=user.id,
            device_id=device.id,
            metric_type=MetricType.SLEEP.value,
            value=sleep,
            unit="hours",
            recorded_at=date.replace(hour=random.randint(6, 8), minute=random.randint(0, 59))
        )
        db.add(metric)
        generated.append(metric)
        systolic = random.randint(110, 135)
        diastolic = random.randint(70, 85)
        metric = Metric(
            user_id=user.id,
            device_id=device.id,
            metric_type=MetricType.BLOOD_PRESSURE.value,
            value=systolic,
            value_secondary=diastolic,
            unit="mmHg",
            recorded_at=date.replace(hour=random.randint(7, 9), minute=random.randint(0, 59))
        )
        db.add(metric)
        generated.append(metric)

    db.commit()
    return {"status": "success", "generated": len(generated),
            "message": f"Сгенерировано {len(generated)} показателей за 7 дней"}