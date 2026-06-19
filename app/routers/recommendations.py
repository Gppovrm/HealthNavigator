from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies import get_demo_user
from app.models import Recommendation
from app.schemas.recommendation import RecommendationRead, RecommendationUpdate
from app.services.recommendations import generate_recommendations

router = APIRouter(prefix="/recommendations", tags=["recommendations"])


@router.get("/", response_model=list[RecommendationRead], summary="Список рекомендаций")
def list_recommendations(db: Session = Depends(get_db)):
    user = get_demo_user(db)
    return (
        db.query(Recommendation)
        .filter(Recommendation.user_id == user.id)
        .order_by(Recommendation.created_at.desc())
        .all()
    )


@router.post("/generate", response_model=list[RecommendationRead], summary="Сгенерировать рекомендации")
def generate_user_recommendations(db: Session = Depends(get_db)):
    user = get_demo_user(db)
    return generate_recommendations(db, user.id)


@router.patch("/{rec_id}", response_model=RecommendationRead, summary="Отметить как прочитанную")
def update_recommendation(rec_id: int, payload: RecommendationUpdate, db: Session = Depends(get_db)):
    user = get_demo_user(db)
    rec = (
        db.query(Recommendation)
        .filter(Recommendation.id == rec_id, Recommendation.user_id == user.id)
        .first()
    )
    if not rec:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Рекомендация не найдена")
    rec.is_read = payload.is_read
    db.commit()
    db.refresh(rec)
    return rec