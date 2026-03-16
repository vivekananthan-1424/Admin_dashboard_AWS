import os

class Config:
    SECRET_KEY = "secret123"

    SQLALCHEMY_DATABASE_URI = os.getenv(
        "DATABASE_URL",
        "postgresql://postgres:admin123@localhost:5432/admin_dashboard"
    )

    SQLALCHEMY_TRACK_MODIFICATIONS = False