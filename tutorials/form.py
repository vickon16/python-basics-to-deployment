from flask import Flask, request, make_response, render_template, Response, send_from_directory
import pandas as pd
import os
import uuid

app = Flask(__name__)

@app.route("/index", methods=["GET", "POST"])
def index():

  if request.method == "GET":
    return render_template("form.html")
  elif request.method == "POST":
    username = request.form.get("username")
    password = request.form.get("password")

    if not username or not password:
      return "Invalid inputs"


    return f"{username} {password}"
  return None

@app.route("/file_upload", methods=["POST"])
def file_upload():
  file = request.files.get("file")

  if not file:
    return "No file present"

  if file.content_type == "text/plain":
    return file.read().decode()

  elif file.content_type == "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet" or file.content_type == "application/vnd.ms-excel":
    dataframe = pd.read_excel(file)
    return dataframe.to_html()
  
  else:
    return "Invalid file"

@app.route("/convert_to_csv", methods=["POST"])
def convert_to_csv():
  file = request.files.get("file")

  if not file:
    return "No file present"

  if file.content_type != "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet" or file.content_type == "application/vnd.ms-excel":
    return "Not an excel file"

  dataframe = pd.read_excel(file)
  
  response = Response(
    dataframe.to_csv(),
    mimetype="text/csv",
    headers={
      "Content-Disposition": "attachment: filename=data.csv"
    }
  )

  return response

@app.route("/convert_to_csv_two", methods=["POST"])
def convert_to_csv_two():
  file = request.files.get("file")

  if not file:
    return "No file present"

  if file.content_type != "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet" or file.content_type == "application/vnd.ms-excel":
    return "Not an excel file"

  dataframe = pd.read_excel(file)
  
  if not os.path.exists("downloads"):
    os.makedirs("downloads")

  filename = f"{uuid.uuid4()}.csv"
  newPath = os.path.join("downloads", filename)

  dataframe.to_csv(newPath, index=False)

  return render_template("download.html", filename=filename)

@app.route("/download/<filename>", methods=["GET"])
def download(filename):
  return send_from_directory("downloads", filename, download_name="result.csv")


if __name__ == "__main__":
  app.run(host="0.0.0.0", port="5555", debug=True)