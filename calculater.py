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

cilent = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
cilent.connect(("127.0.0.1",5003))
val = json.dumps(data.encode())
cilent.sendall(val)