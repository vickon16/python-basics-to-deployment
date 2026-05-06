from app import db
from flask_login import UserMixin

class Person(db.Model):
  __tablename__ = "people"
  id = db.Column(db.Integer, primary_key=True)
  name = db.Column(db.Text, nullable=False)
  email = db.Column(db.Text, unique=True, nullable=False)
  age = db.Column(db.Integer)

  def __repr__(self):
    return f"<Person {self.name}>"

class User(db.Model, UserMixin):
  __tablename__ = "users"

  uid = db.Column(db.Integer, primary_key=True)
  email = db.Column(db.String(120), unique=True, nullable=False)
  password = db.Column(db.String(60), nullable=False)
  role = db.Column(db.String(20), nullable=False)
  description = db.Column(db.String, nullable=True)

  def __repr__(self):
    return f"<User {self.email}, Role: {self.role}>"

  def get_id(self):
    return self.uid
