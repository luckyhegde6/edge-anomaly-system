#include <WiFi.h>
#include <PubSubClient.h>

// 🔧 WiFi Config
const char* ssid = "Lucky_home";
const char* password = "laxmish8418";

//const char* ssid = "YOUR_WIFI";
//const char* password = "YOUR_PASS";


// 🔧 MQTT Config
const char* mqtt_server = "192.168.0.9"; // your Pi IP
const int mqtt_port = 1883;
const char* topic = "sensor/data";

WiFiClient espClient;
PubSubClient client(espClient);

// 🔁 Connect to WiFi
void setup_wifi() {
  delay(10);
  Serial.println("Connecting to WiFi...");

  WiFi.begin(ssid, password);

  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
    Serial.print(".");
  }

  Serial.println("\nWiFi connected!");
}

// 🔁 Connect to MQTT
void reconnect() {
  while (!client.connected()) {
    Serial.print("\nConnecting to MQTT...");

    if (client.connect("ESP32Client")) {
      Serial.println("\nconnected");
    } else {
      Serial.print("\nfailed, rc=");
      Serial.print(client.state());
      delay(2000);
    }
  }
}

void setup() {
  Serial.begin(115200);

  setup_wifi();
  client.setServer(mqtt_server, mqtt_port);
}

void loop() {
  if (!client.connected()) {
    reconnect();
  }

  client.loop();

  // 📡 Simulated sensor (replace with real sensor later)
  float sensorValue = analogRead(34);

  // 🧠 Add some noise / anomaly simulation
  if (random(0, 10) > 7) {
    sensorValue += random(2000, 4000); // anomaly spike
  }

  // 📦 JSON payload
  char payload[100];
  snprintf(payload, sizeof(payload),
           "{\"value\": %.2f}", sensorValue);

  Serial.println(payload);

  client.publish(topic, payload);

  delay(2000); // send every 2 seconds
}