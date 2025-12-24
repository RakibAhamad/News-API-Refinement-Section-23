import requests
from send_email import send_email
import certifi

topic = "tesla"
api_key = "890603a55bfa47048e4490069ebee18c"
url = ("https://newsapi.org/v2/everything?"
       f"q={topic}&"
       "sortBy=publishedAt&"
       "apiKey=890603a55bfa47048e4490069ebee18c&"
       "Language=en")

request = requests.get(url, verify=certifi.where())
content = request.json()

body = " "

for article in content["articles"][0:20]:
    if article["title"] is not None:
        body = body + (f"Today's News Topic: {article["title"]} \n {article["description"]}"
                       f"\n {article["url"]}  \n\n")

body = body.encode("utf-8")
send_email(message=body)