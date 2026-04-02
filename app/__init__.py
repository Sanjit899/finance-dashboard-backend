from flask import Flask
from flask_cors import CORS
from app.utils.error_handler import register_error_handlers


def create_app():
    app = Flask(__name__)
    
    CORS(app)

    # =========================
    # ✅ DB INIT
    # =========================
    from app.config import db

    # =========================
    # ✅ REGISTER ERROR HANDLERS
    # =========================
    register_error_handlers(app)

    # =========================
    # ✅ REGISTER BLUEPRINTS
    # =========================
    
    from app.routes.auth_routes import auth_bp
    app.register_blueprint(auth_bp)

    from app.routes.test_routes import test_bp
    app.register_blueprint(test_bp)

    from app.routes.user_routes import user_bp
    app.register_blueprint(user_bp)

    from app.routes.finance_routes import finance_bp
    app.register_blueprint(finance_bp)

    from app.routes.dashboard_routes import dashboard_bp
    app.register_blueprint(dashboard_bp)

    return app