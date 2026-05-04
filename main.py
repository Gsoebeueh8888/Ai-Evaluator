from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route("/evaluate", methods=["POST"])
def evaluate():
    file = request.files.get("file")
    mode = request.form.get("mode")

    if not file:
        return jsonify({"error": "No file"}), 400

    text = file.read().decode("utf-8")

    return jsonify({
        "questions": [
            {"q": "Q1", "marks": 2},
            {"q": "Q2", "marks": 3}
        ],
        "total": 5,
        "feedback": "Backend working perfectly"
    })

if __name__ == "__main__":
    app.run(debug=True)