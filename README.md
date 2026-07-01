# 🌤️ Zaawansowana Aplikacja Analityczna: Klimat w Polsce (2025)

Projekt zaliczeniowy z przedmiotu **Zarządzanie Big Data** realizowany na uczelni WSB Merito. Aplikacja została zbudowana w języku Python przy użyciu frameworku **Streamlit** oraz biblioteki interaktywnych wykresów **Plotly**.

## 🚀 Działająca aplikacja online (Deployment)
Aplikacja została wdrożona i jest dostępna publicznie pod adresem:
👉 **https://big-data-projekt-i8hvtnn9xk4iyvygivo5wx.streamlit.app**

---

## 📊 O projekcie i funkcjonalnościach
Aplikacja pozwala na wielowymiarową analizę i porównanie warunków meteorologicznych w 5 głównych miastach Polski (Warszawa, Kraków, Wrocław, Gdańsk, Poznań). 

**Główne elementy systemu:**
* **Pozyskanie danych:** Automatyczny pobór rzeczywistych danych z zewnętrznego API.
* **Czyszczenie i transformacja danych:** Usuwanie duplikatów, obsługa braków oraz generowanie kolumn pochodnych (np. podział na typy dni: deszczowe/suche, ekstrakcja miesięcy).
* **Interaktywne filtry (min. 3):** Możliwość dynamicznego filtrowania danych według miast (multiselect), zakresu temperatur (slider) oraz charakterystyki opadów (selectbox).
* **Różnorodne wizualizacje (min. 5 typów wykresów):** 1. Wykres liniowy (szereg czasowy temperatur)
  2. Wykres słupkowy (miesięczna suma opadów)
  3. Wykres pudełkowy / Boxplot (zróżnicowanie temperatur)
  4. Histogram (częstotliwość prędkości wiatru)
  5. Mapa geograficzna (Scatter Mapbox przedstawiający rozkład temperatur w kraju)
  6. Heatmapa (macierz korelacji cech pogodowych)

---

## 🗄️ Źródło danych
Dane wykorzystane w projekcie są całkowicie prawdziwe i pochodzą z publicznego, darmowego archiwum **Open-Meteo API** (https://open-meteo.com) dla okresu od 1 stycznia do 1 czerwca 2025 roku.

---

## 📂 Struktura katalogów projektu
```text
zajecia-big-data/
├── pobierz_dane.py       # Skrypt do jednorazowego pobrania surowych danych z API
├── data_provider.py      # Moduł odpowiedzialny za wczytywanie i czyszczenie danych
├── charts.py             # Moduł generujący interaktywne wykresy Plotly
├── app.py                # Główny plik aplikacji Streamlit (Orkiestrator)
├── prawdziwa_pogoda_pl.csv # Pobierany z API plik z rzeczywistymi danymi
├── requirements.txt      # Wygenerowana lista zależności dla Streamlit Cloud
└── README.md             # Dokumentacja projektu (ten plik)
