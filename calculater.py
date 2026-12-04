import socket 
import json
num1 = float(input("ENTER FIRST NUMBER:"))
char = input("ENTER OPERATOR")
num2 = float(input("ENTER SECOND NUMBER"))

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
client = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
client.bind(("127.0.0.1", 60000))
client.connect(("127.0.0.1",5003))
info = string.encode()
client.sendall(info)