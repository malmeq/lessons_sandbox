import requests
import json
import time
import pandas as pd


# weather = requests.get("https://api.open-meteo.com/v1/forecast?latitude=52.52&longitude=13.41&current=temperature_2m,wind_speed_10m&hourly=temperature_2m,relative_humidity_2m,wind_speed_10m")
#
# weather_json = weather.json()
# print(weather.json())

# with open ("weather.json", "w", encoding = "utf-8") as f:
#     data_w = json.dump(weather_json, f, indent = 4)

# current = weather_json["current"]
#
# weather_list = []
#
# for i in range(2):
#     weather = requests.get("https://api.open-meteo.com/v1/forecast?latitude=52.52&longitude=13.41&current=temperature_2m,wind_speed_10m&hourly=temperature_2m,relative_humidity_2m,wind_speed_10m")
#     current = (weather.json()["current"])
#     weather_list.append(current)
#     time.sleep(1)
#
# print(weather_list)
#


url = "https://api.open-meteo.com/v1/forecast"

params = {
    "latitude": 47.24,
    "longitude": 39.71,
    "current": "temperature_2m,relative_humidity_2m,wind_speed_10m",
    "timezone": "auto"
}

response = requests.get(url, params=params)

weather = response.json()

weather_data = pd.DataFrame(weather)

weather_data.to_csv("weather_data.csv", index=False)

print(weather_data)

