import requests
import json
import os
from dotenv import load_dotenv

load_dotenv()

def get_weather(city=None):
    """Get weather for a city"""
    API_KEY = os.getenv('WEATHER_API_KEY')
    
    if not city:
        city = "London"  # Default city
    
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    
    try:
        response = requests.get(url)
        data = response.json()
        
        if data.get('cod') == 200:
            temp = data['main']['temp']
            feels_like = data['main']['feels_like']
            description = data['weather'][0]['description']
            humidity = data['main']['humidity']
            wind_speed = data['wind']['speed']
            
            return f"The weather in {city} is {description} with a temperature of {temp}°C. It feels like {feels_like}°C. Humidity is {humidity}% and wind speed is {wind_speed} m/s."
        else:
            return f"Could not find weather for {city}"
    
    except Exception as e:
        return f"Weather service is currently unavailable. Error: {str(e)}"

def get_forecast(city=None, days=3):
    """Get weather forecast"""
    API_KEY = os.getenv('WEATHER_API_KEY')
    if not city:
        city = "London"
    
    url = f"http://api.openweathermap.org/data/2.5/forecast?q={city}&appid={API_KEY}&units=metric&cnt={days*8}"
    
    try:
        response = requests.get(url)
        data = response.json()
        
        if data.get('cod') == 200:
            forecasts = []
            for i, item in enumerate(data['list'][:days*8:8]):
                date = item['dt_txt'].split()[0]
                temp = item['main']['temp']
                desc = item['weather'][0]['description']
                forecasts.append(f"{date}: {desc}, {temp}°C")
            
            return f"Forecast for {city}: " + ". ".join(forecasts)
        else:
            return f"Could not get forecast for {city}"
    
    except:
        return "Forecast service is currently unavailable"