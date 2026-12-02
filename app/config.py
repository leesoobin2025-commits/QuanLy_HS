"""Cấu hình tập trung của ứng dụng."""

import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent


class Config:
    """Cấu hình mặc định cho môi trường phát triển và triển khai."""

    SECRET_KEY = os.getenv(
        "FLASK_SECRET_KEY",
        "dev-only-change-this-secret-key",
    )

    # SQLite mặc định được Flask-SQLAlchemy lưu tại instance/school.db.
    SQLALCHEMY_DATABASE_URI = os.getenv(
        "DATABASE_URL",
        "sqlite:///school.db",
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"
    SESSION_COOKIE_SECURE = os.getenv("SESSION_COOKIE_SECURE", "0") == "1"

    WTF_CSRF_ENABLED = True

    HOST = os.getenv("FLASK_HOST", "127.0.0.1")
    PORT = int(os.getenv("FLASK_PORT", "5000"))
    DEBUG = os.getenv("FLASK_DEBUG", "0") == "1"

    LOGIN_VIEW = "auth.login"
    LOGIN_MESSAGE = "Vui lòng đăng nhập để tiếp tục."
    LOGIN_MESSAGE_CATEGORY = "warning"
