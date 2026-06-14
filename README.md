# Weather + Air Quality CLI Dashboard

A Python CLI application that fetches **live weather** and **Air Quality Index (AQI)** data using the OpenWeather API.

---

## Features

- Fetch weather by city
- Temperature, humidity, wind speed and condition
- Air Quality Index (AQI)
- Save last 5 searches
- Error handling
- Secure API key using `.env`

---

## Installation

Install dependencies:

```bash
pip install -r requirements.txt
```

Create `.env` from `.env.example`

Example:

```env
OPENWEATHER_API_KEY=your_api_key_here
```

Get API key from:

https://openweathermap.org/api

---

## Run

```bash
python main.py
```

---

## Commands

```plaintext
history → View previous searches
exit → Close application
```

---

## Project Structure

```plaintext
weather-dashboard/
│
├── main.py
├── history.json
├── .env.example
├── requirements.txt
├── README.md
└── Screenshots/
```

---

## Screenshots

### Weather Output

![Weather Output](Screenshots/image.png)