import requests
import pandas as pd

miasta = {
    "Warszawa": (52.2297, 21.0122),
    "Kraków": (50.0647, 19.9450),
    "Wrocław": (51.1079, 17.0385),
    "Gdańsk": (54.3520, 18.6466),
    "Poznań": (52.4064, 16.9252),
}

all_frames = []

print("Pobieranie danych z Open-Meteo API...")
for miasto, (lat, lon) in miasta.items():
    url = (
        f"https://archive-api.open-meteo.com/v1/archive"
        f"?latitude={lat}&longitude={lon}"
        f"&start_date=2025-01-01&end_date=2025-06-01"
        f"&hourly=temperature_2m,relative_humidity_2m,precipitation,wind_speed_10m"
    )
    res = requests.get(url)
    data = res.json()
    
    df_miasto = pd.DataFrame({
        "data": pd.to_datetime(data["hourly"]["time"]),
        "temperatura": data["hourly"]["temperature_2m"],
        "wilgotnosc": data["hourly"]["relative_humidity_2m"],
        "opady": data["hourly"]["precipitation"],
        "wiatr": data["hourly"]["wind_speed_10m"],
        "miasto": miasto,
        "latitude": lat,
        "longitude": lon
    })
    all_frames.append(df_miasto)

df_total = pd.concat(all_frames, ignore_index=True)
df_total.to_csv("prawdziwa_pogoda_pl.csv", index=False)
print("Sukces! Wygenerowano plik 'prawdziwa_pogoda_pl.csv'.")