import os
import json
import ssl
import certifi
import paho.mqtt.client as mqtt
from tools.speech import text_to_speech  # เพิ่มบรรทัดนี้


def _env_bool(name: str, default: bool) -> bool:
    val = os.getenv(name, str(default)).strip().lower()
    return val in ("1", "true", "yes", "y", "on")

def _build_client() -> mqtt.Client:
    client = mqtt.Client()
    username = os.getenv("MQTT_USERNAME", "")
    password = os.getenv("MQTT_PASSWORD", "")
    if username and password:
        client.username_pw_set(username, password)
    if _env_bool("MQTT_TLS_ENABLED", True):
        client.tls_set(
            ca_certs=certifi.where(),
            certfile=None,
            keyfile=None,
            tls_version=ssl.PROTOCOL_TLS_CLIENT,
        )
        client.tls_insecure_set(False)
    return client

def send_mqtt(value: str) -> bool:
    broker = os.getenv("MQTT_BROKER", "localhost").strip()
    port = int(os.getenv("MQTT_PORT", "8883"))
    topic = os.getenv("MQTT_TOPIC", "agen/light").strip()
    qos = int(os.getenv("MQTT_QOS", "1"))
    retain = _env_bool("MQTT_RETAIN", False)
    payload = json.dumps({"message": value})
    client = _build_client()
    try:
        client.connect(broker, port, keepalive=60)
        info = client.publish(topic, payload=payload, qos=qos, retain=retain)
        info.wait_for_publish(timeout=5)
        client.disconnect()
        print(f"📤 ส่ง {payload} → {topic} (QoS={qos}, retain={retain})")
        return info.rc == mqtt.MQTT_ERR_SUCCESS
    except Exception as e:
        print(f"⚠️ ส่ง MQTT ไม่สำเร็จ: {e}")
        return False

if __name__ == "__main__":
    import sys
    val = sys.argv[1] if len(sys.argv) > 1 else "1"
    ok = send_mqtt(val)
    print("OK" if ok else "FAILED")
