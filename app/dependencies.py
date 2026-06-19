from sqlalchemy.orm import Session

from app.models.user import User


def get_demo_user(db: Session) -> User:
    """Возвращает первого пользователя в БД или создаёт демо-пользователя"""
    user = db.query(User).first()
    if not user:
        user = User(
            name="Демо Пользователь",
            email="demo@healthnavigator.ru"
        )
        db.add(user)
        db.commit()
        db.refresh(user)
    return user