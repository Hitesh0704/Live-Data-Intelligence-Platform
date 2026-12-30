
import requests
import pandas as pd
import os
import mysql.connector
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

conn = mysql.connector.connect(
    host=os.getenv("MYSQL_HOST"),
    user=os.getenv("MYSQL_USER"),
    password=os.getenv("MYSQL_PASSWORD"),
    database=os.getenv("MYSQL_DATABASE")
)

cursor = conn.cursor()

print("Connected to MySQL successfully!")

url = "https://api.frankfurter.dev/v1/latest?base=USD"

try:
    response = requests.get(url, timeout=15)
    response.raise_for_status()

    data = response.json()
    rates = data["rates"]

    df = pd.DataFrame(
        list(rates.items()),
        columns=["Currency", "Exchange_Rate"]
    )

    df["Base_Currency"] = data["base"]
    df["Date"] = data["date"]

    file_path = os.path.join(os.path.dirname(__file__), "exchange_data.csv")

    if os.path.exists(file_path):
        df.to_csv(file_path, mode="a", header=False, index=False)
    else:
        df.to_csv(file_path, index=False)

    print("Exchange rate data saved successfully!")
    print(df)
    
except requests.exceptions.RequestException as e:
    print("API connection error:", e)

except (KeyError, ValueError) as e:
    print("Data processing error:", e)

query = """
INSERT IGNORE INTO exchange_rates
(recorded_at, base_currency, currency, exchange_rate, rate_date)
VALUES (%s, %s, %s, %s, %s)
"""

for _, row in df.iterrows():
    values = (
        datetime.now(),
        row["Base_Currency"],
        row["Currency"],
        row["Exchange_Rate"],
        row["Date"]
    )

    cursor.execute(query, values)

conn.commit()

print("Exchange rates inserted successfully (duplicates skipped)!")