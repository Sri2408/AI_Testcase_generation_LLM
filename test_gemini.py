# test_gemini.py

import os
from dotenv import load_dotenv
import google.generativeai as genai

# Load environment variables from .env
load_dotenv()

# Get the API key
api_key = os.getenv("GEMINI_API_KEY")

# Configure the Gemini API client
genai.configure(api_key=api_key)

# Create a model instance (text-only model)
model = genai.GenerativeModel(model_name="gemini-1.5-pro")

# Send a simple test prompt
response = model.generate_content("Say Hello in a fun way!")

# Print the AI response
print(response.text)
