from config import validate_config
from history import initialize_history
from ui import WeatherApp


def main():
    """
    Start the Weather Forecast Pro application.
    """

    # Check that the API key exists
    validate_config()

    # Make sure history storage exists
    initialize_history()

    # Start the application
    app = WeatherApp()

    app.mainloop()


if __name__ == "__main__":
    main()