import streamlit as st
import json
import requests 

st.title("Weather App")
city = st.text_input("Enter a city name:")
if (city):
    response = requests.get(f'http://api.weatherapi.com/v1/current.json?key=7761a7df36ca42e7bd3104006262502&q={city}')
    if (response.status_code == 200):
        data = response.json()
        current = data['current']
        location = data['location']
        
        # Display location
        st.write(f"*Location:* {location['name']}, {location['country']}")
        
        # Display weather conditions
        col1, col2 = st.columns(2)
        
        with (col1):
            st.metric("Temperature", f"{current['temp_c']}°C", f"Feels like {current['feelslike_c']}°C")
            st.metric("Wind Speed", f"{current['wind_kph']} km/h")
            st.metric("Pressure", f"{current['pressure_mb']} mb")
            
        with (col2):
            st.metric("Weather", current['condition']['text'])
            st.metric("Humidity", f"{current['humidity']}%")
            st.metric("Visibility", f"{current['vis_km']} km")
        
        temp_c = current['temp_c']
        
        # Define weather conditions with messages and better images
        weather_conditions = [
            (18, "It's cold outside, wear a jacket!", "https://media.giphy.com/media/3o6Zt481isNVuQI1l6/giphy.gif"),
            (25, "The weather is pleasant, enjoy your day!", "https://cdn-icons-png.flaticon.com/512/3104/3104564.png"),
            (float('inf'), "It's hot outside, stay hydrated!", "https://cdn-icons-png.flaticon.com/512/3050/3050159.png")
        ]
        
        # Find matching condition and display
        for threshold, message, image_url in weather_conditions:
            if (temp_c < threshold):
                st.info(message)
                st.image(image_url, width=150)
                break
    else:
        st.error(f"Error: Unable to fetch weather data (Status code: {response.status_code})")