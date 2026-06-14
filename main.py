import requests
import json
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENWEATHER_API_KEY")

HISTORY_FILE = "history.json"

def load_history():
    try:
        with open(HISTORY_FILE, "r") as file:
            return json.load(file)
    except:
        return []


def save_history(entry):
    history = load_history()

    history.append(entry)

    if len(history) > 5:
        history = history[-5:]

    with open(HISTORY_FILE, "w") as file:
        json.dump(history, file, indent=4)


def get_weather(city):

    url = (
        f"https://api.openweathermap.org/data/2.5/weather"
        f"?q={city}"
        f"&appid={API_KEY}"
        f"&units=metric"
    )

    response = requests.get(url, timeout=10)

    if response.status_code != 200:
        return None

    return response.json()


def get_aqi(lat, lon):

    url = (
        f"https://api.openweathermap.org/data/2.5/air_pollution"
        f"?lat={lat}"
        f"&lon={lon}"
        f"&appid={API_KEY}"
    )

    response = requests.get(url, timeout=10)

    if response.status_code != 200:
        return None

    return response.json()


def advisory(aqi):

    mapping = {
        1: "Good — Air quality is satisfactory",
        2: "Fair — Normal outdoor activity",
        3: "Moderate — Sensitive individuals reduce outdoor activity",
        4: "Poor — Limit outdoor exposure",
        5: "Very Poor — Avoid prolonged outdoor activity"
    }

    return mapping.get(aqi, "Unknown")


def display_weather(data):

    city = data.get("name")

    temp = data.get("main", {}).get("temp")

    feels = data.get("main", {}).get("feels_like")

    humidity = data.get("main", {}).get("humidity")

    wind = data.get("wind", {}).get("speed")

    condition = data.get("weather", [{}])[0].get(
        "description"
    )

    lat = data.get("coord", {}).get("lat")
    lon = data.get("coord", {}).get("lon")

    aqi_data = get_aqi(lat, lon)

    aqi = "Unavailable"

    advice = "Unavailable"

    if aqi_data:
        aqi = aqi_data["list"][0]["main"]["aqi"]
        advice = advisory(aqi)

    print("\n==========================")

    print(f"Weather in {city}")

    print("==========================")

    print(f"Temperature : {temp}°C")

    print(f"Feels Like : {feels}°C")

    print(f"Humidity : {humidity}%")

    print(f"Wind Speed : {wind} km/h")

    print(f"Condition : {condition}")

    print()

    print(f"Air Quality Index : {aqi}")

    print(f"Advisory : {advice}")

    print("==========================")

    save_history(
        {
            "city": city,
            "temperature": temp,
            "aqi": aqi
        }
    )

def show_history():

    history = load_history()

    if not history:
        print("\nNo history available\n")
        return

    print("\nLast Searches:\n")

    for i, item in enumerate(history, 1):

        print(
            f"{i}. "
            f"{item['city']} | "
            f"{item['temperature']}°C | "
            f"AQI {item['aqi']}"
        )


def main():

    if not API_KEY:
        print("API key missing in .env")
        return

    history = load_history()

    if history:

        last = history[-1]

        print(
            f"\nLast Search → "
            f"{last['city']}"
        )

    while True:

        city = input(
            "\nEnter city "
            "(history/exit): "
        ).strip()

        if city.lower() == "exit":
            break

        if city.lower() == "history":
            show_history()
            continue

        try:

            weather = get_weather(city)

            if not weather:
                print("Invalid city.")
                continue

            display_weather(weather)

        except requests.exceptions.ConnectionError:
            print("No internet connection")

        except requests.exceptions.Timeout:
            print("Request timed out")

        except Exception as e:
            print("Unexpected error:", e)


main()