from flask import Flask
import requests

app = Flask(__name__)
@app.route("/api/data",method = ["post"])
def file():
    global latest_data
    payload = request.get_json(silent=True) or {}
    latest_data = payload
    print("Flask received:", payload)
    return jsonify({"status": "ok"}), 200

@app.route("/latest")
def get_latest():
    return jsonify({"latest_data": latest_data})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=True)