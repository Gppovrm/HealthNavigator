from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies import get_demo_user
from app.models import DiaryEntry
from app.schemas.diary import DiaryEntryCreate, DiaryEntryRead

router = APIRouter(prefix="/diary", tags=["diary"])


@router.get("/", response_model=list[DiaryEntryRead])
def list_diary_entries(db: Session = Depends(get_db)):
    user = get_demo_user(db)
    return db.query(DiaryEntry).filter(DiaryEntry.user_id == user.id).order_by(DiaryEntry.created_at.desc()).all()


@router.post("/", response_model=DiaryEntryRead, status_code=status.HTTP_201_CREATED)
def create_diary_entry(payload: DiaryEntryCreate, db: Session = Depends(get_db)):
    user = get_demo_user(db)
    entry = DiaryEntry(
        user_id=user.id,
        mood=payload.mood.value,
        symptoms=payload.symptoms,
        notes=payload.notes,
    )
    db.add(entry)
    db.commit()
    db.refresh(entry)
    return entry


@router.delete("/{entry_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_diary_entry(entry_id: int, db: Session = Depends(get_db)):
    user = get_demo_user(db)
    entry = db.query(DiaryEntry).filter(DiaryEntry.id == entry_id, DiaryEntry.user_id == user.id).first()
    if not entry:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Entry not found")
    db.delete(entry)
    db.commit()