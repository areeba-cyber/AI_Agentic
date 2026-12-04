import os
from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv()

# Get API key
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env file")

# Create Gemini client
client = genai.Client(api_key=api_key)

# Send prompt to Gemini
response = client.interactions.create(
    model="gemini-3.8-flash",
    input="Explain what an LLM is in simple words with one example."
)

# Print generated response
print(response.output_text)
