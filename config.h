#pragma once

enum State {
  NORMAL,
  WARNING,
  CRITICAL
};

#define WIFI_SSID      "GalaxyA30s"
#define WIFI_PASSWORD  "nrmz0864"

#define MQTT_HOST      "f17c1d72.ala.us-east-1.emqxsl.com"
#define MQTT_PORT      8883
#define MQTT_USER      "esp32_motor"
#define MQTT_PASSWORD  "esp32_motor"
#define MQTT_TOPIC     "motor/all"
