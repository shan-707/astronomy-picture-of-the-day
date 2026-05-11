import requests
import streamlit as st

apikey = "97SWVlEEGHKyQSkr65Z1K3AnmhWDqjt9RP6RmKOr"

url = f"https://api.nasa.gov/planetary/apod?api_key={apikey}"

response = requests.get(url)
content = response.json()

st.title("Astronomy Image of Day")
st.subheader(content["title"])
st.image(content["url"])
st.info(f"Copyright : {content["copyright"]}")
st.text(content["date"]+ '\n' + content["explanation"])