import requests

city = input("Enter a City: ")

url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}"

response = requests.get(url)
data = response.json()

if "results" in data and len(data["results"]) > 0:
    first_result = data["results"][0]
    lat = first_result["latitude"]
    lon = first_result["longitude"]

    print(f"City: {city}")
    print(f"Latitude: {lat}")
    print(f"Longitude: {lon}")
else:
    print("City not found")
