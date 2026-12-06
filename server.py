import socket
import json
import requests

WEB = "http://127.0.0.1:8000/api/data"

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(("127.0.0.1", 5003))
server.listen(5)

while True:
    value,name = server.accept()

    try:
        data = value.recv(1024)
        if not data:
            continue

        text = data.decode("utf-8", errors="ignore").strip()
        parsed = json.loads(text)

        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as w:
            w.settimeout(3)
            w.connect(("127.0.0.1", 5004))
            w.sendall(json.dumps(parsed).encode("utf-8"))
            result = w.recv(1024).decode("utf-8", errors="ignore")

        try:
            requests.post(WEB, json={"expression": parsed, "result": result}, timeout=2)
        except Exception as req_err:
            print("POST warning:", req_err)

        value.sendall(result.encode("utf-8"))
    except Exception as e:
        print("Error:", e)
        value.sendall(f"Error: {e}".encode("utf-8"))
    finally:
        value.close()
