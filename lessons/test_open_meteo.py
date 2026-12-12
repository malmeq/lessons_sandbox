import requests
import csv
import json

# --- Параметры запроса ---
# Замените координаты на нужные (пример: Москва)
latitude = 47.24
longitude = 39.71

url = "https://api.open-meteo.com/v1/forecast"
params = {
    "latitude": latitude,
    "longitude": longitude,
    "daily": "temperature_2m_mean",
    "forecast_days": 8,
    "timezone": "auto"
}

try:
    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()  # Проверка на HTTP-ошибки
    data = response.json()

    # Извлекаем списки дат и температур
    dates = data["daily"]["time"]
    temps = data["daily"]["temperature_2m_mean"]
    unit = data["daily_units"]["temperature_2m_mean"]

    # Запись в CSV
    filename = "weather_forecast_8days.csv"
    with open(filename, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["date", f"temperature_mean_{unit}"])
        for date, temp in zip(dates, temps):
            writer.writerow([date, temp])

    print(f"Данные успешно сохранены в файл: {filename}")
    print(f"Получено дней: {len(dates)}")
    print(f"Единица измерения: {unit}")

except requests.exceptions.RequestException as e:
    print(f"Ошибка при выполнении запроса: {e}")
except (KeyError, json.JSONDecodeError) as e:
    print(f"Ошибка при разборе ответа API: {e}")

print(min(data["daily"]["temperature_2m_mean"]))
print(min(temps))
print(max(temps))
