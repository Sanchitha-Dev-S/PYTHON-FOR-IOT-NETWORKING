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

        if name[1] == 6000:
          requests.post(WEB, json=parsed)
          

        elif name[1] == 7000:
          value.sendall(json.dumps(parsed).encode())
    except Exception as e:
      print("Error:", e)
    finally:
     value.close()
