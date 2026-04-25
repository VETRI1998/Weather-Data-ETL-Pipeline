import mysql.connector
from config.config import DB_CONFIG

def generate_gold():
    conn = mysql.connector.connect(**DB_CONFIG)
    cursor = conn.cursor()

    query = """
INSERT INTO weather_gold (city, date, avg_temperature, max_humidity, created_at)
SELECT 
    city,
    DATE(timestamp),
    AVG(temperature),
    MAX(humidity),
    NOW()
FROM weather_silver
GROUP BY city, DATE(timestamp)
ON DUPLICATE KEY UPDATE
    avg_temperature = VALUES(avg_temperature),
    max_humidity = VALUES(max_humidity),
    created_at = NOW()
"""

    cursor.execute(query)
    conn.commit()

    cursor.close()
    conn.close()

    print("Gold layer generated")