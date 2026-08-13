# 🌦️ Weather Forecast Pro

A modern desktop weather forecasting application developed in **Python** as part of my **OASIS INFOBYTE Python Development Internship – Task 4**.

Weather Forecast Pro retrieves real-time weather information using the **OpenWeatherMap API** and presents it through a clean, colorful and responsive dashboard built with **CustomTkinter**.

The application provides current weather conditions, detailed weather metrics, a 5-day forecast, favorite cities, recent searches and Day/Night themes.

---

## 📌 Internship Details

| Category | Details |
|---|---|
| Organization | OASIS INFOBYTE |
| Internship | Python Development Internship |
| Task | Task 4 – Weather Forecast Application |
| Programming Language | Python |
| GUI Framework | CustomTkinter |
| Weather API | OpenWeatherMap |
| Version Control | Git & GitHub |

---

## ✨ Features

### 🌡️ Current Weather

- Search weather information by city
- Current temperature
- Weather condition
- Feels-like temperature
- Minimum and maximum temperature
- Dynamic weather icons

### 🌤️ Detailed Weather Information

The dashboard displays:

- 🌅 Sunrise
- 🌇 Sunset
- 💧 Humidity
- 💨 Wind speed
- 🟠 Atmospheric pressure
- 👁️ Visibility

### 📅 5-Day Weather Forecast

The application provides a compact 5-day forecast containing:

- Day and date
- Weather condition
- Weather icon
- Maximum temperature
- Minimum temperature
- Humidity
- Wind speed
- Rainfall information

### ⭐ Favorite Cities

Frequently used cities can be added to the favorites section for quick access.

### 🕘 Recent Searches

Previously searched locations are automatically displayed in the recent searches section.

### 🌙 Day & Night Mode

The dashboard supports two visual themes:

- ☀️ Day Mode
- 🌙 Night Mode

### 🔄 Refresh

Weather information can be refreshed without restarting the application.

### 🌎 Multiple Locations

Users can search for weather information for cities around the world.

### 🟢 AQI & Weather Advice

The dashboard provides an air-quality/weather status section along with simple weather-related recommendations.

---

# 🖥️ Screenshots

## ☀️ Day Mode Dashboard

![Day Mode Dashboard](screenshots/day-mode-dashboard.png)

The Day Mode dashboard provides a bright, colorful interface containing the search bar, weather metrics, current conditions, AQI information and 5-day forecast.

---

## 🌙 Night Mode Dashboard

![Night Mode Dashboard](screenshots/night-mode-dashboard.png)

Night Mode provides a darker interface while maintaining the same weather information and functionality.

---

## 🌅 Weather Metrics

![Weather Metrics](screenshots/weather-metrics.png)

The weather metrics section displays sunrise, sunset, atmospheric pressure and visibility information.

---

## 📅 5-Day Forecast

![5-Day Forecast](screenshots/five-day-forecast.png)

The forecast section presents weather conditions and important forecast information for the next five days in a compact dashboard layout.

---

## 🧭 Sidebar Navigation

![Sidebar Navigation](screenshots/sidebar-navigation.png)

The sidebar provides quick navigation, favorite cities, recent searches, history management and application status.

---

## 🟢 AQI & Weather Alert

![AQI Weather Alert](screenshots/aqi-weather-alert.png)

The AQI/status section provides a quick overview of air quality and weather-related recommendations.

---

# 🛠️ Technologies Used

- **Python**
- **CustomTkinter**
- **OpenWeatherMap API**
- **JSON**
- **python-dotenv**
- **Git**
- **GitHub**
- **Visual Studio Code**

---

# 📂 Project Structure

```text
Python-Task4-WeatherApp/
│
├── main.py
├── ui.py
├── weather_api.py
├── history.py
├── config.py
├── requirements.txt
│
├── .env.example
├── .gitignore
├── README.md
│
└── screenshots/
    ├── day-mode-dashboard.png
    ├── night-mode-dashboard.png
    ├── aqi-weather-alert.png
    ├── sidebar-navigation.png
    ├── five-day-forecast.png
    └── weather-metrics.png
```

---

# 🔑 API Configuration

This project uses the **OpenWeatherMap API** to retrieve weather information.

Create a `.env` file in the project root:

```env
OPENWEATHER_API_KEY=your_api_key_here
```

Replace `your_api_key_here` with your own API key.

### ⚠️ Security

The `.env` file is excluded from GitHub using `.gitignore`.

**Never upload your personal API key or other sensitive credentials to GitHub.**

A `.env.example` file is included to show the required environment variable format.

---

# 🚀 Installation & Setup

## 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/OIBSIP-Weather-Forecast-Pro.git
```

## 2. Open the project

```bash
cd OIBSIP-Weather-Forecast-Pro
```

## 3. Install dependencies

```bash
pip install -r requirements.txt
```

## 4. Configure the API key

Create a `.env` file:

```env
OPENWEATHER_API_KEY=your_api_key_here
```

## 5. Run the application

```bash
python main.py
```

---

# 🎯 Internship Learning Outcomes

Developing this project as part of the OASIS INFOBYTE Python Internship helped me gain practical experience in:

- Python application development
- GUI development with CustomTkinter
- Working with REST APIs
- Processing JSON API responses
- Environment variable management
- File handling
- Search history management
- Event-driven programming
- Error handling
- Dynamic UI updates
- Designing a complete desktop application
- Git version control
- GitHub repository management

---

# 💡 Project Highlights

This project combines **Python programming, API integration and GUI development** into a complete desktop weather application.

The dashboard was designed with an emphasis on:

- Clean information hierarchy
- Easy navigation
- Compact dashboard layout
- Color-coded weather metrics
- Readable weather information
- Day/Night themes
- Favorite city management
- Search history
- Real-time API data

---

# 🔮 Future Enhancements

Possible future improvements include:

- 📍 Automatic current-location detection
- ⏱️ Hourly weather forecast
- 📈 Temperature and weather charts
- 🌬️ Detailed air-quality information
- 🗺️ Interactive weather maps
- 🔔 Severe weather notifications
- 🌐 Multi-language support
- 📱 Mobile version

---

# 👩‍💻 Internship Project

**Developed by:** Saisethu Kambalapelli

**Program:** Python Development Internship

**Organization:** OASIS INFOBYTE

**Project:** Weather Forecast Pro – Task 4

---

# 🙏 Acknowledgement

I would like to thank **OASIS INFOBYTE** for providing the opportunity to work on practical Python development tasks as part of the internship.

This project helped me apply Python programming concepts to a real-world application involving API integration, GUI development, data handling and version control.

---

## ⭐ If you found this project interesting

Feel free to explore the repository and check out the implementation.