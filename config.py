import os
from dotenv import load_dotenv

# Load variables from .env
load_dotenv()

# OpenWeatherMap API key
API_KEY = os.getenv("OPENWEATHER_API_KEY")

# OpenWeatherMap endpoints
CURRENT_WEATHER_URL = "https://api.openweathermap.org/data/2.5/weather"
FORECAST_URL = "https://api.openweathermap.org/data/2.5/forecast"

# Application settings
APP_NAME = "Weather Forecast Pro"
DEFAULT_CITY = "Hyderabad"

# Units
TEMPERATURE_UNIT = "metric"

# Request timeout
REQUEST_TIMEOUT = 10


def validate_config():
    """
    Check whether the API key is available.
    """

    if not API_KEY:
        raise ValueError(
            "OPENWEATHER_API_KEY was not found.\n\n"
            "Please add your API key to the .env file."
        )

    return True