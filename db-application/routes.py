from flask import render_template, request, redirect, url_for
from models import Person, User
from flask_login import login_user, logout_user, current_user, login_required

def register_routes(app, db, bcrypt):

  @app.route("/dashboard")
  def dashboard():
    return render_template("dashboard.html")

  @app.route("/login", methods=["POST", "GET"])
  def login():
    if request.method == "GET":
      return render_template("login.html")
    
    elif request.method == "POST":
      email = request.form.get("email")
      password = request.form.get("password")

      user = User.query.filter_by(email=email).first()

      if not user:
        return "User not found"

      if not bcrypt.check_password_hash(user.password, password):
        return "Invalid password"

      login_user(user)
      return redirect(url_for("dashboard"))

  @app.route("/signup", methods=["POST", "GET"])
  def signup():
    if request.method == "GET":
      return render_template("signup.html")

    elif request.method == "POST":
      email = request.form.get("email")
      password = request.form.get("password")
      description = request.form.get("description")

      existing_user = User.query.filter_by(email=email).first()

      if existing_user:
        return "User already exists"

      hashed_password = bcrypt.generate_password_hash(password).decode("utf-8")

      new_user = User(
        email = email,
        password = hashed_password,
        role = "user",
        description = description
      )

      db.session.add(new_user)
      db.session.commit()

      login_user(new_user)

      return redirect(url_for("dashboard"))
  

  @app.route("/login/<id>")
  def login_by_id(id):
    user = User.query.get(id)
    if not user:
      return "User not found"

    
    login_user(user)
    return redirect(url_for("dashboard"))

  @app.route("/logout")
  @login_required
  def logout():
    logout_user()
    return redirect(url_for("dashboard"))


  @app.route("/secret")
  @login_required
  def secret():

    if current_user.role != "admin":
      return "You are not authorized to access this page"
    
    return "Hello secret"

