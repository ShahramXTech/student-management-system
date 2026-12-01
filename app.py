from flask import Flask, request, jsonify

app = Flask(__name__)
students = []

@app.route("/students", methods=["POST"])
def add():
    d = request.get_json()
    if d["mark"] < 0 or d["mark"] > 100:
        return jsonify({"error": "bad mark"}), 400
    if d["mark"] >= 90:
        g = "A"
    elif d["mark"] >= 80:
        g = "B"
    elif d["mark"] >= 70:
        g = "C"
    elif d["mark"] >= 60:
        g = "D"
    else:
        g = "F"
    s = {"id": len(students) + 1, "name": d["name"], "mark": d["mark"], "grade": g}
    students.append(s)
    return jsonify(s), 201

@app.route("/students/<int:i>", methods=["PUT"])
def upd(i):
    d = request.get_json()
    if d["mark"] < 0 or d["mark"] > 100:
        return jsonify({"error": "bad mark"}), 400
    for s in students:
        if s["id"] == i:
            s["name"] = d["name"]
            s["mark"] = d["mark"]
            return jsonify(s), 200
    return jsonify({"error": "not found"}), 404
