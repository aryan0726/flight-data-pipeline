from fastapi import FastAPI
import psycopg2

app = FastAPI()

def get_connection():
    return psycopg2.connect(
        host="localhost",
        database="flightdb",
        user="admin",
        password="admin",
        port="5433"
    )

@app.get("/")
def home():
    return {"message": "Flight Data API running"}

@app.get("/flights")
def get_flights():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT * FROM flights ORDER BY id DESC LIMIT 10")
    rows = cur.fetchall()

    flights = []
    for row in rows:
        flights.append({
            "id": row[0],
            "flight_id": row[1],
            "latitude": row[2],
            "longitude": row[3],
            "velocity": row[4],
            "timestamp": str(row[5])
        })

    cur.close()
    conn.close()

    return {"flights": flights}