from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.database import Base, SessionLocal, engine
from app.routers import auth, dashboard, devices, diary, metrics, pages, recommendations
from app.services.seed import seed_database


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        seed_database(db)
    finally:
        db.close()
    yield


app = FastAPI(
    title="HealthNavigator API",
    description="Информационная система мониторинга здоровья — MVP прототип",
    version="0.1.0",
    lifespan=lifespan,
)

static_dir = Path(__file__).parent.parent / "static"
if static_dir.exists():
    app.mount("/static", StaticFiles(directory=static_dir), name="static")

app.include_router(auth.router, prefix="/api")
app.include_router(devices.router, prefix="/api")
app.include_router(metrics.router, prefix="/api")
app.include_router(diary.router, prefix="/api")
app.include_router(recommendations.router, prefix="/api")
app.include_router(dashboard.router)  # API дашборда
app.include_router(pages.router)      # HTML страницы
