import socket
import json

servo=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
servo.bind(("127.0.0.1", 5003))
servo.listen(5)

val,name=servo.accept()

while True:
 data=val.recv(1024)
 if not data:
  break
 data = json.loads(data.decode())
 print(data)

