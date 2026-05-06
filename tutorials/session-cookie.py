from flask import Flask, request, make_response, render_template, redirect, url_for, session

app = Flask(__name__, template_folder="templates")
app.secret_key = "SOME_KEY"

@app.route("/")
def index():

  return render_template("session-cookies.html", message="")

@app.route("/set_data")
def set_data():
  session["name"] = "Mike"
  session["other"] = "John"

  return render_template("session-cookies.html", message="Session data set")


@app.route("/get_data")
def get_data():
  name = session["name"]
  other = session["other"]

  return render_template("session-cookies.html", message=f"{name} {other}")

@app.route("/clear_session")
def clear_session():
  # session.pop("name")
  # session.pop("other")
  session.clear()

  return render_template("session-cookies.html", message="Session cleared")


@app.route("/set_cookie")
def set_cookie():
  response = make_response(render_template("session-cookies.html", message="Cookie set"))
  response.set_cookie("cookie_name", "cookie_value")

  return response

@app.route("/get_cookie")
def get_cookie():
  name = request.cookies.get("cookie_name")
  return render_template("session-cookies.html", message=name)

@app.route("/clear_cookie")
def clear_cookie():
  response = make_response(render_template("session-cookies.html", message="Cookie cleared"))
  response.delete_cookie("cookie_name")
  
  return response

if __name__ == "__main__":
  app.run(host="0.0.0.0", port="5555", debug=True)