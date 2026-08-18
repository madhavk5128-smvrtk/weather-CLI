import argparse
import requests
import sys

API_KEY = "c266dfd0c5ead203d6b1cc14656729ff"
BASE_URL = "http://api.openweathermap.org/data/2.5/weather"

def get_weather(city):
    """Fetches and formats weather data for a given city."""
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric" # Use "imperial" for Fahrenheit 
    }
    
    try:
        response = requests.get(BASE_URL, params=params)
        response.raise_for_status()
        data = response.json()
        
        print(f"\n🌍 Weather in {data['name']}, {data['sys']['country']}:")
        print(f"🌡️  Temperature: {data['main']['temp']}°C (Feels like {data['main']['feels_like']}°C)")
        print(f"☁️  Conditions:  {data['weather'][0]['description'].capitalize()}")
        print(f"💧 Humidity:    {data['main']['humidity']}%")
        print(f"💨 Wind Speed:  {data['wind']['speed']} m/s\n")
        
    except requests.exceptions.HTTPError as http_err:
        if response.status_code == 404:
            print(f"\n❌ Error: City '{city}' not found.")
        elif response.status_code == 401:
            print("\n❌ Error: Invalid API Key. It may take 10-15 minutes for a new key to activate.")
        else:
            print(f"\n❌ HTTP error occurred: {http_err}")
        sys.exit(1)
    except Exception as err:
        print(f"\n❌ An error occurred: {err}")
        sys.exit(1)

def main():
    parser = argparse.ArgumentParser(description="Fetch current weather data from the command line.")
    parser.add_argument("city", type=str, nargs="+", help="City name (e.g., 'London' or 'New York')")
    
    args = parser.parse_args()
    
    # Join multiple arguments into a single string for cities with spaces
    city_name = " ".join(args.city)
    get_weather(city_name)

if __name__ == "__main__":
    main()
    