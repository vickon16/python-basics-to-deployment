from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_login import LoginManager
from flask_bcrypt import Bcrypt

# initialize db
db = SQLAlchemy()

def create_app():
  app = Flask(__name__, template_folder="templates")
  app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///./testdb.db"

  app.secret_key = "[ENCRYPTION_KEY]"



  # initialize db with app
  db.init_app(app)

  login_manager = LoginManager()
  login_manager.init_app(app)

  from models import User

  @login_manager.user_loader
  def load_user(user_id):
    return User.query.get(int(user_id))

  bcrypt = Bcrypt(app)

  # imports later on
  from routes import register_routes
  register_routes(app, db, bcrypt)

  # migrate
  migrate = Migrate(app, db)

  return app


