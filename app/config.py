from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_name: str = "HealthNavigator"
    database_url: str = "sqlite:///./healthnavigator.db"
    demo_user_id: int = 1
    demo_user_name: str = "Демо-пользователь"
    demo_user_email: str = "demo@example.com"

    class Config:
        env_file = ".env"


settings = Settings()