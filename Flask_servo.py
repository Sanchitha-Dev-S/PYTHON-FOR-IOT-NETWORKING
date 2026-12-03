from flask import Flask,render_template_string
import requests

app = Flask(__name__)
@app.route("/api/data",method = ["post",""])

def calcu():
    html="""<form method = "POST" action="/calculate">
             first number:
             <input type"number" name="first" required<br>
             operator:
             <select name="operater">
             <option value = "+">+</option>
             <option value = "-">+</option>
             <option value = "/">+</option>
             <option value = "^">+</option>
             </select>
             second number:
              <input type"number" name="first" required
             </form>"""

def value():
    first = float(request.form.get('first'))
    operater = float(request.form.get('operater'))
    third = float(request.form.get('third'))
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