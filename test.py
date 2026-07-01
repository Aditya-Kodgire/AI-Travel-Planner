import os
from dotenv import load_dotenv

load_dotenv()

print(os.getenv("GOOGLE_API_KEY"))
print(os.getenv("OPENWEATHER_API_KEY"))
print(os.getenv("SERPAPI_API_KEY"))