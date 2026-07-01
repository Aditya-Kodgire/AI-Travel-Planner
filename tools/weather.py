import requests
import os
from dotenv import load_dotenv

load_dotenv()

def get_weather(city):
    key = os.getenv("OPENWEATHER_API_KEY")

    url = (
        f"https://api.openweathermap.org/data/2.5/weather"
        f"?q={city}&appid={key}&units=metric"
    )

    response = requests.get(url)

    return response.json()

if __name__ == "__main__":
    print(get_weather("Goa"))