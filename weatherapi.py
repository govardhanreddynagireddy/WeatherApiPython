import sys                                # Required for QApplication exit handling
import requests                           # To fetch data from the weather API
from PyQt5.QtWidgets import QApplication, QLabel, QLineEdit, QPushButton, QVBoxLayout, QWidget
from PyQt5.QtCore import Qt               # For alignment

# ------------------------- Weather Application Class -------------------------
class Weather_app(QWidget):
    def __init__(self):
        super().__init__()

        # Creating UI widgets
        self.city_name = QLabel("Enter your city name", self)
        self.city_input = QLineEdit(self)
        self.get_weather_button = QPushButton("Get Weather", self)
        self.temperature = QLabel(self)
        self.emoji_label = QLabel(self)
        self.description_label = QLabel(self)
        self.humidity_label = QLabel(self)
        self.wind_label = QLabel(self)
        self.pressure_label = QLabel(self)

        self.initUI()   # Calling UI setup method

    # ------------------------- UI Setup Function -------------------------
    def initUI(self):
        self.setWindowTitle("The Weather App")   # Window title

        # Vertical layout to align widgets
        vbox = QVBoxLayout()
        vbox.addWidget(self.city_name)
        vbox.addWidget(self.city_input)
        vbox.addWidget(self.get_weather_button, alignment=Qt.AlignCenter)  # Center button
        vbox.addWidget(self.temperature)
        vbox.addWidget(self.emoji_label)
        vbox.addWidget(self.description_label)
        vbox.addWidget(self.humidity_label)
        vbox.addWidget(self.wind_label)
        vbox.addWidget(self.pressure_label)
        self.setLayout(vbox)

        # Center alignment for labels only
        for widget in [
            self.city_name, self.temperature, self.emoji_label,
            self.description_label, self.humidity_label, self.wind_label, self.pressure_label
        ]:
            widget.setAlignment(Qt.AlignCenter)

        # Center alignment for QLineEdit separately
        self.city_input.setAlignment(Qt.AlignCenter)

        # Setting names for stylesheet customization
        self.city_name.setObjectName("city_name")
        self.city_input.setObjectName("city_input")
        self.get_weather_button.setObjectName("get_weather_button")
        self.description_label.setObjectName("description")
        self.emoji_label.setObjectName("emoji_label")

        # Applying CSS styles to the widgets
        self.setStyleSheet("""
            QLabel, QPushButton {
                font-family: Arial;
                font-size: 30px;
            }
            QLabel#city_name {
                font-size: 35px;
                font-style: italic;
            }
            QLineEdit#city_input {
                font-size: 30px;
                font-weight: light;
            }
            QPushButton#get_weather_button {
                font-size: 25px;
                font-weight: bold;
            }
            QLabel#description {
                font-size: 30px;
                font-family: Arial;
            }
            QLabel#emoji_label {
                font-size: 50px;
            }
        """)

        # Button click event connects to get_weather function
        self.get_weather_button.clicked.connect(self.get_weather)

    # ------------------------- API Call Function -------------------------
    def get_weather(self):
        api_key = "3b4a7c5b0c13f3a6f81c8dd6a27496ad"  # Your OpenWeatherMap API key
        city = self.city_input.text()                 # Get city input text

        # API URL (without units, temperature returned in Kelvin)
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}"

        try:
            response = requests.get(url)          # Send request to Online API
            response.raise_for_status()           # Raise error if status code is not 200
            data = response.json()                # Convert response to JSON dictionary

            if data["cod"] == 200:                # If response OK
                self.display_weather(data)

        except requests.exceptions.RequestException as req:
            # In case of invalid city/no internet/other API issues
            self.display_error(f"Error:\n{req}")

    # ------------------------- Error Display Function -------------------------
    def display_error(self, message):
        self.temperature.setStyleSheet("font-size: 20px; color: red;")  # Red error text
        self.temperature.setText(message)
        # Clear other information
        self.emoji_label.clear()
        self.description_label.clear()
        self.humidity_label.clear()
        self.wind_label.clear()
        self.pressure_label.clear()

    # ------------------------- Display Weather Function -------------------------
    def display_weather(self, data):
        self.temperature.setStyleSheet("font-size: 40px;")

        # Get temperature in Kelvin and convert to Celsius
        temperature_kelvin = data["main"]["temp"]
        temperature_celsius = temperature_kelvin - 273.15

        # Weather condition details
        weather_id = data["weather"][0]["id"]
        weather_description = data["weather"][0]["description"]

        # Show temperature
        self.temperature.setText(f"{temperature_celsius:.2f} °C")

        # Show description
        self.description_label.setText(weather_description.capitalize())

        # Show emoji
        emoji = self.get_weather_emoji(weather_id)
        self.emoji_label.setText(emoji)

        # Extra details
        humidity = data["main"]["humidity"]
        wind_speed = data["wind"]["speed"]
        pressure = data["main"]["pressure"]

        # Display extra weather details
        self.humidity_label.setText(f"Humidity: {humidity}%")
        self.wind_label.setText(f"Wind Speed: {wind_speed} m/s")
        self.pressure_label.setText(f"Pressure: {pressure} hPa")

    # ------------------------- Emoji Selector Function -------------------------
    @staticmethod
    def get_weather_emoji(weather_id):
        if 200 <= weather_id <= 232: return "⛈️"       # Thunderstorm
        elif 300 <= weather_id <= 321: return "🌧️"     # Drizzle
        elif 500 <= weather_id <= 531: return "☔"      # Rain
        elif 600 <= weather_id <= 622: return "❄️☃️"   # Snow
        elif 701 <= weather_id <= 781: return "🌫️"     # Atmosphere (fog, mist)
        elif weather_id == 800: return "🌞"            # Clear sky
        elif 801 <= weather_id <= 804: return "☁️"     # Cloudy
        else: return "❓"                               # Unknown

# ------------------------- Application Runner -------------------------
if __name__ == "__main__":
    app = QApplication(sys.argv)
    weather_app = Weather_app()
    weather_app.show()                # Display the app window
    sys.exit(app.exec_())             # Clean exit on close