from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route("/api/status", methods=["GET"])
def status():
    return jsonify({"status": "running", "service": "Flask API"})

if __name__ == "__main__":
    app.run(debug=True)
