import requests
from datetime import datetime
from config import (
    API_KEY,
    CURRENT_WEATHER_URL,
    FORECAST_URL,
    REQUEST_TIMEOUT,
)


# ============================================================
# BASIC REQUEST HELPER
# ============================================================

def make_request(url, params):
    """
    Send a GET request to OpenWeatherMap and return JSON data.
    """

    try:
        response = requests.get(
            url,
            params=params,
            timeout=REQUEST_TIMEOUT
        )

        response.raise_for_status()

        return response.json()

    except requests.exceptions.HTTPError as error:
        try:
            message = response.json().get("message", "API request failed.")
        except Exception:
            message = "API request failed."

        raise Exception(f"{message}") from error

    except requests.exceptions.ConnectionError as error:
        raise Exception(
            "Unable to connect to the weather service.\n"
            "Please check your internet connection."
        ) from error

    except requests.exceptions.Timeout as error:
        raise Exception(
            "The weather service took too long to respond."
        ) from error

    except requests.exceptions.RequestException as error:
        raise Exception(
            "Unable to retrieve weather information."
        ) from error


# ============================================================
# CURRENT WEATHER
# ============================================================

def get_current_weather(city):
    """
    Get current weather information for a city.
    """

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric",
    }

    data = make_request(CURRENT_WEATHER_URL, params)

    weather = data["weather"][0]
    main = data["main"]
    wind = data["wind"]
    sys = data["sys"]

    current_weather = {
        "city": data.get("name", city),
        "country": sys.get("country", ""),

        "temperature": round(main.get("temp", 0)),
        "feels_like": round(main.get("feels_like", 0)),
        "temp_min": round(main.get("temp_min", 0)),
        "temp_max": round(main.get("temp_max", 0)),

        "condition": weather.get("main", ""),
        "description": weather.get("description", "").title(),

        "weather_id": weather.get("id", 0),
        "icon": weather.get("icon", ""),

        "humidity": main.get("humidity", 0),
        "pressure": main.get("pressure", 0),

        "wind_speed": round(wind.get("speed", 0), 1),
        "wind_direction": wind.get("deg", 0),

        "visibility": round(
            data.get("visibility", 0) / 1000,
            1
        ),

        "sunrise": format_time(sys.get("sunrise")),
        "sunset": format_time(sys.get("sunset")),

        "timezone": data.get("timezone", 0),

        "latitude": data.get("coord", {}).get("lat"),
        "longitude": data.get("coord", {}).get("lon"),

        "timestamp": data.get("dt"),
    }

    return current_weather


# ============================================================
# 5-DAY / 3-HOUR FORECAST
# ============================================================

def get_forecast(city):
    """
    Get OpenWeatherMap 5-day forecast and convert the
    3-hour forecast data into one forecast card per day.
    """

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric",
    }

    data = make_request(FORECAST_URL, params)

    forecast_list = data.get("list", [])

    if not forecast_list:
        raise Exception("No forecast data was returned.")

    daily_data = {}

    for item in forecast_list:

        timestamp = item.get("dt")

        if not timestamp:
            continue

        date = datetime.fromtimestamp(timestamp).date()

        if date not in daily_data:
            daily_data[date] = []

        daily_data[date].append(item)

    forecast = []

    for date, entries in daily_data.items():

        temperatures = [
            item["main"]["temp"]
            for item in entries
            if "main" in item and "temp" in item["main"]
        ]

        humidity_values = [
            item["main"]["humidity"]
            for item in entries
            if "main" in item and "humidity" in item["main"]
        ]

        wind_values = [
            item["wind"]["speed"]
            for item in entries
            if "wind" in item and "speed" in item["wind"]
        ]

        rain_values = []

        for item in entries:

            rain_data = item.get("rain", {})

            # OpenWeatherMap gives rain volume over 3 hours
            rain_amount = rain_data.get("3h", 0)

            rain_values.append(rain_amount)

        # Pick the forecast entry closest to noon.
        representative = min(
            entries,
            key=lambda item: abs(
                datetime.fromtimestamp(item["dt"]).hour - 12
            )
        )

        weather = representative["weather"][0]

        forecast_day = {
            "date": date.strftime("%d %b"),
            "day": date.strftime("%A"),

            "temp_min": round(min(temperatures)) if temperatures else 0,
            "temp_max": round(max(temperatures)) if temperatures else 0,

            "humidity": round(
                sum(humidity_values) / len(humidity_values)
            ) if humidity_values else 0,

            "wind_speed": round(
                sum(wind_values) / len(wind_values),
                1
            ) if wind_values else 0,

            "rain": round(
                sum(rain_values),
                1
            ),

            "condition": weather.get("main", ""),
            "description": weather.get(
                "description",
                ""
            ).title(),

            "weather_id": weather.get("id", 0),
            "icon": weather.get("icon", ""),
        }

        forecast.append(forecast_day)

    # Sort chronologically
    forecast.sort(
        key=lambda item: datetime.strptime(
            item["date"],
            "%d %b"
        )
    )

    # We only need 5 days.
    return forecast[:5]


# ============================================================
# AIR QUALITY
# ============================================================

def get_air_quality(latitude, longitude):
    """
    Get Air Quality Index information using the
    OpenWeatherMap Air Pollution API.
    """

    url = (
        "https://api.openweathermap.org/data/2.5/"
        "air_pollution"
    )

    params = {
        "lat": latitude,
        "lon": longitude,
        "appid": API_KEY,
    }

    data = make_request(url, params)

    air_data = data.get("list", [])

    if not air_data:
        return {
            "aqi": 1,
            "label": "Good",
            "description": "Good air quality.",
        }

    aqi = air_data[0]["main"].get("aqi", 1)

    aqi_information = {
        1: {
            "label": "Good",
            "description": "Pleasant weather for outdoor activities.",
        },

        2: {
            "label": "Fair",
            "description": "Air quality is acceptable for most people.",
        },

        3: {
            "label": "Moderate",
            "description": "Sensitive people should limit prolonged outdoor activity.",
        },

        4: {
            "label": "Poor",
            "description": "Consider reducing prolonged outdoor activity.",
        },

        5: {
            "label": "Very Poor",
            "description": "Avoid prolonged outdoor activity if possible.",
        },
    }

    info = aqi_information.get(
        aqi,
        aqi_information[1]
    )

    return {
        "aqi": aqi,
        "label": info["label"],
        "description": info["description"],
    }


# ============================================================
# COMPLETE WEATHER DATA
# ============================================================

def get_weather(city):
    """
    Retrieve all weather information required by the dashboard.
    """

    current = get_current_weather(city)

    forecast = get_forecast(city)

    try:
        air_quality = get_air_quality(
            current["latitude"],
            current["longitude"]
        )

    except Exception:
        # AQI should not prevent the main weather
        # dashboard from loading.
        air_quality = {
            "aqi": 1,
            "label": "Good",
            "description": "Air quality information unavailable.",
        }

    return {
        "current": current,
        "forecast": forecast,
        "air_quality": air_quality,
    }


# ============================================================
# TIME FORMATTING
# ============================================================

def format_time(timestamp):
    """
    Convert a Unix timestamp into a readable time.
    """

    if not timestamp:
        return "--:--"

    return datetime.fromtimestamp(timestamp).strftime(
        "%I:%M %p"
    )


# ============================================================
# WEATHER ICON URL
# ============================================================

def get_icon_url(icon_code):
    """
    Return the OpenWeatherMap weather icon URL.
    """

    if not icon_code:
        return ""

    return (
        f"https://openweathermap.org/img/wn/"
        f"{icon_code}@2x.png"
    )


# ============================================================
# WEATHER ADVICE
# ============================================================

def get_weather_advice(weather):
    """
    Generate a small message for the AQI/advice strip.
    """

    condition = weather.get(
        "condition",
        ""
    ).lower()

    temperature = weather.get(
        "temperature",
        0
    )

    if "rain" in condition or "drizzle" in condition:
        return "Carry an umbrella today."

    if "thunderstorm" in condition:
        return "Thunderstorms expected. Stay safe outdoors."

    if temperature >= 35:
        return "Stay hydrated and avoid prolonged outdoor activity."

    if temperature <= 15:
        return "Cool weather today. Consider carrying a light jacket."

    if "clear" in condition:
        return "Pleasant weather for outdoor activities."

    if "cloud" in condition:
        return "Partly cloudy conditions today."

    return "Have a great day outdoors!"


def get_activity_tip(weather):
    """
    Generate an outdoor activity tip.
    """

    condition = weather.get(
        "condition",
        ""
    ).lower()

    temperature = weather.get(
        "temperature",
        0
    )

    if "rain" in condition or "drizzle" in condition:
        return "Tip: Consider indoor activities today!"

    if "thunderstorm" in condition:
        return "Tip: Avoid outdoor activities during storms!"

    if temperature >= 35:
        return "Tip: Stay cool and hydrated!"

    if temperature <= 15:
        return "Tip: Dress warmly for outdoor activities!"

    return "Tip: Great day for outdoor activities!"