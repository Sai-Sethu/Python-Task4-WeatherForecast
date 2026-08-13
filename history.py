import json
import os


# ============================================================
# FILE LOCATION
# ============================================================

HISTORY_FILE = os.path.join(
    os.path.dirname(__file__),
    "data",
    "history.json"
)


# ============================================================
# CREATE DATA FOLDER / FILE
# ============================================================

def initialize_history():
    """
    Create the data folder and history file if they
    do not already exist.
    """

    folder = os.path.dirname(HISTORY_FILE)

    if not os.path.exists(folder):
        os.makedirs(folder)

    if not os.path.exists(HISTORY_FILE):

        default_data = {
            "recent": [],
            "favorites": []
        }

        save_history(default_data)


# ============================================================
# READ HISTORY
# ============================================================

def load_history():
    """
    Load recent searches and favorite cities.
    """

    initialize_history()

    try:

        with open(
            HISTORY_FILE,
            "r",
            encoding="utf-8"
        ) as file:

            data = json.load(file)

        if not isinstance(data, dict):
            return {
                "recent": [],
                "favorites": []
            }

        data.setdefault("recent", [])
        data.setdefault("favorites", [])

        return data

    except (
        json.JSONDecodeError,
        OSError
    ):

        return {
            "recent": [],
            "favorites": []
        }


# ============================================================
# SAVE HISTORY
# ============================================================

def save_history(data):
    """
    Save history data to history.json.
    """

    folder = os.path.dirname(HISTORY_FILE)

    if not os.path.exists(folder):
        os.makedirs(folder)

    try:

        with open(
            HISTORY_FILE,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                data,
                file,
                indent=4,
                ensure_ascii=False
            )

    except OSError:
        pass


# ============================================================
# RECENT SEARCHES
# ============================================================

def add_recent_city(city):
    """
    Add a city to recent searches.

    The newest search appears first.
    Duplicate cities are removed.
    """

    if not city:
        return

    city = city.strip()

    if not city:
        return

    data = load_history()

    recent = data.get("recent", [])

    # Remove existing occurrence
    recent = [
        item for item in recent
        if item.lower() != city.lower()
    ]

    # Add newest search at the beginning
    recent.insert(0, city)

    # Keep only the latest 8 searches
    recent = recent[:8]

    data["recent"] = recent

    save_history(data)


def get_recent_cities():
    """
    Return the list of recent searches.
    """

    data = load_history()

    return data.get(
        "recent",
        []
    )


def remove_recent_city(city):
    """
    Remove one city from recent searches.
    """

    if not city:
        return

    data = load_history()

    data["recent"] = [
        item for item in data.get("recent", [])
        if item.lower() != city.lower()
    ]

    save_history(data)


def clear_recent_cities():
    """
    Remove all recent searches.
    """

    data = load_history()

    data["recent"] = []

    save_history(data)


# ============================================================
# FAVORITE CITIES
# ============================================================

def add_favorite_city(city):
    """
    Add a city to favorites.
    """

    if not city:
        return False

    city = city.strip()

    if not city:
        return False

    data = load_history()

    favorites = data.get(
        "favorites",
        []
    )

    # Prevent duplicates
    for favorite in favorites:

        if favorite.lower() == city.lower():
            return False

    favorites.append(city)

    # Maximum 8 favorite cities
    favorites = favorites[:8]

    data["favorites"] = favorites

    save_history(data)

    return True


def remove_favorite_city(city):
    """
    Remove a city from favorites.
    """

    if not city:
        return

    data = load_history()

    data["favorites"] = [
        item for item in data.get("favorites", [])
        if item.lower() != city.lower()
    ]

    save_history(data)


def get_favorite_cities():
    """
    Return all favorite cities.
    """

    data = load_history()

    return data.get(
        "favorites",
        []
    )


def is_favorite(city):
    """
    Check whether a city is already a favorite.
    """

    if not city:
        return False

    favorites = get_favorite_cities()

    return any(
        favorite.lower() == city.strip().lower()
        for favorite in favorites
    )


# ============================================================
# TOGGLE FAVORITE
# ============================================================

def toggle_favorite(city):
    """
    Add a city if it isn't a favorite.
    Remove it if it already is.

    Returns:
        True  -> city is now a favorite
        False -> city is no longer a favorite
    """

    if is_favorite(city):

        remove_favorite_city(city)

        return False

    else:

        add_favorite_city(city)

        return True


# ============================================================
# CLEAR EVERYTHING
# ============================================================

def clear_all_history():
    """
    Clear both recent searches and favorites.
    """

    data = {
        "recent": [],
        "favorites": []
    }

    save_history(data)


# ============================================================
# INITIALIZE ON IMPORT
# ============================================================

initialize_history()