import mysql.connector
import json

from ingestion.extract import fetch_weather
from transformation.transform import process_data
from config.config import DB_CONFIG
from gold.gold import generate_gold

# 🔶 BRONZE LAYER
def insert_bronze(data):
    conn = mysql.connector.connect(**DB_CONFIG)
    cursor = conn.cursor()

    query = """
    INSERT INTO weather_bronze (city, raw_json)
    VALUES (%s, %s)
    """

    cursor.execute(query, (
        data.get("name"),
        json.dumps(data)
    ))

    conn.commit()
    cursor.close()
    conn.close()


# 🔷 SILVER LAYER
def insert_silver(data):
    conn = mysql.connector.connect(**DB_CONFIG)
    cursor = conn.cursor()

    # Check if same record exists
    check_query = """
    SELECT COUNT(*) FROM weather_silver
    WHERE city = %s AND temperature = %s AND humidity = %s AND weather_condition = %s
    """

    cursor.execute(check_query, (
        data["city"],
        data["temperature"],
        data["humidity"],
        data["condition"]
    ))

    result = cursor.fetchone()

    if result[0] == 0:
        insert_query = """
        INSERT INTO weather_silver (city, temperature, humidity, weather_condition)
        VALUES (%s, %s, %s, %s)
        """

        cursor.execute(insert_query, (
            data["city"],
            data["temperature"],
            data["humidity"],
            data["condition"]
        ))

        conn.commit()
        print("Inserted into Silver")
    else:
        print("Duplicate data skipped (Silver)")

    cursor.close()
    conn.close()
# 🚀 MAIN PIPELINE
from config.config import CITIES

def main():
    print("Main started")

    for city in CITIES:
        raw_data = fetch_weather(city)
        print(f"Raw data fetched for {city}")

        if raw_data:
            insert_bronze(raw_data)
            print(f"Inserted into Bronze for {city}")

            clean_data = process_data(raw_data)
            print("Transformed:", clean_data)

            if clean_data:
                insert_silver(clean_data)
                print(f"Inserted into Silver for {city}")

    generate_gold()

if __name__ == "__main__":
    main()