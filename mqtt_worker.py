import paho.mqtt.client as mqtt

BROKER = "broker.emqx.io"
PORT = 1883
REQUEST_TOPIC = "data/value"
RESULT_TOPIC = "data/result"


def calculate(text: str):
    parts = text.strip().split()
    num1 = int(parts[0])
    op = parts[1]
    num2 = int(parts[2])

    if op == "+":
        return num1 + num2
    elif op == "-":
        return num1 - num2
    elif op == "*":
        return num1 * num2
    elif op == "/":
        if num2 == 0:
            raise ZeroDivisionError("Division by zero")
        return num1 / num2
    else:
        raise ValueError(f"Unknown operator: {op}")


def on_connect(client, userdata, flags, reason_code, properties):
    if reason_code == 0:
        client.subscribe(REQUEST_TOPIC, qos=1)
    else:
        print("Connect failed:", reason_code)


def on_message(client, userdata, msg):
    raw_msg = msg.payload.decode("utf-8").strip()

    try:
        result = calculate(raw_msg)
        payload = str(result)
    except Exception as e:
        payload = f"Error: {e}"

    client.publish(RESULT_TOPIC, payload=payload, qos=1, retain=False)
    print(f"Sent on {RESULT_TOPIC}: {payload}")


client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.on_connect = on_connect
client.on_message = on_message

client.connect(BROKER, PORT, keepalive=60)

try:
    client.loop_forever()
except KeyboardInterrupt:
    print("\nStopped")
finally:
    client.disconnect()