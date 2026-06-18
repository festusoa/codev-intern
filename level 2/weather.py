import requests

def get_weather(city_name, lat, lon):
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": lat,
        "longitude": lon,
        "current_weather": "true",
        "timezone": "auto"
    }

    try:
        print(f"Fetching weather data for {city_name}...")
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()  # Raises an error for 4xx or 5xx status codes

        data = response.json()
        current = data.get("current_weather")

        if current:
            temp = current.get("temperature")
            wind = current.get("windspeed")
            time = current.get("time")

            print("-" * 30)
            print(f"Weather in {city_name}:")
            print(f"Temperature: {temp}°C")
            print(f"Wind Speed:  {wind} km/h")
            print(f"Last Updated: {time}")
            print("-" * 30)
        else:
            print("Error: Could not find weather data in the response.")

    except requests.exceptions.HTTPError as http_err:
        print(f"HTTP error occurred: {http_err}")
    except requests.exceptions.ConnectionError:
        print("Error: Could not connect to the internet. Please check your connection.")
    except requests.exceptions.Timeout:
        print("Error: The request timed out. The server might be busy.")
    except requests.exceptions.RequestException as err:
        print(f"An unexpected error occurred: {err}")

if __name__ == "__main__":
    get_weather("New York", 40.7128, -74.0060)