import requests
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()
google_api_key = os.getenv("GOOGLE_API_KEY")

def calculate_travel_time(origin, destination, mode):
    url = "https://maps.googleapis.com/maps/api/directions/json"
    params = {
        "origin": origin,
        "destination": destination,
        "mode": mode,
        "key": google_api_key
    }
    response = requests.get(url, params=params)
    response.raise_for_status()
    duration = response.json()["routes"][0]["legs"][0]["duration"]["value"]
    return duration // 60  # Convert seconds to minutes
 
