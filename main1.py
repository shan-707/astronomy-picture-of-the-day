import os
import requests
import streamlit as st
from dotenv import load_dotenv

load_dotenv()

# API key from environment variable
apikey = os.getenv("APIKEY")

url = f"https://api.nasa.gov/planetary/apod?api_key={apikey}"

@st.cache_data
def fetch_apod():
    try:
        res = requests.get(url, timeout=10)
        res.raise_for_status()
        return res.json()
    except requests.exceptions.RequestException as e:
        return {"error": str(e)}

content = fetch_apod()

st.title("Astronomy Picture of the Day")

# Handle API errors
if "error" in content:
    st.error(content["error"])
    st.stop()

st.subheader(content.get("title", "No title available"))

media_type = content.get("media_type")

if media_type == "image":
    image_url = content.get("hdurl") or content.get("url")
    if image_url:
        st.image(image_url)
    else:
        st.warning("Image URL missing.")
elif media_type == "video":
    video_url = content.get("url")
    if video_url:
        st.video(video_url)
    else:
        st.warning("Video URL missing.")
else:
    st.warning(f"Unknown media type: {media_type}")

st.write(content.get("explanation", "No explanation available"))

st.info(f"Date: {content.get('date', 'N/A')}")

if content.get("copyright"):
    st.caption(f"Copyright: {content['copyright']}")
else:
    st.caption("Copyright: NASA / Public Domain")