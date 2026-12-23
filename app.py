from flask import Flask, render_template, request
import os
from werkzeug.utils import secure_filename
from model import generator

app = Flask(__name__)

UPLOAD_FOLDER = "static/uploads"
OUTPUT_FOLDER = "static/outputs"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
app.config["OUTPUT_FOLDER"] = OUTPUT_FOLDER


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/generate", methods=["POST"])
def generate():

    if "audio" not in request.files:
        return "No audio file uploaded"

    audio = request.files["audio"]

    if audio.filename == "":
        return "Please choose an audio file"

    filename = secure_filename(audio.filename)

    audio_path = os.path.join(
        app.config["UPLOAD_FOLDER"],
        filename
    )

    audio.save(audio_path)

    output_path = os.path.join(
        app.config["OUTPUT_FOLDER"],
        "generated_sketch.png"
    )

    result = generator.generate(
        audio_path,
        output_path
    )

    return render_template(
        "index.html",
        recognized_text=result["text"],
        sketch=result["image"]
    )


if __name__ == "__main__":
    app.run(debug=True)
