import requests
import pandas as pd

import os
from dotenv import load_dotenv

load_dotenv()

url = "https://api.open-meteo.com/v1/forecast"

params = {
    "latitude": 28.6139,
    "longitude": 77.2090,
    "current": "temperature_2m,relative_humidity_2m,wind_speed_10m"
}

response = requests.get(url, params=params)

data = response.json()

print(data)

weather = data['current']
df = pd.DataFrame([weather])
print(df)


file_path = "weather_data.csv"

if os.path.exists(file_path):
    df.to_csv(file_path, mode='a', header=False, index=False)
else:
    df.to_csv(file_path, index=False)

print("Weather data updated successfully")    

import mysql.connector
from datetime import datetime

#connect to MySQL database
conn = mysql.connector.connect(
    host=os.getenv("MYSQL_HOST"),
    user=os.getenv("MYSQL_USER"),
    password=os.getenv("MYSQL_PASSWORD"),
    database=os.getenv("MYSQL_DATABASE")
)
cursor = conn.cursor()

#prepare weather data
recorded_at = datetime.fromisoformat(weather["time"])
temperature = weather["temperature_2m"]
humidity = weather["relative_humidity_2m"]
wind_speed = weather["wind_speed_10m"]

# Insert data into MySQL
query = """
INSERT INTO weather_data
(recorded_at, temperature, humidity, wind_speed)
VALUES (%s, %s, %s, %s)
"""

values = (recorded_at, temperature, humidity, wind_speed)

cursor.execute(query, values)

conn.commit()

cursor.close()
conn.close()

print("Weather data inserted into MySQL successfully!")