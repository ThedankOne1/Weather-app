def display_weather(data):
    """Parse JSON response and display nicely."""
    if not data:
        print("No weather data available.")
        return
    
    city = data.get('name')
    country = data.get('sys', {}).get('country')
    temp = data.get('main', {}).get('temp')
    feels_like = data.get('main', {}).get('feels_like')
    humidity = data.get('main', {}).get('humidity')
    description = data.get('weather', [{}])[0].get('description', 'N/A')
    wind_speed = data.get('wind', {}).get('speed')
    
    print(f"\nWeather in {city}, {country}:")
    print(f"Temperature: {temp}°C (Feels like: {feels_like}°C)")
    print(f"Condition: {description.capitalize()}")
    print(f"Humidity: {humidity}%")
    print(f"Wind Speed: {wind_speed} m/s")
    print("-" * 40)