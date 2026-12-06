import socket 
import json


server = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
server.bind(("127.0.0.1", 5004))
server.listen(5)

while True:
    addr, name = server.accept()
    try:
        v1 = addr.recv(1024)
        if not v1:
            continue

        v2 = v1.decode("utf-8")
        v3 = json.loads(v2)

        num1, char, num2 = v3
        num1 = float(num1)
        num2 = float(num2)

        if char == "+":
            data = num1 + num2
        elif char == "-":
            data = num1 - num2
        elif char == "*":
            data = num1 * num2
        elif char == "/":
            if num2 == 0:
                raise ZeroDivisionError("Cannot divide by zero")
            data = num1 / num2
        elif char == "^":
            data = num1 ** num2
        else:
            raise ValueError(f"Unsupported operator: {char}")

        string = str(data)
        info = string.encode("utf-8")
        addr.sendall(info)
    except Exception as e:
        err = f"Error: {e}".encode("utf-8")
        addr.sendall(err)
    finally:
        addr.close()