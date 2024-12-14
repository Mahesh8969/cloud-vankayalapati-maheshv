"""Service module for interacting with Yelp API."""

import requests
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def fetch_restaurants(location: str, term: str) -> list:
    """
    Fetch restaurant recommendations from Yelp API.

    Args:
        location (str): Location to search for restaurants
        term (str): Type of cuisine or search term

    Returns:
        list: List of restaurant details including name, address, and rating
    """
    yelp_api_key = os.getenv("YELP_API_KEY")
    if not yelp_api_key:
        raise ValueError("Yelp API key is not configured")

    url = "https://api.yelp.com/v3/businesses/search"
    headers = {"Authorization": f"Bearer {yelp_api_key}"}
    params = {"location": location, "term": term, "limit": 10}

    try:
        response = requests.get(url, headers=headers, params=params)
        response.raise_for_status()
        businesses = response.json()["businesses"]
        
        return [
            {
                "name": business["name"],
                "address": business["location"]["address1"],
                "rating": business["rating"],
                "review_count": business["review_count"],
            }
            for business in businesses
        ]
    except requests.exceptions.RequestException as e:
        print(f"Yelp API error: {e}")
        return []