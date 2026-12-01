from flask import Flask, jsonify, render_template, request

import services
from constants import VALID_MODES
from processing import run_mode

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/students", methods=["GET"])
def get_students():
    return jsonify(services.list_students()), 200


@app.route("/students", methods=["POST"])
def add_student():
    data = request.get_json(silent=True)
    error = services.validate_student(data)
    if error:
        return jsonify({"error": error}), 400
    return jsonify(services.create_student(data)), 201


@app.route("/students/<int:student_id>", methods=["PUT"])
def edit_student(student_id):
    data = request.get_json(silent=True)
    error = services.validate_student(data)
    if error:
        return jsonify({"error": error}), 400
    student = services.update_student(student_id, data)
    if student is None:
        return jsonify({"error": "Student not found"}), 404
    return jsonify(student), 200


@app.route("/students/<int:student_id>", methods=["DELETE"])
def remove_student(student_id):
    if services.delete_student(student_id):
        return jsonify({"message": "Student deleted"}), 200
    return jsonify({"error": "Student not found"}), 404


@app.route("/process")
def process():
    mode = request.args.get("mode", "sequential")
    if mode not in VALID_MODES:
        return jsonify({"error": "Mode must be sequential, threaded or async"}), 400
    return jsonify(run_mode(mode)), 200


if __name__ == "__main__":
    app.run(debug=True)
