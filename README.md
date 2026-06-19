# HealthNavigator

MVP прототип информационной системы мониторинга здоровья.

## Возможности

- Управление носимыми устройствами (CRUD)
- Сбор и хранение биометрических показателей (пульс, шаги, сон, давление)
- Дашборд с графиками и карточками показателей
- Дневник самочувствия (настроение, симптомы, заметки)
- Персональные рекомендации на основе данных

> Аутентификация (JWT) пропущена в MVP — используется демо-пользователь.

## Быстрый старт

```bash
cd HealthNavigator
python -m venv .venv

# Windows
.venv\Scripts\activate

# Linux/macOS
source .venv/bin/activate

pip install -r requirements.txt
uvicorn app.main:app --reload
```

Откройте в браузере:
- **Дашборд:** http://127.0.0.1:8000/
- **Устройства:** http://127.0.0.1:8000/devices
- **Дневник:** http://127.0.0.1:8000/diary
- **Swagger API:** http://127.0.0.1:8000/docs

## Структура проекта

```
HealthNavigator/
├── app/
│   ├── main.py              # Точка входа FastAPI
│   ├── config.py            # Настройки (SQLite / PostgreSQL)
│   ├── database.py          # SQLAlchemy engine и сессии
│   ├── dependencies.py      # Демо-пользователь
│   ├── models/              # ORM-модели (ER-диаграмма)
│   ├── schemas/             # Pydantic-схемы
│   ├── routers/             # API-модули
│   │   ├── auth.py          # Заглушка (демо-пользователь)
│   │   ├── devices.py
│   │   ├── metrics.py
│   │   ├── diary.py
│   │   ├── recommendations.py
│   │   └── dashboard.py
│   ├── services/            # Бизнес-логика, seed-данные
│   └── templates/           # Jinja2 HTML-шаблоны
├── static/css/              # Стили
└── requirements.txt
```

## API-модули

| Модуль | Префикс | Описание |
|--------|---------|----------|
| auth | `/api/auth` | Демо-пользователь (`GET /me`) |
| devices | `/api/devices` | CRUD устройств |
| metrics | `/api/metrics` | CRUD показателей |
| diary | `/api/diary` | CRUD дневника |
| recommendations | `/api/recommendations` | Рекомендации + генерация |
| dashboard | `/api/dashboard` | Агрегированные данные |

## Переход на PostgreSQL

Измените `DATABASE_URL` в `.env`:

```
DATABASE_URL=postgresql://user:password@localhost/healthnavigator
```

И установите `psycopg2-binary`.

## ER-диаграмма

```
users ──┬── devices ── metrics
        ├── metrics
        ├── diary_entries
        └── recommendations
```
