"""Service module for interacting with Google Maps API."""

import requests
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def calculate_travel_time(origin: str, destination: str, mode: str) -> int:
    """
    Calculate travel time between two locations using Google Maps API.

    Args:
        origin (str): Starting location address
        destination (str): Destination location address
        mode (str): Mode of transportation (driving, walking, cycling)

    Returns:
        int: Travel time in minutes
    """
    google_api_key = os.getenv("GOOGLE_API_KEY")
    if not google_api_key:
        raise ValueError("Google API key is not configured")

    url = "https://maps.googleapis.com/maps/api/directions/json"
    params = {
        "origin": origin,
        "destination": destination,
        "mode": mode,
        "key": google_api_key
    }

    try:
        response = requests.get(url, params=params)
        response.raise_for_status()
        duration = response.json()["routes"][0]["legs"][0]["duration"]["value"]
        return duration // 60  # Convert seconds to minutes
    except requests.exceptions.RequestException as e:
        print(f"Google Maps API error: {e}")
        return float('inf')  # Return infinite time on error