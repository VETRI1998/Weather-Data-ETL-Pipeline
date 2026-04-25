def process_data(data):
    try:
        city = data.get("name")
        temp = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        condition = data["weather"][0]["description"]

        return {
            "city": city,
            "temperature": temp,
            "humidity": humidity,
            "condition": condition
        }

    except Exception as e:
        print("Error in transformation:", e)
        return None