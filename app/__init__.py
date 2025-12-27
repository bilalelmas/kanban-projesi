from flask import Flask
from config import Config
from .models import db

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)
    
    db.init_app(app)
    
    # API Blueprint'i kaydet
    from .routes import api as api_blueprint
    app.register_blueprint(api_blueprint, url_prefix='/api')
    
    # WEB (main) Blueprint'i kaydet
    from .main_routes import main as main_blueprint
    app.register_blueprint(main_blueprint)
    
    return app

