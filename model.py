import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
ai = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

print("--- Available Models for your API Key ---")
# Using the .models.list() method from the new SDK
for model in ai.models.list():
    # Only show models that support 'generateContent' to filter out technical ones
    if 'generateContent' in model.supported_actions:
        print(f"Model ID: {model.name}")