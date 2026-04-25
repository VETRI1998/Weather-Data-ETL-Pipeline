import requests
from config.config import API_KEY

def fetch_weather(city):
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    
    response = requests.get(url)
    
    if response.status_code == 200:
        print(f"API call successful for {city}")
        return response.json()
    else:
        print(f"Error fetching data for {city}")
        return None
# 👇 ADD THIS AT THE END
if __name__ == "__main__":
    print("Running extract file...")   # 👈 add this line
    data = fetch_weather()
    print(data)