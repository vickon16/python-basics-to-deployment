from flask import Flask, request, make_response, render_template, redirect, url_for

app = Flask(__name__, template_folder="templates")

@app.route("/index")
def index():
  myList = [10, 20, 30, 40, 50]

  return render_template("index.html", myList=myList)

@app.route("/other")
def other():
  someText = "Hello world"
  return render_template("other.html", someText=someText)

@app.route("/redirect_endpoint/<name>")
def redirect_endpoint(name):
  return redirect(url_for(name))

@app.template_filter("reverse_string")
def reverse_string(s):
  return s[::-1]

@app.template_filter("repeat")
def repeat(s, times=2):
  return s * times

@app.template_filter("alternate_cases")
def alternate_cases(s):
  return "".join(c.upper() if i % 2 == 0 else c.lower() for i, c in enumerate(s))

if __name__ == "__main__":
  app.run(host="0.0.0.0", port="5555", debug=True)