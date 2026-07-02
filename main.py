from weather_api import get_weather
from display import display_weather
import sys

def main():
    print("Welcome to the Python Weather App!")
    print("Enter 'quit' to exit.\n")
    
    while True:
        city = input("Enter city name: ").strip()
        if city.lower() == 'quit':
            print("Goodbye!")
            break
        if not city:
            print("Please enter a valid city name.")
            continue
        
        data = get_weather(city)
        if data:
            display_weather(data)
        else:
            print("Could not retrieve weather data. Check city name / API key.")

if __name__ == "__main__":
    main()