import requests
from datetime import datetime

# ✅ Step 1: Set your API Key and URLs
API_KEY = "521ca70b8b5ff9f0398fa1d7423cf8d5" 
GEO_URL = "https://api.openweathermap.org/geo/1.0/direct"
WEATHER_URL = "https://api.openweathermap.org/data/2.5/weather"

# ✅ Step 2: Function to get latitude & longitude for a given city
def get_coordinates(city_name):
    """
    Takes a city name and returns its latitude and longitude using OpenWeather Geocoding API.
    """
    params = {"q": city_name, "limit": 1, "appid": API_KEY}
    response = requests.get(GEO_URL, params=params)
    data = response.json()

    if not data:
        print("❌ City not found. Please check the spelling.")
        return None

    city = data[0]['name']
    country = data[0]['country']
    lat = data[0]['lat']
    lon = data[0]['lon']
    return city, country, lat, lon

# ✅ Step 3: Function to fetch weather data using latitude and longitude
def get_weather(city_name):
    """
    Uses latitude and longitude to fetch real-time weather data from OpenWeather API.
    """
    coords = get_coordinates(city_name)
    if coords is None:
        return

    city, country, lat, lon = coords

    params = {"lat": lat, "lon": lon, "appid": API_KEY, "units": "metric"}
    response = requests.get(WEATHER_URL, params=params)
    data = response.json()

    # Extract required weather information
    temp = data['main']['temp']
    feels_like = data['main']['feels_like']
    humidity = data['main']['humidity']
    condition = data['weather'][0]['description'].capitalize()

    # Convert timestamp to local time
    timestamp = data['dt']
    timezone_offset = data['timezone']
    local_time = datetime.utcfromtimestamp(timestamp + timezone_offset).strftime("%Y-%m-%d %H:%M")

    # ✅ Print the weather details
    print(f"\n📍 {city}, {country}")
    print(f"🕒 Local Time: {local_time}")
    print(f"🌡 Temperature: {temp}°C  (Feels like {feels_like}°C)")
    print(f"💧 Humidity: {humidity}%")
    print(f"🌤 Condition: {condition}\n")

# ✅ Step 4: Program entry point
print("=== 🌦 Simple Python Weather App ===")
city_input = input("Enter city name (e.g., Delhi): ")
get_weather(city_input)
