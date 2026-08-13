import tkinter as tk
from tkinter import messagebox
import customtkinter as ctk
import threading
import requests
from PIL import Image
from io import BytesIO
from datetime import datetime

from weather_api import (
    get_weather,
    get_icon_url,
    get_weather_advice,
    get_activity_tip,
)

from history import (
    get_recent_cities,
    get_favorite_cities,
    add_recent_city,
    toggle_favorite,
    is_favorite,
    clear_recent_cities,
)

from utils import (
    format_temperature,
    format_wind_speed,
    format_pressure,
    format_visibility,
    format_humidity,
    format_rain,
    get_last_updated,
    get_weather_emoji,
)


# ============================================================
# APPEARANCE
# ============================================================

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")


# ============================================================
# COLORS
# ============================================================

COLORS = {
    # Sidebar
    "sidebar": "#10204A",
    "sidebar_hover": "#263B78",
    "sidebar_active": "#4169E1",

    # Main
    "background": "#F4F7FC",
    "white": "#FFFFFF",

    # Blue
    "primary": "#4169E1",
    "primary_dark": "#3155C9",
    "blue": "#1680F7",
    "light_blue": "#E8F2FF",

    # Teal
    "teal": "#10AD9D",
    "light_teal": "#E5F8F5",

    # Orange
    "orange": "#FF9800",
    "light_orange": "#FFF1DD",

    # Purple
    "purple": "#6630D9",
    "light_purple": "#F0E9FF",

    # Green
    "green": "#2CA35C",
    "light_green": "#EAF8EE",

    # Red
    "red": "#E64C4C",
    "light_red": "#FDEAEA",

    # Yellow
    "yellow": "#F7B718",
    "light_yellow": "#FFF7D8",

    # Text
    "text": "#14213D",
    "secondary_text": "#68758D",
    "muted": "#9AA5B8",

    # Border
    "border": "#DDE5F0",

    # Dark theme
    "dark_background": "#0B1224",
    "dark_card": "#131D35",
    "dark_border": "#293856",
    "dark_text": "#F5F7FF",
    "dark_secondary": "#AAB7D2",
    "night_blue": "#17264A",
    "night_hover": "#243968",   
}


# ============================================================
# MAIN APPLICATION
# ============================================================

class WeatherApp(ctk.CTk):

    def __init__(self):

        super().__init__()

        self.title("Weather Forecast Pro")

        self.geometry("1450x900")
        self.minsize(1180, 720)

        self.current_city = "Hyderabad"
        self.weather_data = None

        self.dark_mode = False

        self.icon_cache = {}

        self.configure(
            fg_color=COLORS["background"]
        )

        self.build_layout()

        self.load_initial_weather()


    # ========================================================
    # MAIN LAYOUT
    # ========================================================

    def build_layout(self):

        self.grid_columnconfigure(
            0,
            weight=0
        )

        self.grid_columnconfigure(
            1,
            weight=1
        )

        self.grid_rowconfigure(
            0,
            weight=1
        )

        # Sidebar
        self.create_sidebar()

        # Main area
        self.main_area = ctk.CTkFrame(
            self,
            fg_color="transparent",
            corner_radius=0
        )

        self.main_area.grid(
            row=0,
            column=1,
            sticky="nsew",
            padx=(24, 18),
            pady=10
        )

        self.main_area.grid_columnconfigure(
            0,
            weight=1
        )

        self.main_area.grid_rowconfigure(
            3,
            weight=1
        )

        self.create_header()

        self.create_search_bar()

        self.create_weather_dashboard()

        self.create_forecast_section()


    # ========================================================
    # SIDEBAR
    # ========================================================

    def create_sidebar(self):

        self.sidebar = ctk.CTkFrame(
            self,
            width=218,
            fg_color=COLORS["sidebar"],
            corner_radius=0
        )

        self.sidebar.grid(
            row=0,
            column=0,
            sticky="nsew"
        )

        self.sidebar.grid_propagate(False)

        # ----------------------------------------------------
        # LOGO
        # ----------------------------------------------------

        logo_frame = ctk.CTkFrame(
            self.sidebar,
            fg_color="transparent"
        )

        logo_frame.pack(
            fill="x",
            padx=20,
            pady=(25, 18)
        )

        ctk.CTkLabel(
            logo_frame,
            text="☁",
            font=ctk.CTkFont(
                size=27,
                weight="bold"
            ),
            text_color="#FFFFFF"
        ).pack(
            side="left"
        )

        ctk.CTkLabel(
            logo_frame,
            text="Weather\nForecast Pro",
            font=ctk.CTkFont(
                size=15,
                weight="bold"
            ),
            text_color="#FFFFFF",
            justify="left"
        ).pack(
            side="left",
            padx=(9, 0)
        )

        # ----------------------------------------------------
        # MAIN MENU
        # ----------------------------------------------------

        ctk.CTkLabel(
            self.sidebar,
            text="MAIN MENU",
            font=ctk.CTkFont(
                size=10,
                weight="bold"
            ),
            text_color="#7181A6",
            anchor="w"
        ).pack(
            fill="x",
            padx=28,
            pady=(0, 5)
        )

        self.dashboard_button = ctk.CTkButton(
            self.sidebar,
            text="⌂   Dashboard",
            height=42,
            corner_radius=9,
            anchor="w",
            fg_color=COLORS["sidebar_active"],
            hover_color="#5077E8",
            text_color="#FFFFFF",
            font=ctk.CTkFont(
                size=12,
                weight="bold"
            ),
            command=self.show_dashboard
        )

        self.dashboard_button.pack(
            fill="x",
            padx=15,
            pady=2
        )

        self.favorite_button = ctk.CTkButton(
            self.sidebar,
            text="★   Favorite Cities",
            height=39,
            corner_radius=8,
            anchor="w",
            fg_color="transparent",
            hover_color=COLORS["sidebar_hover"],
            text_color="#FFFFFF",
            font=ctk.CTkFont(size=13),
            command=self.show_favorites
        )

        self.favorite_button.pack(
            fill="x",
            padx=15,
            pady=2
        )

        # ----------------------------------------------------
        # FAVORITES LIST
        # ----------------------------------------------------

        ctk.CTkLabel(
            self.sidebar,
            text="FAVORITE CITIES",
            font=ctk.CTkFont(
                size=10,
                weight="bold"
            ),
            text_color="#7181A6",
            anchor="w"
        ).pack(
            fill="x",
            padx=28,
            pady=(11, 4)
        )

        self.favorites_frame = ctk.CTkFrame(
            self.sidebar,
            fg_color="transparent"
        )

        self.favorites_frame.pack(
            fill="x",
            padx=15
        )

        # ----------------------------------------------------
        # RECENT SEARCHES
        # ----------------------------------------------------

        ctk.CTkLabel(
            self.sidebar,
            text="RECENT SEARCHES",
            font=ctk.CTkFont(
                size=9,
                weight="bold"
            ),
            text_color="#7181A6",
            anchor="w"
        ).pack(
            fill="x",
            padx=28,
            pady=(13, 4)
        )

        self.recent_frame = ctk.CTkFrame(
            self.sidebar,
            fg_color="transparent"
        )

        self.recent_frame.pack(
            fill="x",
            padx=15
        )

        self.refresh_sidebar_lists()

        # ----------------------------------------------------
        # BOTTOM
        # ----------------------------------------------------

        bottom = ctk.CTkFrame(
            self.sidebar,
            fg_color="transparent"
        )

        bottom.pack(
            side="bottom",
            fill="x",
            padx=15,
            pady=17
        )

        self.clear_button = ctk.CTkButton(
            bottom,
            text="⌫  Clear History",
            height=38,
            corner_radius=8,
            fg_color="transparent",
            hover_color=COLORS["sidebar_hover"],
            border_width=1,
            border_color="#354467",
            text_color="#D5DDED",
            font=ctk.CTkFont(size=11),
            command=self.clear_history
        )

        self.clear_button.pack(
            fill="x",
            pady=(0, 10)
        )

        online_frame = ctk.CTkFrame(
            bottom,
            height=44,
            fg_color="#1A2B59",
            corner_radius=9
        )

        online_frame.pack(
            fill="x"
        )

        ctk.CTkLabel(
            online_frame,
            text="●",
            text_color="#27D58B",
            font=ctk.CTkFont(size=12)
        ).pack(
            side="left",
            padx=(12, 5),
            pady=11
        )

        ctk.CTkLabel(
            online_frame,
            text="Online",
            text_color="#FFFFFF",
            font=ctk.CTkFont(
                size=11,
                weight="bold"
            )
        ).pack(
            side="left"
        )


    # ========================================================
    # HEADER
    # ========================================================

    def create_header(self):

        self.header = ctk.CTkFrame(
            self.main_area,
            fg_color="transparent",
            height=54
        )

        self.header.grid(
            row=0,
            column=0,
            sticky="ew",
            pady=(2, 7)
        )

        self.header.grid_columnconfigure(
            0,
            weight=1
        )

        title_frame = ctk.CTkFrame(
            self.header,
            fg_color="transparent"
        )

        title_frame.grid(
            row=0,
            column=0,
            sticky="w"
        )

        self.title_label = ctk.CTkLabel(
            title_frame,
            text="Weather Forecast Pro",
            font=ctk.CTkFont(
                size=28,
                weight="bold"
            ),
            text_color=COLORS["text"]
        )

        self.title_label.pack(
            anchor="w"
        )

        self.subtitle_label = ctk.CTkLabel(
            title_frame,
            text="Professional Weather Dashboard",
            font=ctk.CTkFont(
                size=11
            ),
            text_color=COLORS["secondary_text"]
        )

        self.subtitle_label.pack(
            anchor="w"
        )

        # Date + time
        self.date_label = ctk.CTkLabel(
            self.header,
            text=self.get_header_datetime(),
            font=ctk.CTkFont(
                size=12,
                weight="bold"
            ),
            text_color=COLORS["secondary_text"]
        )

        self.date_label.grid(
            row=0,
            column=1,
            padx=(10, 0)
        )

        self.update_clock()


    def get_header_datetime(self):

        return datetime.now().strftime(
            "%A, %d %B %Y  •  %I:%M %p"
        )


    def update_clock(self):

        if self.winfo_exists():

            self.date_label.configure(
                text=self.get_header_datetime()
            )

            self.after(
                1000,
                self.update_clock
            )


    # ========================================================
    # SEARCH BAR
    # ========================================================

    def create_search_bar(self):

        self.search_card = ctk.CTkFrame(
            self.main_area,
            fg_color=COLORS["white"],
            corner_radius=11,
            border_width=1,
            border_color=COLORS["border"]
        )

        self.search_card.grid(
            row=1,
            column=0,
            sticky="ew",
            pady=(0, 10)
        )

        self.search_card.grid_columnconfigure(
            0,
            weight=1
        )

        self.search_entry = ctk.CTkEntry(
            self.search_card,
            height=38,
            placeholder_text="Search city...",
            fg_color="#F8FAFD",
            border_color=COLORS["border"],
            text_color=COLORS["text"],
            corner_radius=8,
            font=ctk.CTkFont(size=12)
        )

        self.search_entry.grid(
            row=0,
            column=0,
            sticky="ew",
            padx=(12, 5),
            pady=8
        )

        self.search_entry.insert(
            0,
            self.current_city
        )

        self.search_entry.bind(
            "<Return>",
            lambda event: self.search_city()
        )

        # Search
        self.search_button = ctk.CTkButton(
            self.search_card,
            text="🔎  Search",
            width=102,
            height=38,
            corner_radius=8,
            fg_color=COLORS["teal"],
            hover_color="#0C978C",
            font=ctk.CTkFont(
                size=11,
                weight="bold"
            ),
            command=self.search_city
        )

        self.search_button.grid(
            row=0,
            column=1,
            padx=3,
            pady=8
        )

        # Refresh
        self.refresh_button = ctk.CTkButton(
            self.search_card,
            text="↻  Refresh",
            width=102,
            height=38,
            corner_radius=8,
            fg_color="#33465F",
            hover_color="#25364D",
            font=ctk.CTkFont(
                size=11,
                weight="bold"
            ),
            command=self.refresh_weather
        )

        self.refresh_button.grid(
            row=0,
            column=2,
            padx=3,
            pady=8
        )

        # Theme
        self.theme_button = ctk.CTkButton(
            self.search_card,
            text="☾  Night Mode",
            width=125,
            height=38,
            corner_radius=8,
            fg_color=COLORS["orange"],
            hover_color="#E48900",
            text_color="#FFFFFF",
            font=ctk.CTkFont(
                size=11,
                weight="bold"
            ),
            command=self.toggle_theme
        )

        self.theme_button.grid(
            row=0,
            column=3,
            padx=(3, 12),
            pady=8
        )


    # ========================================================
    # WEATHER DASHBOARD
    # ========================================================

    def create_weather_dashboard(self):

        self.weather_area = ctk.CTkFrame(
            self.main_area,
            fg_color="transparent"
        )

        self.weather_area.grid(
            row=2,
            column=0,
            sticky="ew",
            pady=(0, 6)
        )

        self.weather_area.grid_columnconfigure(
            0,
            weight=1
        )

        # ----------------------------------------------------
        # MINI CARDS
        # ----------------------------------------------------

        self.mini_row = ctk.CTkFrame(
            self.weather_area,
            fg_color="transparent",
            height=104
        )

        self.mini_row.pack(
            fill="x",
            pady=(0, 7)
        )

        self.mini_row.pack_propagate(False)

        for i in range(4):

            self.mini_row.grid_columnconfigure(
                i,
                weight=1
            )

        self.mini_cards = {}

        self.create_mini_card(
            0,
            "☀",
            "Sunrise",
            "--:--",
            COLORS["yellow"],
            "sunrise"
        )

        self.create_mini_card(
            1,
            "☀",
            "Sunset",
            "--:--",
            COLORS["red"],
            "sunset"
        )

        self.create_mini_card(
            2,
            "◉",
            "Pressure",
            "-- hPa",
            COLORS["orange"],
            "pressure"
        )

        self.create_mini_card(
            3,
            "⊙",
            "Visibility",
            "-- km",
            COLORS["primary"],
            "visibility"
        )

        # ----------------------------------------------------
        # LOWER CURRENT WEATHER
        # ----------------------------------------------------

        lower = ctk.CTkFrame(
            self.weather_area,
            fg_color="transparent"
        )

        lower.pack(
            fill="x"
        )

        lower.grid_columnconfigure(
            0,
            weight=1
        )

        lower.grid_columnconfigure(
            1,
            weight=1
        )

        # ----------------------------------------------------
        # MAIN WEATHER
        # ----------------------------------------------------

        self.main_weather_card = ctk.CTkFrame(
            lower,
            fg_color=COLORS["white"],
            corner_radius=12,
            border_width=1,
            border_color=COLORS["border"]
        )

        self.main_weather_card.grid(
            row=0,
            column=0,
            sticky="nsew",
            padx=(0, 5)
        )

        self.location_label = ctk.CTkLabel(
            self.main_weather_card,
            text="Hyderabad, IN",
            font=ctk.CTkFont(
                size=20,
                weight="bold"
            ),
            text_color=COLORS["text"]
        )

        self.location_label.pack(
            anchor="w",
            padx=20,
            pady=(7, 0)
        )

        self.condition_label = ctk.CTkLabel(
            self.main_weather_card,
            text="Loading...",
            font=ctk.CTkFont(
                size=12,
                weight="bold"
            ),
            text_color=COLORS["orange"]
        )

        self.condition_label.pack(
            anchor="w",
            padx=20,
            pady=(0, 0)
        )

        weather_body = ctk.CTkFrame(
            self.main_weather_card,
            fg_color="transparent"
        )

        weather_body.pack(
            fill="x",
            padx=15,
            pady=(0, 5)
        )

        weather_body.grid_columnconfigure(
            0,
            weight=1
        )

        self.temperature_label = ctk.CTkLabel(
            weather_body,
            text="--°C",
            font=ctk.CTkFont(
                size=50,
                weight="bold"
            ),
            text_color=COLORS["primary"]
        )

        self.temperature_label.grid(
            row=0,
            column=0,
            rowspan=2,
            sticky="w"
        )

        detail_frame = ctk.CTkFrame(
            weather_body,
            fg_color="transparent"
        )

        detail_frame.grid(
            row=0,
            column=1,
            rowspan=2,
            padx=(0, 4)
        )

        self.feels_like_label = ctk.CTkLabel(
            detail_frame,
            text="Feels like --°C",
            font=ctk.CTkFont(size=10),
            text_color=COLORS["secondary_text"]
        )

        self.feels_like_label.pack(
            anchor="w"
        )

        self.min_max_label = ctk.CTkLabel(
            detail_frame,
            text="Min / Max: --° / --°",
            font=ctk.CTkFont(
                size=10,
                weight="bold"
            ),
            text_color=COLORS["text"]
        )

        self.min_max_label.pack(
            anchor="w",
            pady=(3, 0)
        )

        self.favorite_current_button = ctk.CTkButton(
            detail_frame,
            text="☆ Favorite",
            width=105,
            height=26,
            corner_radius=7,
            fg_color=COLORS["light_orange"],
            hover_color="#FFE6BC",
            text_color="#D97B00",
            font=ctk.CTkFont(size=9),
            command=self.toggle_current_favorite
        )

        self.favorite_current_button.pack(
            anchor="w",
            pady=(5, 0)
        )

        self.current_icon_label = ctk.CTkLabel(
            weather_body,
            text="",
            width=70,
            height=70
        )

        self.current_icon_label.grid(
            row=0,
            column=2,
            rowspan=2,
            padx=(3, 10)
        )

        # ----------------------------------------------------
        # COLORED STATISTICS
        # ----------------------------------------------------

        self.stats_area = ctk.CTkFrame(
            lower,
            fg_color="transparent"
        )

        self.stats_area.grid(
            row=0,
            column=1,
            sticky="nsew",
            padx=(5, 0)
        )

        self.stats_area.grid_columnconfigure(
            0,
            weight=1
        )

        self.stats_area.grid_columnconfigure(
            1,
            weight=1
        )

        self.stat_cards = {}

        self.create_colored_stat_card(
            0,
            0,
            "💧",
            "HUMIDITY",
            "--%",
            COLORS["blue"],
            "humidity"
        )

        self.create_colored_stat_card(
            0,
            1,
            "↗",
            "WIND",
            "-- km/h",
            COLORS["teal"],
            "wind"
        )

        self.create_colored_stat_card(
            1,
            0,
            "◉",
            "PRESSURE",
            "-- hPa",
            COLORS["orange"],
            "pressure"
        )

        self.create_colored_stat_card(
            1,
            1,
            "⊙",
            "VISIBILITY",
            "-- km",
            COLORS["purple"],
            "visibility"
        )

        # ----------------------------------------------------
        # AQI
        # ----------------------------------------------------

        self.create_aqi_strip()


    # ========================================================
    # MINI CARD
    # ========================================================

    def create_mini_card(
        self,
        column,
        icon,
        title,
        value,
        accent,
        key
    ):

        card = ctk.CTkFrame(
            self.mini_row,
            fg_color=COLORS["white"],
            corner_radius=10,
            border_width=1,
            border_color="#DCE5F2",
            height=104
        )

        card.grid(
            row=0,
            column=column,
            sticky="nsew",
            padx=5,
            pady=0
        )

        card.grid_propagate(False)

        # Center the complete icon + text group inside each card.
        content = ctk.CTkFrame(
            card,
            fg_color="transparent"
        )

        content.place(
            relx=0.5,
            rely=0.5,
            anchor="center"
        )

        icon_label = ctk.CTkLabel(
            content,
            text=icon,
            font=ctk.CTkFont(
                size=30,
                weight="bold"
            ),
            text_color=accent
        )

        icon_label.pack(
            side="left",
            padx=(0, 12)
        )

        text_frame = ctk.CTkFrame(
            content,
            fg_color="transparent"
        )

        text_frame.pack(
            side="left"
        )

        title_label = ctk.CTkLabel(
            text_frame,
            text=title,
            font=ctk.CTkFont(
                size=13,
                weight="bold"
            ),
            text_color=accent,
            anchor="w"
        )

        title_label.pack(
            anchor="w",
            pady=(0, 4)
        )

        value_label = ctk.CTkLabel(
            text_frame,
            text=value,
            font=ctk.CTkFont(
                size=17,
                weight="bold"
            ),
            text_color=COLORS["secondary_text"],
            anchor="w"
        )

        value_label.pack(
            anchor="w"
        )

        self.mini_cards[key] = value_label


    # ========================================================
    # COLORED STAT CARD
    # ========================================================

    def create_colored_stat_card(
        self,
        row,
        column,
        icon,
        title,
        value,
        color,
        key
    ):

        card = ctk.CTkFrame(
            self.stats_area,
            fg_color=color,
            corner_radius=9
        )

        card.grid(
            row=row,
            column=column,
            sticky="nsew",
            padx=2,
            pady=2
        )

        top = ctk.CTkFrame(
            card,
            fg_color="transparent"
        )

        top.pack(
            fill="x",
            padx=11,
            pady=(6, 0)
        )

        ctk.CTkLabel(
            top,
            text=icon,
            font=ctk.CTkFont(size=12),
            text_color="#FFFFFF"
        ).pack(
            side="left"
        )

        ctk.CTkLabel(
            top,
            text=title,
            font=ctk.CTkFont(
                size=10,
                weight="bold"
            ),
            text_color="#FFFFFF"
        ).pack(
            side="left",
            padx=(5, 0)
        )

        value_label = ctk.CTkLabel(
            card,
            text=value,
            font=ctk.CTkFont(
                size=21,
                weight="bold"
            ),
            text_color="#FFFFFF"
        )

        value_label.pack(
            anchor="w",
            padx=11,
            pady=(2, 7)
        )

        self.stat_cards[key] = value_label


    # ========================================================
    # AQI
    # ========================================================

    def create_aqi_strip(self):

        self.aqi_frame = ctk.CTkFrame(
            self.weather_area,
            height=30,
            fg_color=COLORS["light_green"],
            corner_radius=6,
            border_width=1,
            border_color="#D5EEDC"
        )

        self.aqi_frame.pack(
            fill="x",
            pady=(5, 0)
        )

        self.aqi_frame.grid_columnconfigure(
            1,
            weight=1
        )

        self.aqi_frame.grid_columnconfigure(
            2,
            weight=1
        )

        self.aqi_label = ctk.CTkLabel(
            self.aqi_frame,
            text="●  AQI : Good (1/5)",
            font=ctk.CTkFont(
                size=9,
                weight="bold"
            ),
            text_color=COLORS["green"]
        )

        self.aqi_label.grid(
            row=0,
            column=0,
            padx=12,
            pady=5,
            sticky="w"
        )

        self.advice_label = ctk.CTkLabel(
            self.aqi_frame,
            text="Pleasant weather for outdoor activities.",
            font=ctk.CTkFont(size=9),
            text_color=COLORS["secondary_text"]
        )

        self.advice_label.grid(
            row=0,
            column=1,
            pady=5
        )

        self.activity_label = ctk.CTkLabel(
            self.aqi_frame,
            text="Tip: Great day for outdoor activities!",
            font=ctk.CTkFont(
                size=9,
                weight="bold"
            ),
            text_color=COLORS["green"]
        )

        self.activity_label.grid(
            row=0,
            column=2,
            padx=12,
            pady=5,
            sticky="e"
        )


    # ========================================================
    # FORECAST SECTION
    # ========================================================

    def create_forecast_section(self):

        self.forecast_area = ctk.CTkFrame(
            self.main_area,
            fg_color="transparent"
        )

        self.forecast_area.grid(
            row=3,
            column=0,
            sticky="nsew",
            pady=(0, 0)
        )

        self.forecast_area.grid_columnconfigure(
            0,
            weight=1
        )

        title_row = ctk.CTkFrame(
            self.forecast_area,
            fg_color="transparent",
            height=27
        )

        title_row.pack(
            fill="x",
            pady=(0, 3)
        )

        self.forecast_title = ctk.CTkLabel(
            title_row,
            text="▣  5-Day Weather Forecast",
            font=ctk.CTkFont(
                size=17,
                weight="bold"
            ),
            text_color=COLORS["primary"]
        )

        self.forecast_title.pack(
            side="left"
        )

        self.updated_label = ctk.CTkLabel(
            title_row,
            text="Last updated: --",
            font=ctk.CTkFont(
                size=9
            ),
            text_color=COLORS["secondary_text"]
        )

        self.updated_label.pack(
            side="right"
        )

        self.forecast_cards_frame = ctk.CTkFrame(
            self.forecast_area,
            fg_color="transparent",
            height=245
        )

        self.forecast_cards_frame.pack(
            fill="x",
            expand=False
        )

        self.forecast_cards_frame.pack_propagate(False)

        for i in range(5):

            self.forecast_cards_frame.grid_columnconfigure(
                i,
                weight=1,
                uniform="forecast"
            )

        self.forecast_cards = []

        forecast_colors = [
            "#F1ECFF",
            "#EAF4FF",
            "#EAF9F5",
            "#FFF0EA",
            "#FFF8E8"
        ]

        for i in range(5):

            card = self.create_forecast_card(
                i,
                forecast_colors[i]
            )

            self.forecast_cards.append(card)


    # ========================================================
    # FORECAST CARD
    # ========================================================

    def create_forecast_card(
        self,
        index,
        bg_color
    ):

        card = ctk.CTkFrame(
            self.forecast_cards_frame,
            fg_color=bg_color,
            corner_radius=8,
            border_width=1,
            border_color=COLORS["border"]
        )

        card.grid(
            row=0,
            column=index,
            sticky="nsew",
            padx=3,
            pady=0
        )

        day = ctk.CTkLabel(
            card,
            text="--",
            font=ctk.CTkFont(
                size=16,
                weight="bold"
            ),
            text_color=COLORS["primary"]
        )

        day.pack(
            pady=(5, 0)
        )

        date = ctk.CTkLabel(
            card,
            text="--",
            font=ctk.CTkFont(
                size=11,
                weight="bold"
            ),
            text_color=COLORS["primary"]
        )

        date.pack(
            pady=(0, 1)
        )

        icon = ctk.CTkLabel(
            card,
            text="",
            width=62,
            height=60
        )

        icon.pack(
            pady=(0, 2)
        )

        condition = ctk.CTkLabel(
            card,
            text="--",
            font=ctk.CTkFont(
                size=12,
                weight="bold"
            ),
            text_color=COLORS["secondary_text"]
        )

        condition.pack(
            pady=(0, 2)
        )

        temperature = ctk.CTkLabel(
            card,
            text="--° / --°",
            font=ctk.CTkFont(
                size=19,
                weight="bold"
            ),
            text_color=COLORS["primary"]
        )

        temperature.pack(
            pady=(1, 2)
        )

        details = ctk.CTkFrame(
            card,
            fg_color="transparent"
        )

        details.pack(
            fill="x",
            padx=4,
            pady=(2, 4)
        )

        humidity = ctk.CTkLabel(
            details,
            text="💧 --%",
            font=ctk.CTkFont(
                size=10,
                weight="bold"
            ),
            text_color=COLORS["primary"]
        )

        humidity.pack(
            side="left",
            expand=True
        )

        wind = ctk.CTkLabel(
            details,
            text="↗ --",
            font=ctk.CTkFont(
                size=10,
                weight="bold"
            ),
            text_color=COLORS["primary"]
        )

        wind.pack(
            side="left",
            expand=True
        )

        rain = ctk.CTkLabel(
            details,
            text="☔ --",
            font=ctk.CTkFont(
                size=10,
                weight="bold"
            ),
            text_color=COLORS["primary"]
        )

        rain.pack(
            side="left",
            expand=True
        )

        return {
            "card": card,
            "day": day,
            "date": date,
            "icon": icon,
            "condition": condition,
            "temperature": temperature,
            "humidity": humidity,
            "wind": wind,
            "rain": rain,
        }


    # ========================================================
    # WEATHER LOADING
    # ========================================================

    def load_initial_weather(self):

        self.load_weather(
            self.current_city
        )


    def search_city(self):

        city = self.search_entry.get().strip()

        if not city:

            messagebox.showwarning(
                "Search",
                "Please enter a city name."
            )

            return

        self.load_weather(city)


    def refresh_weather(self):

        self.load_weather(
            self.current_city
        )


    def load_weather(self, city):

        self.set_loading_state()

        thread = threading.Thread(
            target=self.fetch_weather,
            args=(city,),
            daemon=True
        )

        thread.start()


    def fetch_weather(self, city):

        try:

            data = get_weather(city)

            self.after(
                0,
                lambda: self.weather_loaded(
                    city,
                    data
                )
            )

        except Exception as error:

            self.after(
                0,
                lambda: self.weather_failed(
                    str(error)
                )
            )


    # ========================================================
    # WEATHER LOADED
    # ========================================================

    def weather_loaded(
        self,
        city,
        data
    ):

        self.weather_data = data

        current = data["current"]

        self.current_city = current["city"]

        add_recent_city(
            self.current_city
        )

        self.search_entry.delete(
            0,
            "end"
        )

        self.search_entry.insert(
            0,
            self.current_city
        )

        self.update_current_weather(
            current
        )

        self.update_forecast(
            data["forecast"]
        )

        self.update_aqi(
            data["air_quality"],
            current
        )

        self.updated_label.configure(
            text=f"Last updated: {get_last_updated()}"
        )

        self.refresh_sidebar_lists()

        self.update_favorite_button()


    # ========================================================
    # CURRENT WEATHER
    # ========================================================

    def update_current_weather(
        self,
        weather
    ):

        city = weather.get(
            "city",
            "--"
        )

        country = weather.get(
            "country",
            ""
        )

        self.location_label.configure(
            text=f"{city}, {country}"
        )

        self.condition_label.configure(
            text=weather.get(
                "description",
                "--"
            )
        )

        self.temperature_label.configure(
            text=(
                f"{format_temperature(weather.get('temperature'))}"
                f"C"
            )
        )

        self.feels_like_label.configure(
            text=(
                f"Feels like "
                f"{format_temperature(weather.get('feels_like'))}"
                f"C"
            )
        )

        self.min_max_label.configure(
            text=(
                f"Min / Max: "
                f"{format_temperature(weather.get('temp_min'))}"
                f"C / "
                f"{format_temperature(weather.get('temp_max'))}"
                f"C"
            )
        )

        self.mini_cards["sunrise"].configure(
            text=weather.get(
                "sunrise",
                "--:--"
            )
        )

        self.mini_cards["sunset"].configure(
            text=weather.get(
                "sunset",
                "--:--"
            )
        )

        self.mini_cards["pressure"].configure(
            text=format_pressure(
                weather.get("pressure")
            )
        )

        self.mini_cards["visibility"].configure(
            text=format_visibility(
                weather.get("visibility")
            )
        )

        self.stat_cards["humidity"].configure(
            text=format_humidity(
                weather.get("humidity")
            )
        )

        self.stat_cards["wind"].configure(
            text=format_wind_speed(
                weather.get("wind_speed")
            )
        )

        self.stat_cards["pressure"].configure(
            text=format_pressure(
                weather.get("pressure")
            )
        )

        self.stat_cards["visibility"].configure(
            text=format_visibility(
                weather.get("visibility")
            )
        )

        self.load_weather_icon(
            weather.get("icon"),
            self.current_icon_label,
            70
        )


    # ========================================================
    # WEATHER ICON
    # ========================================================

    def load_weather_icon(
        self,
        icon_code,
        label,
        size
    ):

        if not icon_code:

            label.configure(
                image=None,
                text="☁",
                font=ctk.CTkFont(size=30)
            )

            return

        cache_key = f"{icon_code}_{size}"

        if cache_key in self.icon_cache:

            label.configure(
                image=self.icon_cache[cache_key],
                text=""
            )

            return

        def download():

            try:

                url = get_icon_url(
                    icon_code
                )

                response = requests.get(
                    url,
                    timeout=10
                )

                response.raise_for_status()

                image = Image.open(
                    BytesIO(
                        response.content
                    )
                ).convert("RGBA")

                image.thumbnail(
                    (size, size),
                    Image.Resampling.LANCZOS
                )

                ctk_image = ctk.CTkImage(
                    light_image=image,
                    dark_image=image,
                    size=(size, size)
                )

                self.icon_cache[
                    cache_key
                ] = ctk_image

                self.after(
                    0,
                    lambda: label.configure(
                        image=ctk_image,
                        text=""
                    )
                )

            except Exception:

                fallback_icons = {
                    "01d": "☀",
                    "01n": "☾",
                    "02d": "🌤",
                    "02n": "☾",
                    "03d": "☁",
                    "03n": "☁",
                    "04d": "☁",
                    "04n": "☁",
                    "09d": "🌧",
                    "09n": "🌧",
                    "10d": "🌦",
                    "10n": "🌧",
                    "11d": "⛈",
                    "11n": "⛈",
                    "13d": "❄",
                    "13n": "❄",
                    "50d": "🌫",
                    "50n": "🌫"
                }

                fallback = fallback_icons.get(
                    icon_code,
                    "☁"
                )

                self.after(
                    0,
                    lambda: label.configure(
                        image=None,
                        text=fallback,
                        font=ctk.CTkFont(
                            size=max(24, size // 2)
                        )
                    )
                )

        threading.Thread(
            target=download,
            daemon=True
        ).start()


    # ========================================================
    # FORECAST UPDATE
    # ========================================================

    def update_forecast(
        self,
        forecast
    ):

        for index, card in enumerate(
            self.forecast_cards
        ):

            if index >= len(forecast):
                continue

            item = forecast[index]

            card["day"].configure(
                text=item.get(
                    "day",
                    "--"
                )[:3]
            )

            card["date"].configure(
                text=item.get(
                    "date",
                    "--"
                )
            )

            card["condition"].configure(
                text=item.get(
                    "condition",
                    "--"
                )
            )

            card["temperature"].configure(
                text=(
                    f"{format_temperature(item.get('temp_max'))}"
                    f" / "
                    f"{format_temperature(item.get('temp_min'))}"
                )
            )

            card["humidity"].configure(
                text=(
                    f"💧 "
                    f"{item.get('humidity', '--')}%"
                )
            )

            card["wind"].configure(
                text=(
                    f"↗ "
                    f"{format_wind_speed(item.get('wind_speed'))}"
                )
            )

            card["rain"].configure(
                text=(
                    f"☔ "
                    f"{format_rain(item.get('rain'))}"
                )
            )

            self.load_weather_icon(
                item.get("icon"),
                card["icon"],
                58
            )


    # ========================================================
    # AQI
    # ========================================================

    def update_aqi(
        self,
        aqi_data,
        weather
    ):

        aqi = aqi_data.get(
            "aqi",
            1
        )

        label = aqi_data.get(
            "label",
            "Good"
        )

        self.aqi_label.configure(
            text=f"●  AQI : {label} ({aqi}/5)"
        )

        self.advice_label.configure(
            text=get_weather_advice(
                weather
            )
        )

        self.activity_label.configure(
            text=get_activity_tip(
                weather
            )
        )

        if aqi <= 2:

            self.aqi_frame.configure(
                fg_color=COLORS["light_green"],
                border_color="#D5EEDC"
            )

            self.aqi_label.configure(
                text_color=COLORS["green"]
            )

            self.activity_label.configure(
                text_color=COLORS["green"]
            )

        elif aqi == 3:

            self.aqi_frame.configure(
                fg_color=COLORS["light_yellow"],
                border_color="#F2E3A7"
            )

            self.aqi_label.configure(
                text_color="#B98400"
            )

            self.activity_label.configure(
                text_color="#B98400"
            )

        else:

            self.aqi_frame.configure(
                fg_color=COLORS["light_red"],
                border_color="#F1CACA"
            )

            self.aqi_label.configure(
                text_color=COLORS["red"]
            )

            self.activity_label.configure(
                text_color=COLORS["red"]
            )


    # ========================================================
    # FAVORITES
    # ========================================================

    def toggle_current_favorite(self):

        if not self.current_city:
            return

        toggle_favorite(
            self.current_city
        )

        self.update_favorite_button()

        self.refresh_sidebar_lists()


    def update_favorite_button(self):

        if is_favorite(
            self.current_city
        ):

            self.favorite_current_button.configure(
                text="★ Favorited",
                fg_color=COLORS["light_green"],
                hover_color="#D7F1E0",
                text_color=COLORS["green"]
            )

        else:

            self.favorite_current_button.configure(
                text="☆ Favorite",
                fg_color=COLORS["light_orange"],
                hover_color="#FFE6BC",
                text_color="#D97B00"
            )


    def show_favorites(self):

        favorites = get_favorite_cities()

        if not favorites:

            messagebox.showinfo(
                "Favorite Cities",
                "No favorite cities yet.\n\n"
                "Search for a city and click ☆ Favorite."
            )

            return

        # If favorites exist, clicking the sidebar heading
        # loads the first favorite.
        self.load_weather(
            favorites[0]
        )


    # ========================================================
    # SIDEBAR LISTS
    # ========================================================

    def refresh_sidebar_lists(self):

        # ----------------------------------------------------
        # FAVORITES
        # ----------------------------------------------------

        for widget in self.favorites_frame.winfo_children():

            widget.destroy()

        favorites = get_favorite_cities()

        if not favorites:

            ctk.CTkLabel(
                self.favorites_frame,
                text="♡  No favorite cities yet",
                text_color="#7181A6",
                font=ctk.CTkFont(size=9),
                anchor="w"
            ).pack(
                fill="x",
                padx=10,
                pady=2
            )

        else:

            for city in favorites[:4]:

                button = ctk.CTkButton(
                    self.favorites_frame,
                    text=f"★  {city}",
                    height=30,
                    corner_radius=6,
                    anchor="w",
                    fg_color="#1C3268",
                    hover_color="#2D4A8C",
                    text_color="#FFFFFF",
                    font=ctk.CTkFont(
                        size=11,
                        weight="bold"
                    ),
                    command=lambda c=city:
                    self.select_sidebar_city(c)
                )

                button.pack(
                    fill="x",
                    pady=1
                )

        # ----------------------------------------------------
        # RECENT SEARCHES
        # ----------------------------------------------------

        for widget in self.recent_frame.winfo_children():

            widget.destroy()

        recent = list(dict.fromkeys(get_recent_cities()))

        if not recent:

            ctk.CTkLabel(
                self.recent_frame,
                text="No recent searches",
                text_color="#68789F",
                font=ctk.CTkFont(size=9),
                anchor="w"
            ).pack(
                fill="x",
                padx=10
            )

        else:

            for city in recent[:6]:

                button = ctk.CTkButton(
                    self.recent_frame,
                    text=f"◷  {city}",
                    height=26,
                    corner_radius=6,
                    anchor="w",
                    fg_color="transparent",
                    hover_color=COLORS["sidebar_hover"],
                    text_color="#C7D0E4",
                    font=ctk.CTkFont(size=9),
                    command=lambda c=city:
                    self.select_sidebar_city(c)
                )

                button.pack(
                    fill="x",
                    pady=1
                )


    def select_sidebar_city(
        self,
        city
    ):

        self.search_entry.delete(
            0,
            "end"
        )

        self.search_entry.insert(
            0,
            city
        )

        self.load_weather(
            city
        )


    # ========================================================
    # CLEAR HISTORY
    # ========================================================

    def clear_history(self):

        answer = messagebox.askyesno(
            "Clear History",
            "Clear all recent searches?"
        )

        if not answer:
            return

        clear_recent_cities()

        self.refresh_sidebar_lists()


    # ========================================================
    # DASHBOARD
    # ========================================================

    def show_dashboard(self):

        pass


    # ========================================================
    # LOADING
    # ========================================================

    def set_loading_state(self):

        self.condition_label.configure(
            text="Loading weather..."
        )

        self.temperature_label.configure(
            text="--°C"
        )

        self.current_icon_label.configure(
            image=None,
            text="⏳"
        )

        for label in self.stat_cards.values():

            label.configure(
                text="--"
            )


    def weather_failed(
        self,
        error
    ):

        self.condition_label.configure(
            text="Unable to load weather"
        )

        messagebox.showerror(
            "Weather Error",
            error
        )


    # ========================================================
    # THEME
    # ========================================================

    def toggle_theme(self):

        self.dark_mode = not self.dark_mode

        if self.dark_mode:

            ctk.set_appearance_mode("dark")

            self.apply_dark_theme()

            self.theme_button.configure(
                text="☀  Day Mode",
                fg_color="#4169E1",
                hover_color="#3155C9",
                text_color="#FFFFFF"
            )

        else:

            ctk.set_appearance_mode("light")

            self.apply_light_theme()

            self.theme_button.configure(
                text="☾  Night Mode",
                fg_color=COLORS["orange"],
                hover_color="#E48900",
                text_color="#FFFFFF"
            )


    # ========================================================
    # LIGHT THEME
    # ========================================================

    def apply_light_theme(self):

        self.configure(
            fg_color=COLORS["background"]
        )

        self.title_label.configure(
            text_color=COLORS["text"]
        )

        self.subtitle_label.configure(
            text_color=COLORS["secondary_text"]
        )

        self.date_label.configure(
            text_color=COLORS["secondary_text"]
        )

        self.search_card.configure(
            fg_color=COLORS["white"],
            border_color=COLORS["border"]
        )

        self.search_entry.configure(
            fg_color="#F8FAFD",
            text_color=COLORS["text"],
            border_color=COLORS["border"]
        )

        self.theme_button.configure(
            fg_color=COLORS["orange"],
            text_color="#FFFFFF"
        )

        self.main_weather_card.configure(
            fg_color=COLORS["white"],
            border_color=COLORS["border"]
        )

        # Top information cards
        for value_label in self.mini_cards.values():
            card = value_label.master.master.master
            card.configure(
                fg_color=COLORS["white"],
                border_color=COLORS["border"]
            )
            value_label.configure(
                text_color=COLORS["secondary_text"]
            )

        self.location_label.configure(
            text_color=COLORS["text"]
        )

        self.feels_like_label.configure(
            text_color=COLORS["secondary_text"]
        )

        self.min_max_label.configure(
            text_color=COLORS["text"]
        )

        self.condition_label.configure(
            text_color=COLORS["orange"]
        )

        self.forecast_title.configure(
            text_color=COLORS["primary"]
        )

        self.aqi_frame.configure(
            fg_color=COLORS["light_green"],
            border_color="#D5EEDC"
        )

        self.aqi_label.configure(
            text_color=COLORS["green"]
        )

        self.activity_label.configure(
            text_color=COLORS["green"]
        )

        self.advice_label.configure(
            text_color=COLORS["secondary_text"]
        )


    # ========================================================
    # DARK THEME
    # ========================================================

    def apply_dark_theme(self):

        self.configure(
            fg_color=COLORS["dark_background"]
        )

        # Header
        self.title_label.configure(
            text_color=COLORS["dark_text"]
        )

        self.subtitle_label.configure(
            text_color=COLORS["dark_secondary"]
        )

        self.date_label.configure(
            text_color="#8FA5D4"
        )

        # Search area
        self.search_card.configure(
            fg_color=COLORS["dark_card"],
            border_color=COLORS["dark_border"]
        )

        self.search_entry.configure(
            fg_color="#0D162A",
            text_color=COLORS["dark_text"],
            border_color="#34476C"
        )

        # Search button
        self.search_button.configure(
            fg_color="#10AD9D",
            hover_color="#0C978C"
        )

        # Refresh
        self.refresh_button.configure(
            fg_color="#304567",
            hover_color="#405A84"
        )

        # Night mode button
        self.theme_button.configure(
            text="☀  Day Mode",
            fg_color="#4169E1",
            hover_color="#3155C9",
            text_color="#FFFFFF"
        )

        # Current weather card
        self.main_weather_card.configure(
            fg_color=COLORS["dark_card"],
            border_color=COLORS["dark_border"]
        )

        # Top information cards
        for value_label in self.mini_cards.values():
            card = value_label.master.master.master
            card.configure(
                fg_color=COLORS["dark_card"],
                border_color=COLORS["dark_border"]
            )
            value_label.configure(
                text_color=COLORS["dark_text"]
            )

        self.location_label.configure(
            text_color=COLORS["dark_text"]
        )

        self.condition_label.configure(
            text_color="#FFB23E"
        )

        self.feels_like_label.configure(
            text_color=COLORS["dark_secondary"]
        )

        self.min_max_label.configure(
            text_color=COLORS["dark_text"]
        )

        # Forecast title
        self.forecast_title.configure(
            text_color="#6F9BFF"
        )

        self.updated_label.configure(
            text_color="#8395B8"
        )

        # AQI
        self.aqi_frame.configure(
            fg_color="#142C25",
            border_color="#24533F"
        )

        self.advice_label.configure(
            text_color="#A8B6C9"
        )

        # Sidebar
        self.sidebar.configure(
            fg_color="#08132D"
        )

        self.dashboard_button.configure(
            fg_color="#4169E1",
            hover_color="#5278E8"
        )


# ============================================================
# RUN
# ============================================================

if __name__ == "__main__":

    app = WeatherApp()

    app.mainloop()