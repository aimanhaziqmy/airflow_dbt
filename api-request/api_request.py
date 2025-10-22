import requests
api_key = "b0215c6ab7d011a55c1b8a1ab391dd7f"
api_url = f"http://api.weatherstack.com/current?access_key={api_key}&query=New York"

def fetch_data():
    print("Fetching weather data from weatherstack API...")
    try:
        response = requests.get(api_url)
        response.raise_for_status()
        print("API response received successfully")
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"An error occurred: {e}")
        raise



def mock_fetch_data():
    return {'request': {'type': 'City', 'query': 'New York, United States of America', 'language': 'en', 'unit': 'm'}, 'location': {'name': 'New York', 'country': 'United States of America', 'region': 'New York', 'lat': '40.714', 'lon': '-74.006', 'timezone_id': 'America/New_York', 'localtime': '2025-10-20 00:11', 'localtime_epoch': 1760919060, 'utc_offset': '-4.0'}, 'current': {'observation_time': '04:11 AM', 'temperature': 18, 'weather_code': 116, 'weather_icons': ['https://cdn.worldweatheronline.com/images/wsymbols01_png_64/wsymbol_0004_black_low_cloud.png'], 'weather_descriptions': ['Partly cloudy'], 'astro': {'sunrise': '07:13 AM', 'sunset': '06:08 PM', 'moonrise': '06:21 AM', 'moonset': '05:32 PM', 'moon_phase': 'Waning Crescent', 'moon_illumination': 2}, 'air_quality': {'co': '121.85', 'no2': '6.55', 'o3': '89', 'so2': '2.55', 'pm2_5': '5.35', 'pm10': '6.75', 'us-epa-index': '1', 'gb-defra-index': '1'}, 'wind_speed': 30, 'wind_degree': 171, 'wind_dir': 'S', 'pressure': 1011, 'precip': 0, 'humidity': 81, 'cloudcover': 50, 'feelslike': 18, 'uv_index': 0, 'visibility': 16, 'is_day': 'no'}}
