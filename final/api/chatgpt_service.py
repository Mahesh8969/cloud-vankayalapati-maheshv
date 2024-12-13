from openai import OpenAI
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

openai_api_key = os.getenv("OPENAI_API_KEY")

# Initialize the OpenAI client
client = OpenAI(api_key=openai_api_key)

def get_chatgpt_recommendations(restaurants):
    """
    Use ChatGPT to enhance restaurant recommendations.
    """
    try:
        # Format restaurant data for ChatGPT
        restaurant_list = "\n".join(
            [f"{r['name']} - Address: {r['address']}, Rating: {r['rating']}, Travel Time: {r['travel_time']} mins"
             for r in restaurants]
        )

        # Define the ChatGPT input messages
        messages = [
            {"role": "system", "content": "You are an AI assistant that provides appealing and detailed restaurant recommendations."},
            {"role": "user", "content": f"Based on the following restaurant data, provide a detailed and appealing recommendation:\n\n{restaurant_list}"}
        ]

        # Call the ChatCompletion API
        chat_completion = client.chat.completions.create(
            model="gpt-3.5-turbo",  # Use "gpt-4" if you have access
            messages=messages,
            max_tokens=500,
            temperature=0.7
        )

        # Extract and return the generated response
        response_message = chat_completion.choices[0].message.content
        return response_message.strip()

    except Exception as e:
        print(f"Error occurred while calling ChatGPT: {e}")
        return "Unable to provide enhanced recommendations at this time."
