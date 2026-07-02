import requests
from config import API_KEY, BASE_URL

def get_weather(city):
    """Fetch weather data using OpenWeatherMap API."""
    params = {
        'q': city,
        'appid': API_KEY,
        'units': 'metric'   # Change to 'imperial' for °F
    }
    try:
        response = requests.get(BASE_URL, params=params)
        response.raise_for_status()
        return response.json()          # Returns Python dict from JSON
    except requests.exceptions.RequestException as e:
        print(f"Error fetching weather data: {e}")
        return None