import streamlit as st
import requests

# --- Minimal UI ---
st.set_page_config(page_title="Minimal Weather", layout="centered")
st.markdown("<h1 style='text-align: center;'>Weather App</h1>", unsafe_allow_html=True)

# --- API Input & Query ---
city = st.text_input("City")

# Get API key from secrets with error handling
import os

try:
    # Try to get from Streamlit secrets first
    api_key = st.secrets["WEATHER_API_KEY"]
    st.success("API key loaded successfully from secrets!")
except KeyError:
    # Fallback: try environment variable
    try:
        api_key = os.environ["WEATHER_API_KEY"]
        st.success("API key loaded successfully from environment!")
    except KeyError:
        # Fallback: hardcode for testing (NOT recommended for production)
        api_key = "cfd05e2a093d4f4486292020252409"
        st.warning("Using hardcoded API key - this is not secure for production!")
except Exception as e:
    st.error(f"Error accessing secrets: {e}")
    st.stop()

def get_weather(city, api_key):
    try:
        # Try OpenWeatherMap first
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
        response = requests.get(url, timeout=10)
        
        if response.status_code == 401:
            # If API key is invalid, try a free alternative API
            return get_weather_alternative(city)
        
        response.raise_for_status()
        resp = response.json()
        
        if resp.get("cod") != 200:
            return None, resp.get("message", "Unknown error")
            
        return {
            "desc": resp["weather"][0]["description"].capitalize(),
            "temp": resp["main"]["temp"],
            "humidity": resp["main"]["humidity"],
            "wind": resp["wind"]["speed"],
            "icon": resp["weather"][0]["icon"]
        }, None
        
    except requests.exceptions.RequestException as e:
        if "401" in str(e):
            return get_weather_alternative(city)
        return None, f"Network error: {str(e)}"
    except KeyError as e:
        return None, f"Data parsing error: Missing field {str(e)}"
    except Exception as e:
        return None, f"Unexpected error: {str(e)}"

def get_weather_alternative(city):
    """Fallback function using a free weather API"""
    try:
        # Using wttr.in API (free, no API key required)
        url = f"https://wttr.in/{city}?format=j1"
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        resp = response.json()
        
        current = resp["current_condition"][0]
        return {
            "desc": current["weatherDesc"][0]["value"],
            "temp": int(current["temp_C"]),
            "humidity": int(current["humidity"]),
            "wind": float(current["windspeedKmph"]) * 0.278,  # Convert km/h to m/s
            "icon": "01d"  # Default icon since wttr.in uses different format
        }, None
        
    except Exception as e:
        return None, f"Alternative API error: {str(e)}"

if city:
    data, error = get_weather(city, api_key)
    if data:
        st.markdown(
            f"""<div style='text-align: center;'>
                <img src='http://openweathermap.org/img/wn/{data['icon']}@2x.png'>
                <h2>{data['temp']}&deg;C</h2>
                <p>{data['desc']}</p>
                <p>Humidity: {data['humidity']}% &nbsp; Wind: {data['wind']} m/s</p>
            </div>""", unsafe_allow_html=True
        )
    else:
        st.error(f"Error: {error}" if error else "City not found or API error.")

# --- Footer ---
st.markdown("<hr><small style='display:block; text-align:center;'>Minimal Weather • Powered by Streamlit & OpenWeather</small>", unsafe_allow_html=True)
