import psycopg2

conn = psycopg2.connect(
    host="127.0.0.1",
    port="5433",
    database="flightdb",
    user="admin",
    password="admin"
)

cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS flights(
    id SERIAL PRIMARY KEY,
    flight_id TEXT,
    latitude FLOAT,
    longitude FLOAT,
    velocity FLOAT,
    timestamp TIMESTAMP
)
""")

conn.commit()
conn.close()

print("Flights table created successfully")