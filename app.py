from flask import Flask, render_template, request, jsonify
import base64, os
from datetime import datetime

app = Flask(__name__)

SAVE_FOLDER = os.path.join("static", "drawings")
os.makedirs(SAVE_FOLDER, exist_ok=True)
@app.route("/")
def index():
    edit_image = request.args.get("edit")
    return render_template("index.html", edit_image=edit_image)

@app.route("/gallery")
def gallery():
    drawings_path = os.path.join("static", "drawings")
    images = os.listdir(drawings_path)

    # Only image files
    images = [img for img in images if img.endswith(".png")]

    return render_template("gallery.html", images=images)
@app.route("/save", methods=["POST"])
def save():
    data = request.json
    image_data = data["image"]
    filename = data["filename"]

    image_data = image_data.split(",")[1]
    image_bytes = base64.b64decode(image_data)

    save_path = os.path.join("static/drawings", filename)

    with open(save_path, "wb") as f:
        f.write(image_bytes)

    return jsonify({"message": f"Saved as {filename}"})
@app.route("/edit/<filename>")
def edit(filename):
    return render_template("index.html", edit_image=filename)

if __name__ == "__main__":
    app.run(debug=True)
