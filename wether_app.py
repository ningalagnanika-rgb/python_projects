import urllib.request
import urllib.parse
import json


def get_coordinates(city_name):
    """Fetch latitude and longitude for a given city using Open-Meteo Geocoding."""
    query = urllib.parse.urlencode({"name": city_name, "count": 1})
    url = f"https://geocoding-api.open-meteo.com/v1/search?{query}"

    with urllib.request.urlopen(url, timeout=10) as response:
        data = json.loads(response.read().decode("utf-8"))

    results = data.get("results")
    if not results:
        return None

    place = results[0]
    return {
        "name": place.get("name"),
        "country": place.get("country", ""),
        "latitude": place["latitude"],
        "longitude": place["longitude"],
    }


def get_current_weather(lat, lon):
    """Fetch current weather for coordinates using Open-Meteo Forecast API."""
    url = (
        f"https://api.open-meteo.com/v1/forecast"
        f"?latitude={lat}&longitude={lon}&current_weather=true"
    )

    with urllib.request.urlopen(url, timeout=10) as response:
        data = json.loads(response.read().decode("utf-8"))

    return data.get("current_weather")


def main():
    city = input("Enter a city name: ").strip()
    if not city:
        print("Please enter a valid city name.")
        return

    try:
        location = get_coordinates(city)
        if not location:
            print(f"Could not find location '{city}'.")
            return

        weather = get_current_weather(location["latitude"], location["longitude"])
        if not weather:
            print("Could not retrieve weather data right now.")
            return

        print(f"\nWeather in {location['name']}, {location['country']}:")
        print(f"Temperature: {weather.get('temperature')} °C")
        print(f"Wind Speed: {weather.get('windspeed')} km/h")
    except Exception as error:
        print(f"Error fetching weather: {error}")


if __name__ == "__main__":
    main()
