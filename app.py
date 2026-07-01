# app.py
import streamlit as st
import data_provider as dp
import charts as ch

# Konfiguracja layoutu strony
st.set_page_config(page_title="Dashboard Pogodowy PL", layout="wide")

# Wykorzystanie cachowania Streamlit
@st.cache_data
def get_cached_data():
    return dp.load_and_clean_data()

df = get_cached_data()

st.title("🌤️ Zaawansowana Aplikacja Analityczna: Klimat w Polsce (2025)")
st.markdown("Analiza parametrów meteorologicznych z wykorzystaniem rzeczywistych danych archiwalnych z *Open-Meteo API*.")

# WIDGETY FILTRUJĄCE (Sidebar)
with st.sidebar:
    st.header("⚙️ Filtry analizy")
    
    # Filtrujący 1: Wybór miast (Multiselect)
    miasta_options = sorted(df["miasto"].unique())
    wybrane_miasta = st.multiselect("Wybierz miasta:", options=miasta_options, default=miasta_options)
    
    # Filtrujący 2: Zakres temperatur (Slider)
    min_t, max_t = float(df["temperatura"].min()), float(df["temperatura"].max())
    zakres_temp = st.slider("Zakres dopuszczalnych temperatur (°C):", min_t, max_t, (min_t, max_t))
    
    # Filtrujący 3: Charakterystyka dnia (Selectbox)
    wybrany_typ_dnia = st.selectbox("Charakterystyka dnia:", options=["Wszystkie", "Suchy / Słoneczny", "Deszczowy"])

# Logika dynamicznego filtrowania
df_filtered = df[df["miasto"].isin(wybrane_miasta)]
df_filtered = df_filtered[(df_filtered["temperatura"] >= zakres_temp[0]) & (df_filtered["temperatura"] <= zakres_temp[1])]
if wybrany_typ_dnia != "Wszystkie":
    df_filtered = df_filtered[df_filtered["typ_dnia"] == wybrany_typ_dnia]

# PRZEMYŚLANY LAYOUT: Kolumny z metrykami KPI
kpi1, kpi2, kpi3 = st.columns(3)
kpi1.metric("Średnia temperatura okresu", f"{df_filtered['temperatura'].mean():.1f} °C")
kpi2.metric("Maksymalny poryw wiatru", f"{df_filtered['wiatr'].max():.1f} km/h")
kpi3.metric("Suma zarejestrowanych opadów", f"{df_filtered['opady'].sum():,.1f} mm")

# PRZEMYŚLANY LAYOUT: Zakładki (Tabs)
tab1, tab2, tab3 = st.tabs(["📈 Analiza Trendów", "📊 Dystrybucja i Statystyka", "🗺️ Ujęcie Przestrzenne i Relacje"])

with tab1:
    st.plotly_chart(ch.plot_temperature_trend(df_filtered), use_container_width=True)
    st.plotly_chart(ch.plot_precipitation_bar(df_filtered), use_container_width=True)

with tab2:
    col_left, col_right = st.columns(2)
    with col_left:
        st.plotly_chart(ch.plot_temperature_box(df_filtered), use_container_width=True)
    with col_right:
        st.plotly_chart(ch.plot_wind_histogram(df_filtered), use_container_width=True)

with tab3:
    st.plotly_chart(ch.plot_weather_map(df_filtered), use_container_width=True)
    
    with st.expander("🔍 Kliknij tutaj, aby zobaczyć macierz korelacji oraz surowy zbiór danych"):
        st.plotly_chart(ch.plot_correlation_heatmap(df_filtered), use_container_width=True)
        st.subheader("📋 Surowe dane wejściowe (po filtracji)")
        st.dataframe(df_filtered)