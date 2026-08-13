from datetime import datetime


# ============================================================
# TEMPERATURE
# ============================================================

def format_temperature(value):
    """
    Format a temperature value for display.
    """

    if value is None:
        return "--°"

    try:
        return f"{round(float(value))}°"
    except (ValueError, TypeError):
        return "--°"


# ============================================================
# WIND SPEED
# ============================================================

def format_wind_speed(value):
    """
    Format wind speed in km/h.

    OpenWeatherMap returns wind speed in m/s when
    metric units are used, so we convert it to km/h.
    """

    if value is None:
        return "-- km/h"

    try:
        kmh = float(value) * 3.6
        return f"{kmh:.1f} km/h"
    except (ValueError, TypeError):
        return "-- km/h"


def wind_speed_kmh(value):
    """
    Convert meters/second to kilometers/hour.
    """

    if value is None:
        return 0

    try:
        return float(value) * 3.6
    except (ValueError, TypeError):
        return 0


# ============================================================
# WIND DIRECTION
# ============================================================

def get_wind_direction(degrees):
    """
    Convert wind direction in degrees to a compass direction.
    """

    if degrees is None:
        return "--"

    try:
        degrees = float(degrees)
    except (ValueError, TypeError):
        return "--"

    directions = [
        "N",
        "NE",
        "E",
        "SE",
        "S",
        "SW",
        "W",
        "NW"
    ]

    index = round(degrees / 45) % 8

    return directions[index]


# ============================================================
# PRESSURE
# ============================================================

def format_pressure(value):
    """
    Format atmospheric pressure.
    """

    if value is None:
        return "-- hPa"

    try:
        return f"{int(value)} hPa"
    except (ValueError, TypeError):
        return "-- hPa"


# ============================================================
# VISIBILITY
# ============================================================

def format_visibility(value):
    """
    Format visibility in kilometers.
    """

    if value is None:
        return "-- km"

    try:
        return f"{float(value):.1f} km"
    except (ValueError, TypeError):
        return "-- km"


# ============================================================
# HUMIDITY
# ============================================================

def format_humidity(value):
    """
    Format humidity percentage.
    """

    if value is None:
        return "--%"

    try:
        return f"{int(value)}%"
    except (ValueError, TypeError):
        return "--%"


# ============================================================
# RAIN
# ============================================================

def format_rain(value):
    """
    Format rainfall amount.
    """

    if value is None:
        return "0 mm"

    try:
        return f"{float(value):.1f} mm"
    except (ValueError, TypeError):
        return "0 mm"


# ============================================================
# DATE
# ============================================================

def get_today_date():
    """
    Return today's date in a readable format.
    """

    return datetime.now().strftime(
        "%A, %d %B %Y"
    )


def get_short_date():
    """
    Return today's date in short format.
    """

    return datetime.now().strftime(
        "%d %b %Y"
    )


def format_forecast_date(date_text):
    """
    Convert a date string into a compact display format.

    Input:
        13 Aug

    Output:
        13 Aug
    """

    if not date_text:
        return "--"

    return date_text


# ============================================================
# DAY NAME
# ============================================================

def get_day_label(day_name):
    """
    Convert a full weekday name to a short label.
    """

    if not day_name:
        return "--"

    days = {
        "Monday": "Mon",
        "Tuesday": "Tue",
        "Wednesday": "Wed",
        "Thursday": "Thu",
        "Friday": "Fri",
        "Saturday": "Sat",
        "Sunday": "Sun"
    }

    return days.get(
        day_name,
        day_name[:3]
    )


# ============================================================
# CURRENT TIME
# ============================================================

def get_current_time():
    """
    Return current local time.
    """

    return datetime.now().strftime(
        "%I:%M %p"
    )


# ============================================================
# LAST UPDATED
# ============================================================

def get_last_updated():
    """
    Return the current time as the dashboard's
    last-updated timestamp.
    """

    return datetime.now().strftime(
        "%I:%M %p"
    )


# ============================================================
# CAPITALIZE WEATHER DESCRIPTION
# ============================================================

def clean_weather_description(description):
    """
    Convert a weather description into title case.
    """

    if not description:
        return "--"

    return str(description).title()


# ============================================================
# CITY NAME
# ============================================================

def clean_city_name(city):
    """
    Clean user-entered city names.
    """

    if not city:
        return ""

    return " ".join(
        city.strip().split()
    )


# ============================================================
# AQI LABEL
# ============================================================

def get_aqi_label(aqi):
    """
    Convert OpenWeatherMap AQI value into a readable label.
    """

    labels = {
        1: "Good",
        2: "Fair",
        3: "Moderate",
        4: "Poor",
        5: "Very Poor"
    }

    try:
        aqi = int(aqi)
    except (ValueError, TypeError):
        return "Unknown"

    return labels.get(
        aqi,
        "Unknown"
    )


# ============================================================
# AQI DESCRIPTION
# ============================================================

def get_aqi_description(aqi):
    """
    Return a short AQI description.
    """

    descriptions = {
        1: "Air quality is good.",
        2: "Air quality is acceptable.",
        3: "Sensitive groups should take care.",
        4: "Air quality may affect health.",
        5: "Air quality is very poor."
    }

    try:
        aqi = int(aqi)
    except (ValueError, TypeError):
        return "Air quality information unavailable."

    return descriptions.get(
        aqi,
        "Air quality information unavailable."
    )


# ============================================================
# WEATHER ICON MAPPING
# ============================================================

def get_weather_emoji(weather_id):
    """
    Return an emoji based on OpenWeatherMap weather ID.
    This will be used as a fallback when an image icon
    isn't available.
    """

    try:
        weather_id = int(weather_id)
    except (ValueError, TypeError):
        return "🌤️"

    # Thunderstorm
    if 200 <= weather_id <= 232:
        return "⛈️"

    # Drizzle
    if 300 <= weather_id <= 321:
        return "🌦️"

    # Rain
    if 500 <= weather_id <= 531:
        return "🌧️"

    # Snow
    if 600 <= weather_id <= 622:
        return "❄️"

    # Atmosphere
    if 701 <= weather_id <= 781:
        return "🌫️"

    # Clear
    if weather_id == 800:
        return "☀️"

    # Clouds
    if 801 <= weather_id <= 804:
        return "☁️"

    return "🌤️"


# ============================================================
# WEATHER COLOR CATEGORY
# ============================================================

def get_weather_category(weather_id):
    """
    Return a simple weather category.
    """

    try:
        weather_id = int(weather_id)
    except (ValueError, TypeError):
        return "default"

    if 200 <= weather_id <= 232:
        return "storm"

    if 300 <= weather_id <= 321:
        return "drizzle"

    if 500 <= weather_id <= 531:
        return "rain"

    if 600 <= weather_id <= 622:
        return "snow"

    if 701 <= weather_id <= 781:
        return "mist"

    if weather_id == 800:
        return "clear"

    if 801 <= weather_id <= 804:
        return "clouds"

    return "default"


# ============================================================
# SAFE VALUE
# ============================================================

def safe_value(value, fallback="--"):
    """
    Return a fallback when a value is empty or unavailable.
    """

    if value is None:
        return fallback

    if isinstance(value, str) and not value.strip():
        return fallback

    return value


# ============================================================
# CLAMP VALUE
# ============================================================

def clamp(value, minimum, maximum):
    """
    Keep a numeric value between minimum and maximum.
    """

    try:
        return max(
            minimum,
            min(
                maximum,
                value
            )
        )
    except (TypeError, ValueError):
        return minimum