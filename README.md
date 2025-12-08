# Home-Assistant
I built an end-to-end IoT pipeline that simulates a smart device using Python, transmits data via the MQTT protocol, and visualizes real-time analytics on a Home Assistant dashboard.

# Project Description
This project was developed as a technical submission for the Nakshatra Automation screening to demonstrate a complete IoT communication pipeline. It integrates a custom Python script, a local Mosquitto MQTT broker, and Home Assistant to simulate and visualize real-time sensor data. The system operates by generating JSON payloads containing temperature, humidity, and light intensity values via a Python script, which publishes this data to the specific topic home/ROHITH S-2025/sensor using the paho-mqtt library. A locally hosted Mosquitto broker acts as the communication bridge, receiving these messages and forwarding them to Home Assistant. The Home Assistant instance is configured with custom MQTT sensors in configuration.yaml to subscribe to the topic, parse the JSON data, and display the live readings on a dashboard, effectively showcasing an end-to-end data flow from a simulated device to a user interface.

# How It Works (The Data Flow)
1. The Sender (Python Script): Creates the data (Temperature, Humidity, Light).
2. The Post Office (Mosquitto Broker): Receives the letter and holds it.
3. The Receiver (Home Assistant): Checks the post office, picks up the letter, and reads it.

# Technical Breakdown
# 1. The "Virtual Device" (Python Script)
Role: Publisher.
What it does: Instead of buying a physical sensor (like an Arduino), you wrote a Python script to simulate one.
Tech: It uses the paho-mqtt library to package data into JSON format (e.g., {"temperature": 25}). It publishes this payload to a specific "topic" (home/ROHITH S-2025/sensor).

# 2. The "Communication Bridge" (Mosquitto Broker)
Role: The Broker (Server).
What it does: This is the middleman. It doesn't care what the data is; its only job is to receive messages on a specific topic and forward them to anyone who is "subscribed" to that topic.
Key Config: You configured it to allow anonymous access and listen on Port 1883, which is the standard standard port for MQTT communication.

# 3. The "Dashboard" (Home Assistant)
Role: Subscriber.
What it does: Home Assistant connects to the Broker and "Subscribes" to your specific topic.
Processing: When new JSON data arrives, Home Assistant uses the YAML configuration you wrote (value_template) to extract specific numbers (like 25 or 850) and display them as visual sensors.
