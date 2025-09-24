# Weather App 🌤️

A simple and elegant weather application built with Streamlit and Python.

## Features

- **Real-time Weather Data**: Get current weather information for any city
- **Multiple API Support**: Uses OpenWeatherMap API with automatic fallback to wttr.in
- **Clean UI**: Minimal and user-friendly interface
- **Responsive Design**: Works on all devices

## Weather Information Displayed

- Current temperature (°C)
- Weather description
- Humidity percentage
- Wind speed (m/s)
- Weather icon

## Technologies Used

- **Streamlit**: For the web interface
- **Python**: Core programming language
- **Requests**: For API calls
- **OpenWeatherMap API**: Primary weather data source
- **wttr.in API**: Fallback weather data source

## Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/yourusername/weather-app.git
   cd weather-app
   ```

2. Install required packages:
   ```bash
   pip install -r requirements.txt
   ```

3. (Optional) Set up your OpenWeatherMap API key:
   - Create a `.streamlit` folder in your project directory
   - Create a `secrets.toml` file inside `.streamlit` folder
   - Add your API key:
     ```toml
     WEATHER_API_KEY = "your_api_key_here"
     ```

4. Run the application:
   ```bash
   streamlit run app.py
   ```

## Deployment

This app is deployed on Streamlit Cloud. You can access it at: [Your App URL]

## How to Use

1. Open the application in your web browser
2. Enter the name of any city in the text input field
3. View the current weather information displayed

## API Key Setup (Optional)

While the app works without an API key using the fallback service, for better reliability:

1. Get a free API key from [OpenWeatherMap](https://openweathermap.org/api)
2. Add it to your `.streamlit/secrets.toml` file
3. The app will automatically use it for weather data

## Contributing

Feel free to fork this project and submit pull requests for any improvements!

## License

This project is open source and available under the [MIT License](LICENSE).