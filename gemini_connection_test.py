
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

print("Testing Gemini 3.5 Flash Lite...")

try:
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents="Reply with exactly: GEMINI WORKING"
    )

    print("SUCCESS!")
    print(response.text)

except Exception as e:
    print("Request failed:", type(e).__name__)
    print(e)
