# Real-Time Flight Data Streaming Pipeline

## Architecture

Producer → Kafka → Consumer → PostgreSQL → FastAPI → Streamlit Dashboard

## Tech Stack
- Python
- Apache Kafka
- Docker
- PostgreSQL

## Features
- Real-time flight data streaming
- Kafka producer-consumer architecture
- Data stored in PostgreSQL
- Containerized infrastructure with Docker

## Run Project

docker compose up -d

python database/db_setup.py

python producer/flight_producer.py

python consumer/flight_consumer.py