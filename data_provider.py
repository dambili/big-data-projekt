import pandas as pd
import numpy as np

def load_and_clean_data(file_path="prawdziwa_pogoda_pl.csv"):
    # Wczytanie z automatycznym parsowaniem daty
    df = pd.read_csv(file_path, parse_dates=["data"])
    
    # Czyszczenie danych - usunięcie ewentualnych duplikatów
    df = df.drop_duplicates()
    
    # Obsługa potencjalnych braków danych (na wypadek błędów API)
    df["temperatura"] = df["temperatura"].fillna(df["temperatura"].median())
    df["opady"] = df["opady"].fillna(0)
    
    # Tworzenie wymaganych kolumn pochodnych (Transformacja)
    df["miesiac_nazwa"] = df["data"].dt.strftime("%B")
    df["godzina"] = df["data"].dt.hour
    df["typ_dnia"] = np.where(df["opady"] > 0, "Deszczowy", "Suchy / Słoneczny")
    
    return df