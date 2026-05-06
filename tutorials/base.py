from flask import Flask, request, make_response

app = Flask(__name__)

@app.get("/")
def index():
  return "Hello world"

@app.get("/add/<int:number1>/<int:number2>")
def add(number1, number2):
  return f"{number1} + {number2} = {number1 + number2}"

@app.route("/hello", methods=["GET", "POST", "PUT"])
def hello():
  response = make_response()
  response.status_code = 202
  response.headers["content-type"] = "application/json"
  response.data = "Hey"
  response.headers['X-Parachutes'] = 'parachutes are cool'

  if request.method == "GET":
    return "Hey from GET", 201
  elif request.method == "POST":
    return "Hey from Post"
  elif request.method == "PUT":
    return response
  return "Hey"

@app.get("/handle-params")
def handleParams():
  greeting = request.args.get("greeting")

  if greeting is None:
    return "No greeting for you today"

  return f"Greeting {greeting}"

if __name__ == "__main__":
  app.run(host="0.0.0.0", port="5555", debug=True)