"""Service module for interacting with OpenAI's ChatGPT API."""

from openai import OpenAI
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def get_chatgpt_recommendations(restaurants: list) -> str:
    """
    Get enhanced restaurant recommendations using ChatGPT.

    Args:
        restaurants (list): List of restaurant recommendations with their details

    Returns:
        str: Enhanced recommendation text from ChatGPT
    """
    openai_api_key = os.getenv("OPENAI_API_KEY")
    if not openai_api_key:
        raise ValueError("OpenAI API key is not configured")

    client = OpenAI(api_key=openai_api_key)

    try:
        restaurant_list = "\n".join(
            [f"{r['name']} - Address: {r['address']}, Rating: {r['rating']}, "
             f"Travel Time: {r['travel_time']} mins"
             for r in restaurants]
        )

        messages = [
            {
                "role": "system",
                "content": "You are an AI assistant that provides appealing and "
                          "detailed restaurant recommendations."
            },
            {
                "role": "user",
                "content": f"Based on the following restaurant data, provide a "
                          f"detailed and appealing recommendation:\n\n{restaurant_list}"
            }
        ]

        chat_completion = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=messages,
            max_tokens=500,
            temperature=0.7
        )

        return chat_completion.choices[0].message.content.strip()

    except Exception as e:
        print(f"Error occurred while calling ChatGPT: {e}")
        return "Unable to provide enhanced recommendations at this time."