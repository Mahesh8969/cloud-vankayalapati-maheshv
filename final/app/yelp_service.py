import requests
import os

YELP_API_KEY = "S77cAS1xKYrnnnxaUj06NRnVqN9hc0yOr6Jn60KrPIzQMb4GCuIGze9QACpBVH9G2sbQGXEdwawTiNQ78rjV3WzOMekpbAsDMCr_Kl__OHouA76iKB7MhPNcBEdVZ3Yx"

def fetch_restaurants(location, term):
    url = "https://api.yelp.com/v3/businesses/search"
    headers = {"Authorization": f"Bearer {YELP_API_KEY}"}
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
 
