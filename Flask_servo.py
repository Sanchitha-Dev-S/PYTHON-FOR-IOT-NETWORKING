from flask import Flask,render_template_string,jsonify,request
import requests
import socket
import json 

def send_to_socket_server(list_1):
  message = (json.dumps(list_1)).encode("utf-8")
  try:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
      s.settimeout(3)  
      s.bind(("127.0.0.1", 70000))
      s.connect(("127.0.0.1", 5003))
      s.sendall(message)
      response = s.recv(1024).decode("utf-8", errors="ignore")
      return True, response
  except Exception as e:
    print("Socket error:", e)
    return False, str(e)
  
app = Flask(__name__)
@app.route("/api/data", methods=["POST"])

def calcu():
    html="""<form method = "POST" action="/calculate">
             first number:
             <input type"number" name="first" required><br>
             operator:
             <select name="operater">
             <option value = "+">+</option>
             <option value = "-">-</option>
             <option value = "/">+/</option>
             <option value = "^">^</option>
             </select>
             second number:
              <input type"number" name="first" required>
             </form>"""
    return render_template_string(html)
def value():
    first = float(request.form.get('first'))
    operater = float(request.form.get('operater'))
    third = float(request.form.get('third')) 
    list_1 = [first,operater,third]
    return list_1

   

def file():
    global latest_data
    payload = request.get_json(silent=True) 
    latest_data = payload
    print("Flask received:", payload)
    return jsonify({"status": "ok"}), 200

@app.route("/latest")
def get_latest():
    return jsonify({"latest_data": latest_data})

if __name__ == "__main__":
    app.run(debug=True)