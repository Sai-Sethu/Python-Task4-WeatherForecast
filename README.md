# 🌦️ Professional Weather Forecast

A feature-rich desktop **Weather Forecast application** built using Python, CustomTkinter, and the OpenWeatherMap API. The application provides real-time weather information, a 5-day forecast, favorite cities, recent searches, weather metrics, and Day/Night themes through a modern graphical interface.

This project was developed as **Task 4 of my Python Development Internship at OASIS INFOBYTE**.

---

## 📌 Project Overview

Weather Forecast Pro is designed to provide real-time weather information in a simple and visually appealing dashboard.

The application connects to the **OpenWeatherMap API** to retrieve weather data and presents important information such as temperature, humidity, wind speed, pressure, visibility, sunrise, sunset, air quality status, and a 5-day forecast.

It also includes favorite city management, recent search history, weather refresh functionality, and Day/Night themes.

---

## ✨ Features

- 🌡️ Real-Time Weather Information
- 🌍 Search Weather by City
- 📅 5-Day Weather Forecast
- 💧 Humidity Information
- 💨 Wind Speed
- 🟠 Atmospheric Pressure
- 👁️ Visibility
- 🌅 Sunrise & Sunset
- 🟢 AQI / Weather Status
- ⭐ Favorite Cities
- 🕘 Recent Search History
- 🔄 Refresh Weather Data
- ☀️ Day Mode
- 🌙 Night Mode
- 🎨 Modern CustomTkinter GUI
- 🌐 OpenWeatherMap API Integration

---

## 🛠 Technologies Used

- Python 3
- CustomTkinter
- OpenWeatherMap API
- python-dotenv
- JSON
- Git
- GitHub

---

## 📂 Project Structure

```text
Python-Task4-WeatherForecast/
│
├── assets/
│   └── weather
│
├── screenshots/
│   ├── day-mode-dashboard.png
│   ├── night-mode-dashboard.png
│   ├── aqi-weather-alert.png
│   ├── sidebar-navigation.png
│   ├── five-day-forecast.png
│   └── weather-metrics.png
│
├── main.py
├── ui.py
├── weather_api.py
├── history.py
├── config.py
├── utils.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 📸 Application Screenshots

### ☀️ Day Mode Dashboard

![Day Mode Dashboard](screenshots/day-mode-dashboard.png)

---

### 🌙 Night Mode Dashboard

![Night Mode Dashboard](screenshots/night-mode-dashboard.png)

---

### 🌅 Weather Metrics

![Weather Metrics](screenshots/weather-metrics.png)

---

### 📅 5-Day Forecast

![5-Day Forecast](screenshots/five-day-forecast.png)

---

### 🧭 Sidebar Navigation

![Sidebar Navigation](screenshots/sidebar-navigation.png)

---

### 🟢 AQI & Weather Status

![AQI Weather Status](screenshots/aqi-weather-alert.png)

---

## 🚀 Installation

### Clone the repository

```bash
git clone https://github.com/Sai-Sethu/Python-Task4-WeatherForecast.git
```

### Navigate to the project folder

```bash
cd Python-Task4-WeatherForecast
```

### Install dependencies

```bash
python -m pip install -r requirements.txt
```

### Configure the API Key

Create a `.env` file in the project directory:

```env
OPENWEATHER_API_KEY=your_api_key_here
```

Replace `your_api_key_here` with your OpenWeatherMap API key.

### Run the application

```bash
python main.py
```

---

## 🔐 API Key Security

The OpenWeatherMap API key is stored in a `.env` file and is excluded from version control using `.gitignore`.

The actual API key is **not included in this repository**.

A `.env.example` file can be used to show the required environment variable format.

---

## 🎯 Learning Outcomes

This project helped me strengthen my understanding of:

- Python Programming
- CustomTkinter GUI Development
- REST API Integration
- JSON Data Handling
- Environment Variable Management
- File Handling
- Search History Management
- Dynamic GUI Updates
- Error Handling
- Git & GitHub Version Control
- Building a complete Python desktop application

---

## 🏢 Internship

### OASIS INFOBYTE – Python Development Internship

This project was developed as **Task 4** during my Python Development Internship at **OASIS INFOBYTE**.

The project provided practical experience in developing a real-world Python application, integrating an external API, designing a graphical interface, handling application data, and managing the project using Git and GitHub.

---

## 👩‍💻 Author

**Saisethu Kambalapelli**

🎓 B.Tech CSE (Data Science)  
🏫 Sreenidhi Institute of Science and Technology  
💻 Python Development Intern – OASIS INFOBYTE

🌐 GitHub: [Sai-Sethu](https://github.com/Sai-Sethu)

---

⭐ If you found this project interesting, consider giving it a star!