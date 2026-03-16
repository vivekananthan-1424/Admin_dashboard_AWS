import os
from flask import Flask
from flask_login import LoginManager
from config import Config
from models import db, User
from routes import main

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

app = Flask(
    __name__,
    template_folder=os.path.join(BASE_DIR, "../templates"),
    static_folder=os.path.join(BASE_DIR, "static")
)

app.config.from_object(Config)

db.init_app(app)

# Flask Login Setup
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = "main.login"


@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


app.register_blueprint(main)

with app.app_context():
    db.create_all()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)