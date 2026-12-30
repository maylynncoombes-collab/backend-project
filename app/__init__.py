from flask import Flask
from .extensions import db, migrate
from .config import config_by_name


def create_app(config_name="development"):
    app = Flask(__name__)

    # Load configuration class based on config_name
    config_class = config_by_name.get(config_name, config_by_name["development"])
    app.config.from_object(config_class)
    print("CONFIG_NAME:", config_name)
    print("JWT_SECRET:", app.config["JWT_SECRET"])
    print("SQLALCHEMY_DATABASE_URI:", app.config["SQLALCHEMY_DATABASE_URI"])
    
    # Initialize extensions
    db.init_app(app)
    migrate.init_app(app, db)

    # Register blueprints
    from .main import main_bp
    app.register_blueprint(main_bp)

    return app