from kafka import KafkaProducer
import requests
import json
import time

producer = KafkaProducer(
    bootstrap_servers="localhost:9092",
    value_serializer=lambda v: json.dumps(v).encode("utf-8")
)

URL = "https://opensky-network.org/api/states/all"

while True:
    response = requests.get(URL)
    data = response.json()

    states = data.get("states", [])

    for flight in states[:10]:
        message = {
            "flight_id": flight[0],
            "longitude": flight[5],
            "latitude": flight[6],
            "velocity": flight[9]
        }

        producer.send("flight_topic", message)

    print("Sent flight data to Kafka")

    time.sleep(10)