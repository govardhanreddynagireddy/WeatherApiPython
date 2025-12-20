
 Weather App

A simple and elegant **Weather Application** built with **Python (PyQt5)** and the **OpenWeatherMap API**.  
This app allows users to enter a city name and instantly view the current weather details, including temperature, description, humidity, wind speed, pressure, and a fun emoji representation of the weather condition.

---

##  Features
-  Enter any city name to fetch live weather data.  
-  Displays temperature in Celsius.    
-  Humidity,  Wind speed, and  Pressure details included.  
-  Styled with custom fonts and alignment for a clean UI.  
-  Error handling for invalid city names or network issues.  

---

##  Requirements
Make sure you have the following installed:
- Python 3.x  
- PyQt5  
- requests  

Install dependencies using pip:
```bash
pip install PyQt5 requests
```

---

## ⚙️ Setup & Usage
1. Clone or download this repository.  
2. Replace the placeholder API key in the code with your own **OpenWeatherMap API key**:
   ```python
   api_key = "YOUR_API_KEY"
   ```
   You can get a free API key by signing up at [OpenWeatherMap](https://openweathermap.org/api).  
3. Run the application:
   ```bash
   python weather_app.py
   ```
4. Enter your city name in the input box and click **Get Weather**.  

---

## 📸 Example Output
- **City Input:** `London`  
- **Displayed Results:**  
  - Temperature: `12.34 °C`  
  - Description: `Clear sky`  
  - Emoji: 🌞  
  - Humidity: `65%`  
  - Wind Speed: `3.5 m/s`  
  - Pressure: `1012 hPa`  

---

## Project Structure
```
weather_app.py   # Main application file
README.md        # Documentation
```

---

## Future Improvements
- Add support for **forecast (5-day weather)**.  
- Include **unit selection** (Celsius/Fahrenheit).  
- Enhance UI with icons and themes.  
- Save last searched city for quick access.  
