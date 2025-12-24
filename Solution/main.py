import requests
import streamlit as st

# Prepare API key and API url
api_key = "qxfS2rHE1ls5MTDiEGNpGQfk9rBEVurI4PmQ2Ysm"
url = "https://api.nasa.gov/planetary/apod?api_key=qxfS2rHE1ls5MTDiEGNpGQfk9rBEVurI4PmQ2Ysm"

# Get the request data as a dictionary
response1 = requests.get(url)
data = response1.json()

# Extract the image title, url and, explanation
title = data["title"]
image_url = data["url"]
explanation = data["explanation"]

# Download the image
image_filepath = "img.png"
response2 = requests.get(image_url)
with open(image_filepath, 'wb') as file:
    file.write(response2.content)

st.title(title)
st.image(image_filepath)
st.write(explanation)
