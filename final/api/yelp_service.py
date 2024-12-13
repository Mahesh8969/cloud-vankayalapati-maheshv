import requests
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

yelp_api_key = os.getenv("YELP_API_KEY")

def fetch_restaurants(location, term):
    url = "https://api.yelp.com/v3/businesses/search"
    headers = {"Authorization": f"Bearer {yelp_api_key}"}
    params = {"location": location, "term": term, "limit": 10}
    response = requests.get(url, headers=headers, params=params)
    response.raise_for_status()
    businesses = response.json()["businesses"]
    return [
        {
            "name": b["name"],
            "address": b["location"]["address1"],
            "rating": b["rating"],
            "review_count": b["review_count"],
        }
        for b in businesses
    ]
