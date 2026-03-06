import streamlit as st
import pandas as pd
import requests
import time

st.title("✈ Real-Time Flight Data Dashboard")

API_URL = "http://127.0.0.1:8000/flights"

while True:
    response = requests.get(API_URL)

    if response.status_code == 200:
        data = response.json()["flights"]

        df = pd.DataFrame(data)

        st.write("Latest Flights")
        st.dataframe(df)

        if not df.empty:
            st.map(df.rename(columns={
                "latitude": "lat",
                "longitude": "lon"
            }))

    time.sleep(3)