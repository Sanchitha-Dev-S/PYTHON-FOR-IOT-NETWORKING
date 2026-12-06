import socket 
import json


client = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
client.bind(("127.0.0.1", 60000))
client.connect(("127.0.0.1",5003))

while True:
 addr,name = client.accept()
 v1= addr.recv(1024)
 if not v1:
    break
 v2=v1.decode()
 v3=json.loads(v2)

num1,char,num2 = v3
if char == '+':
    data = num1 + num2
elif char == '-':
    data = num1 - num2 
elif char == '*':
    data = num1 * num2 
elif char == '/':
    data = num1 / num2 
elif char == '^':
    data = num1 ** num2 


string = str(data)
info = string.encode()
client.sendall(info)