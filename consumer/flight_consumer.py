from kafka import KafkaConsumer
import psycopg2
import json
from datetime import datetime

consumer = KafkaConsumer(
    "flight_topic",
    bootstrap_servers="localhost:9092",
    value_deserializer=lambda m: json.loads(m.decode("utf-8"))
)

conn = psycopg2.connect(
    host="127.0.0.1",
    port="5433",
    database="flightdb",
    user="admin",
    password="admin"
)

cur = conn.cursor()

for message in consumer:

    data = message.value

    cur.execute(
        """
        INSERT INTO flights (flight_id, latitude, longitude, velocity, timestamp)
        VALUES (%s,%s,%s,%s,%s)
        """,
        (
            data["flight_id"],
            data["latitude"],
            data["longitude"],
            data["velocity"],
            datetime.now()
        )
    )

    conn.commit()

    print("Inserted flight data into database")