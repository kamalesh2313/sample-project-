import os
from flask import Flask, request, send_file
from werkzeug.utils import secure_filename

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024

@app.route("/")
def home():
    return send_file("form.html")

@app.route("/upload", methods=["POST"])
def upload():
    file = request.files.get("file")

    if not file or not file.filename:
        return "Please select a file", 400

    filename = secure_filename(file.filename)

    if not filename:
        return "Invalid filename", 400

    file.save(os.path.join(UPLOAD_FOLDER, filename))

    return "File uploaded successfully!"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
