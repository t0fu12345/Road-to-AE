import os

import httpx
from dotenv import load_dotenv


def call_api(city_name):
    lat, lon = cities[city_name]
    try:
        resp = httpx.get(
            api_url,
            params={"latitude": lat, "longitude": lon, "current_weather": True},
            timeout=timeout,
        )
        resp.raise_for_status()
    except httpx.HTTPError:
        print("Lỗi mạng")
    else:
        data = resp.json()
        weather = data["current_weather"]
        print(f"Nhiệt độ tại {city_name} là: {weather['temperature']}")
        print(f"Tốc độ gió tại {city_name} là: {weather['windspeed']}")
        print(f"Thời gian tại {city_name} là: {weather['time']}")


load_dotenv()
api_url = os.getenv("WEATHER_API_URL", "https://api.open-meteo.com/v1/forecast")
timeout = int(os.getenv("REQUEST_TIMEOUT", "10"))
default_city = os.getenv("DEFAULT_CITY", "Ha Noi")

cities = {
    "Ha Noi": (21.0285, 105.8542),
    "TP.HCM": (10.8231, 106.6297),
    "Da Nang": (16.0544, 108.2022),
}

while True:
    city_names = list(cities.keys())
    print("Các thành phố có sẵn")
    for idx, c in enumerate(city_names, start=1):
        print(f"{idx}. {c}")
    print("Chọn q để thoát")
    choice = input("Chọn thành phố số: ").strip()

    if choice.isdigit() and 1 <= int(choice) <= len(city_names):
        city_name = city_names[int(choice) - 1]
        call_api(city_name)
    elif choice == "":
        city_name = default_city
        call_api(city_name)
    elif choice == "q":
        break
    else:
        print("Lựa chọn ko hợp lệ")
