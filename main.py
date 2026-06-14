import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENWEATHER_API_KEY")

city = input("Enter city: ")

weather_url = (
    f"https://api.openweathermap.org/data/2.5/weather"
    f"?q={city}"
    f"&appid={API_KEY}"
    f"&units=metric"
)

weather = requests.get(weather_url).json()

lat = weather["coord"]["lat"]
lon = weather["coord"]["lon"]

aqi_url = (
    f"https://api.openweathermap.org/data/2.5/air_pollution"
    f"?lat={lat}"
    f"&lon={lon}"
    f"&appid={API_KEY}"
)

aqi = requests.get(aqi_url).json()

print("\nTemperature:", weather["main"]["temp"])

print("Humidity:", weather["main"]["humidity"])

print("AQI:", aqi["list"][0]["main"]["aqi"])