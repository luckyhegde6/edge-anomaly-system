import json
import paho.mqtt.client as mqtt
import redis

from sliding_window import SlidingWindow
from inference import predict
from anomaly_model import detect_anomaly_rule
from agent_trigger import trigger_agent
from router import route
from config import *

window = SlidingWindow(WINDOW_SIZE)

r = redis.Redis(host=REDIS_HOST, port=REDIS_PORT)

def on_message(client, userdata, msg):
    data = json.loads(msg.payload.decode())
    value = data["value"]

    w = window.add(value)

    if len(w) == WINDOW_SIZE:
        try:
            score = predict(w)
        except:
            score = 1.0 if detect_anomaly_rule(w) else 0.0

        agent = route(score)

        print(f"Value: {value}, Score: {score}, Agent: {agent}")

        # push to Redis
        r.publish("sensor_stream", json.dumps({
            "value": value,
            "score": score,
            "agent": agent
        }))

        if score > ANOMALY_THRESHOLD:
            trigger_agent(agent, f"⚠️ Anomaly detected: {w}")

client = mqtt.Client()
client.connect(MQTT_BROKER, MQTT_PORT)
client.subscribe(MQTT_TOPIC)
client.on_message = on_message

client.loop_forever()