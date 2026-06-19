from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies import get_demo_user
from app.schemas.user import UserRead

router = APIRouter(prefix="/auth", tags=["auth"])


@router.get("/me", response_model=UserRead, summary="Текущий пользователь (демо)")
def get_current_user(db: Session = Depends(get_db)):
    """
    Аутентификация пропущена в MVP.
    Возвращает демо-пользователя для всех операций.
    """
    return get_demo_user(db)
