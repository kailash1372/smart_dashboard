from flask import Flask
from app.config import DevelopmentConfig
from app.extensions import db, login_manager, scheduler, migrate

def create_app():
    app = Flask(__name__)
    app.config.from_object(DevelopmentConfig)

    #initialize_extensions
    db.init_app(app)
    login_manager.init_app(app)
    scheduler.init_app(app)
    migrate.init_app(app, db)

    login_manager.login_view = "auth.login"

    from app import models

    #register blueprints
    from app.auth.routes import auth_bp
    from app.dashboard.routes import dashboard_bp
    from app.api.routes import api_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(api_bp, url_prefix = "/api")

    scheduler.start()

    return app