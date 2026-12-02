"""Application factory và cấu hình vòng đời Flask."""

from pathlib import Path

from flask import Flask, redirect, request, url_for
from flask_login import current_user

from app.config import Config
from app.controllers import register_blueprints
from app.extensions import csrf, db, login_manager, migrate


def create_app(test_config=None):
    """Khởi tạo Flask app và gắn các extension/blueprint."""
    app = Flask(
        __name__,
        instance_relative_config=True,
        template_folder="templates",
        static_folder="static",
    )
    Path(app.instance_path).mkdir(parents=True, exist_ok=True)

    app.config.from_object(Config)
    if test_config:
        app.config.update(test_config)

    db.init_app(app)

    # Import toàn bộ model để SQLAlchemy/Alembic nhận diện metadata.
    from app import models  # noqa: F401

    migrate.init_app(app, db)

    login_manager.login_view = app.config["LOGIN_VIEW"]
    login_manager.login_message = app.config["LOGIN_MESSAGE"]
    login_manager.login_message_category = app.config[
        "LOGIN_MESSAGE_CATEGORY"
    ]
    login_manager.init_app(app)

    csrf.init_app(app)
    register_blueprints(app)
    register_error_handlers(app)

    from app.seed_person1 import register_seed_command
    from app.seed_auth import register_auth_commands

    register_seed_command(app)
    register_auth_commands(app)

    @app.before_request
    def protect_application():
        """Yêu cầu đăng nhập với các trang nghiệp vụ."""
        public_endpoints = {
            "auth.login",
            "main.home",
            "main.health_check",
        }
        endpoint = request.endpoint or ""

        if endpoint in public_endpoints or endpoint == "static":
            return None

        if not current_user.is_authenticated:
            return redirect(
                url_for("auth.login", next=request.full_path)
            )

        return None

    return app


def register_error_handlers(app):
    """Đăng ký response lỗi thống nhất."""
    @app.errorhandler(404)
    def not_found(_error):
        return {
            "error": "not_found",
            "message": "Không tìm thấy tài nguyên.",
        }, 404

    @app.errorhandler(403)
    def forbidden(_error):
        return {
            "error": "forbidden",
            "message": "Bạn không có quyền thực hiện thao tác này.",
        }, 403

    @app.errorhandler(500)
    def server_error(_error):
        return {
            "error": "internal_server_error",
            "message": "Đã xảy ra lỗi nội bộ.",
        }, 500
