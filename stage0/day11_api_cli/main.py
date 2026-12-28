import httpx
city = input("Nhập 1 thành phố: ")

lat = input("Nhập tọa độ: ")
lon = input("Nhập tọa độ: ")
try:
    resp = httpx.get("https://api.open-meteo.com/v1/forecast", params={"latitude": lat, "longitude": lon, "current_weather":True}, timeout=10)
    resp.raise_for_status()
except httpx.HTTPError:
    print("Lỗi mạng")
else:
    data = resp.json()
    weather = data['current_weather']
    print(f"Nhiệt độ tại {city} là: {weather['temperature']}")
    print(f"Tốc độ gió tại {city} là: {weather['windspeed']}")
    print(f"Thời gian tại {city} là: {weather['time']}")
