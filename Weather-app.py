import requests



city = input("Enter a City: ")

url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}"

response = requests.get(url)
data = response.json()

if "results" in data and len(data["results"]) > 0:
    first_result = data["results"][0]
    lat = first_result["latitude"]
    lon = first_result["longitude"]

    weather_url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"
    weather_response = requests.get(weather_url)
    weather_data = weather_response.json()

    if "current_weather" in weather_data:
        temperature = weather_data["current_weather"]["temperature"]
        print(f"Current Temperature in {city}: {temperature}°C")
    else:
        print("Weather data not available") 
else:
    print("City not found")
