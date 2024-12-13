from openai import OpenAI

# Set your OpenAI API key
OPENAI_API_KEY = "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"


# Initialize the client with the API key
client = OpenAI(api_key=OPENAI_API_KEY)

# Call the ChatCompletion API
try:
    chat_completion = client.chat.completions.create(
        model="gpt-3.5-turbo",  # Use "gpt-4" if you have access
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": "Hello world"}
        ],
    )

    # Access the response correctly
    response_message = chat_completion.choices[0].message.content

    # Print the response
    print("ChatGPT Response:")
    print(response_message.strip())

except Exception as e:
    print(f"Error occurred: {e}")