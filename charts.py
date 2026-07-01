import plotly.express as px
import plotly.graph_objects as go

def plot_temperature_trend(df):
    # Typ 1: Wykres liniowy
    df_daily = df.groupby([df["data"].dt.date, "miasto"])["temperatura"].mean().reset_index()
    fig = px.line(df_daily, x="data", y="temperatura", color="miasto",
                  title="Średnia dzienna temperatura w czasie",
                  labels={"data": "Data", "temperatura": "Temperatura [°C]"})
    fig.update_layout(template="plotly_white")
    return fig

def plot_precipitation_bar(df):
    # Typ 2: Wykres słupkowy
    df_monthly = df.groupby(["miesiac_nazwa", "miasto"])["opady"].sum().reset_index()
    fig = px.bar(df_monthly, x="miesiac_nazwa", y="opady", color="miasto", barmode="group",
                 title="Suma opadów atmosferycznych w podziale na miesiące",
                 labels={"miesiac_nazwa": "Miesiąc", "opady": "Suma opadów [mm]"})
    fig.update_layout(template="plotly_white")
    return fig

def plot_temperature_box(df):
    # Typ 3: Wykres pudełkowy (Boxplot)
    fig = px.box(df, x="miasto", y="temperatura", color="miasto",
                 title="Zróżnicowanie i rozkład temperatur w miastach",
                 labels={"miasto": "Miasto", "temperatura": "Temperatura [°C]"})
    fig.update_layout(template="plotly_white")
    return fig

def plot_wind_histogram(df):
    # Typ 4: Histogram
    fig = px.histogram(df, x="wiatr", nbins=35, color="miasto",
                       title="Częstotliwość występowania określonych prędkości wiatru",
                       labels={"wiatr": "Prędkość wiatru [km/h]", "count": "Liczba odczytów"})
    fig.update_layout(template="plotly_white", barmode="overlay")
    fig.update_traces(opacity=0.6)
    return fig

def plot_weather_map(df):
    # Typ 5: Mapa geograficzna (Scatter Mapbox)
    df_geo = df.groupby(["miasto", "latitude", "longitude"])["temperatura"].mean().reset_index()
    fig = px.scatter_mapbox(
        df_geo, lat="latitude", lon="longitude", 
        size=df_geo["temperatura"].abs() + 5,
        color="temperatura", color_continuous_scale="Jet", 
        hover_name="miasto", zoom=5.1, 
        mapbox_style="open-street-map", height=500,
        title="Geograficzny rozkład średniej temperatury w Polsce"
    )
    return fig

def plot_correlation_heatmap(df):
    # Typ 6: Heatmapa macierzy korelacji
    corr_matrix = df[["temperatura", "wilgotnosc", "opady", "wiatr"]].corr()
    fig = px.imshow(corr_matrix, text_auto=".2f", color_continuous_scale="RdBu_r",
                    title="Macierz korelacji cech meteorologicznych")
    return fig