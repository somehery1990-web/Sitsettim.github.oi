from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from app.config import config_dict

db = SQLAlchemy()

def create_app(config_name='default'):
    app = Flask(__name__)
    app.config.from_object(config_dict[config_name])

    # Initialisation des extensions
    db.init_app(app)

    # Enregistrement des Blueprints
    from app.blueprints.main.routes import main_bp
    app.register_blueprint(main_bp)

    return app