"""Flask application factory."""
from pathlib import Path
from flask import Flask, redirect, request, url_for
from app.config import Config
from app.controllers import register_blueprints
from app.extensions import csrf,db,login_manager,migrate
from flask_login import current_user

def create_app(test_config=None):
 app=Flask(__name__,instance_relative_config=True,template_folder='templates',static_folder='static')
 Path(app.instance_path).mkdir(parents=True,exist_ok=True)
 app.config.from_object(Config)
 if test_config:app.config.update(test_config)
 db.init_app(app)
 from app import models
 migrate.init_app(app,db)
 login_manager.login_view=app.config['LOGIN_VIEW'];login_manager.login_message=app.config['LOGIN_MESSAGE'];login_manager.login_message_category=app.config['LOGIN_MESSAGE_CATEGORY']
 login_manager.init_app(app)
 csrf.init_app(app)
 register_blueprints(app);register_error_handlers(app)
 from app.seed_person1 import register_seed_command
 register_seed_command(app)
 from app.seed_auth import register_auth_commands
 register_auth_commands(app)
 @app.before_request
 def protect_application():
  endpoint=request.endpoint or ''
  if endpoint in ('auth.login','static','main.health_check') or endpoint.startswith('static'):
   return None
  if not current_user.is_authenticated:
   return redirect(url_for('auth.login',next=request.full_path))
 return app

def register_error_handlers(app):
 @app.errorhandler(404)
 def not_found(_):return {'error':'not_found','message':'Không tìm thấy tài nguyên.'},404
 @app.errorhandler(403)
 def forbidden(_):return {'error':'forbidden','message':'Bạn không có quyền thực hiện thao tác này.'},403
 @app.errorhandler(500)
 def server_error(_):return {'error':'internal_server_error','message':'Đã xảy ra lỗi nội bộ.'},500
