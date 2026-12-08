import paho.mqtt.client as mqtt
from paho.mqtt.enums import CallbackAPIVersion

BROKER = "broker.emqx.io"
PORT = 1883
REQUEST_TOPIC = "data/value"
RESULT_TOPIC = "data/result"

data = [1,'+',2]
str(data)

client.publish(REQUEST_TOPIC, payload=data, qos=1, retain=False)

print(f"Sent on {REQUEST_TOPIC}: {payload}")

def on_connect(client, userdata, flags, rc):
    print(f"Connected with result code {rc}")
    client.subscribe(RESULT_TOPIC)

def on_message(client,msg,userdata):
    value = msg.payload.decode("utf-8").strip()
    print("result is",value)



client = mqtt.Client(CallbackAPIVersion.VERSION2)
client.on_connect = on_connect
client.on_message = on_message
client.connect(BROKER,PORT,keepalive=60)
try:
    client.loop_forever
finally:
    client.disconnect

