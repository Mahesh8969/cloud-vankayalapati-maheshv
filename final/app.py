from flask import Flask, render_template, request, jsonify
from api.yelp_service import fetch_restaurants
from api.google_service import calculate_travel_time
from api.chatgpt_service import get_chatgpt_recommendations
import os

app = Flask(__name__)

@app.route("/")
def index():
    """Serve the main application page."""
    return render_template("index.html")

@app.route("/api/maps-script")
def maps_script():
    """Generate Google Maps API script URL with API key."""
    google_api_key = os.getenv("GOOGLE_API_KEY")
    if not google_api_key:
        return jsonify({"error": "Google API key is not configured"}), 500

    script_url = (
        "https://maps.googleapis.com/maps/api/js"
        f"?key={google_api_key}&libraries=places&callback=initAutocomplete"
    )
    return jsonify({"script_url": script_url})

@app.route("/recommend", methods=["POST"])
def recommend():
    """
    Process restaurant recommendations based on user input.
    
    Returns:
        JSON response containing restaurant recommendations and enhanced suggestions.
    """
    try:
        user_input = request.json
        location = user_input.get("location")
        cuisine = user_input.get("cuisine")
        travel_mode = user_input.get("travel_mode")
        max_time = int(user_input.get("max_time"))

        if not all([location, cuisine, travel_mode, max_time]):
            return jsonify({"error": "Missing required input fields"}), 400

        restaurants = fetch_restaurants(location, cuisine)
        
        recommendations = []
        for restaurant in restaurants:
            travel_time = calculate_travel_time(
                location, restaurant["address"], travel_mode
            )
            if travel_time <= max_time:
                recommendations.append({
                    "name": restaurant["name"],
                    "address": restaurant["address"],
                    "rating": restaurant["rating"],
                    "travel_time": travel_time
                })

        enhanced_recommendation = get_chatgpt_recommendations(recommendations)

        return jsonify({
            "recommendations": recommendations,
            "enhanced_recommendation": enhanced_recommendation
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=4400, debug=True)
