from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
import os
import uuid

# Matchering import (AI mastering library)
import matchering as mg

app = Flask(__name__)
CORS(app)

UPLOAD_FOLDER = "uploads"
OUTPUT_FOLDER = "outputs"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

@app.route("/")
def home():
    return {"status": "AI Mastering API Running"}

@app.route("/api/master", methods=["POST"])
def master_audio():
    if "file" not in request.files:
        return jsonify({"error": "No file uploaded"}), 400

    file = request.files["file"]
    uid = str(uuid.uuid4())

    input_path = os.path.join(UPLOAD_FOLDER, uid + "_" + file.filename)
    output_path = os.path.join(OUTPUT_FOLDER, uid + "_master.wav")

    file.save(input_path)

    try:
        mg.process(
            target=input_path,
            reference=None,
            results=[mg.pcm24(output_path)]
        )

        return send_file(output_path, as_attachment=True)

    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
