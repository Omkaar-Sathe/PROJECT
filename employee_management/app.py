from flask import Flask
from flask_jwt_extended import JWTManager
from models import db
from config import Config
from routes import employee_bp
from auth import auth_bp

app = Flask(_name_)
app.config.from_object(Config)

db.init_app(app)
jwt = JWTManager(app)

app.register_blueprint(auth_bp, url_prefix="/api/auth")
app.register_blueprint(employee_bp, url_prefix="/api")

with app.app_context():
    db.create_all()

if _name_ == "_main_":
    app.run(debug=True)