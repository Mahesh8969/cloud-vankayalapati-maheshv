from flask import Flask, render_template, request, jsonify
from yelp_service import fetch_restaurants
from google_service import calculate_travel_time
from chatgpt_service import get_chatgpt_recommendations
import os

app = Flask(
    __name__,
    template_folder=os.path.abspath("./templates"),  # Absolute path to templates folder
    static_folder=os.path.abspath("./static"),       # Absolute path to static folder
    static_url_path="/static"                        # URL prefix for static files
)
# Home route to serve the HTML file
@app.route("/")
def index():
    return render_template("index.html")

# Recommendation route
@app.route("/recommend", methods=["POST"])
def recommend():
    try:
        # Parse JSON data from the frontend
        user_input = request.json
        print(f"Received Input: {user_input}")  # Debug

        location = user_input.get("location")
        cuisine = user_input.get("cuisine")
        travel_mode = user_input.get("travel_mode")
        max_time = int(user_input.get("max_time"))

        # Check if required inputs are provided
        if not location or not cuisine or not travel_mode or not max_time:
            return jsonify({"error": "Missing required input fields"}), 400

        # Fetch restaurants from Yelp API
        restaurants = fetch_restaurants(location, cuisine)
        print(f"Restaurants: {restaurants}")  # Debug

        # Calculate travel time for each restaurant using Google Maps API
        recommendations = []
        for restaurant in restaurants:
            travel_time = calculate_travel_time(location, restaurant["address"], travel_mode)
            if travel_time <= max_time:
                recommendations.append({
                    "name": restaurant["name"],
                    "address": restaurant["address"],
                    "rating": restaurant["rating"],
                    "travel_time": travel_time
                })
                        
        # Enhance recommendations with ChatGPT
        enhanced_recommendation = get_chatgpt_recommendations(recommendations)

        return jsonify({
            "recommendations": recommendations,
            "enhanced_recommendation": enhanced_recommendation
        })

        # Return the recommendations as JSON
        print(f"Recommendations: {recommendations}")  # Debug
        return jsonify(recommendations)

    except Exception as e:
        print(f"Error: {e}")  # Debug
        print(f"Error: {e}")
        return jsonify({"error": "An error occurred while processing your request"}), 500

if __name__ == "__main__":
    # Debugging enabled for local development
    app.run(host="127.0.0.1", port=3000, debug=True)
