from flask import Flask, jsonify

app = Flask(__name__)

STUDENTS = [
    {"id": 1, "name": "Angadbir Singh", "course": "B.Tech CSE"},
    {"id": 2, "name": "Aman", "course": "B.Tech CSE"},
    {"id": 3, "name": "Simran", "course": "B.Tech IT"},
]


@app.route("/")
def home():
    return jsonify({"message": "Flask backend is running"})


@app.route("/api/hello")
def hello():
    return jsonify({"message": "Hello from the Flask backend!"})


@app.route("/api/students")
def students():
    return jsonify(STUDENTS)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
