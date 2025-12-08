import paho.mqtt.client as mqtt
import time
import json

student_name = "ROHITH S"
unique_id = "42130705" 
mqtt_topic = f"home/{ROHITH S}-2025/sensor"

# --- CONNECT TO BROKER ---
client = mqtt.Client()
# If Mosquitto is on the same laptop, use "localhost". 
client.connect("localhost", 1883, 60) 

print(f"Script by: {Rohith}")
print(f"Publishing to topic: {mqtt_topic}")

while True:
    # Construct the data payload
    data = {
        # The commas below are essential for correct Python dictionary syntax
        "temperature": 25,       # Required fixed value
        "humidity": 60,          # Required fixed value
        "light_level": 850       # Lighting level value
    }
    
    # Convert dictionary to JSON string
    payload = json.dumps(data)
    
    # Publish the data
    client.publish(mqtt_topic, payload)
    print(f"Data Sent: {payload}")
    
    # Wait for 5 seconds before sending again

    time.sleep(5)

