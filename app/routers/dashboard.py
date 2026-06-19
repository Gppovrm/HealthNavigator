from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies import get_demo_user
from app.models import Device, DiaryEntry, Recommendation

router = APIRouter(prefix="/api/dashboard", tags=["dashboard"])


@router.get("/", summary="Данные для дашборда (JSON)")
def get_dashboard_data(db: Session = Depends(get_db)):
    user = get_demo_user(db)
    devices = db.query(Device).filter(Device.user_id == user.id).all()
    diary_entries = db.query(DiaryEntry).filter(DiaryEntry.user_id == user.id).order_by(
        DiaryEntry.created_at.desc()).limit(5).all()
    recommendations = db.query(Recommendation).filter(Recommendation.user_id == user.id).order_by(
        Recommendation.created_at.desc()).limit(5).all()

    return {
        "user": {"name": user.name, "email": user.email},
        "devices": [{"id": d.id, "name": d.name, "type": d.device_type, "status": d.status} for d in devices],
        "diary": [{"mood": e.mood, "symptoms": e.symptoms, "notes": e.notes, "date": e.created_at.isoformat()} for e in
                  diary_entries],
        "recommendations": [{"title": r.title, "description": r.description} for r in recommendations]
    }