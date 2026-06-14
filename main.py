import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENWEATHER_API_KEY")


city = input("Enter city name: ")

url = (
    f"https://api.openweathermap.org/data/2.5/weather"
    f"?q={city}"
    f"&appid={API_KEY}"
    f"&units=metric"
)

data = requests.get(url).json()

print("\nWeather Report\n")

print("Temperature:", data["main"]["temp"], "°C")

print("Humidity:", data["main"]["humidity"], "%")

print("Wind:", data["wind"]["speed"])

print("Condition:", data["weather"][0]["description"])