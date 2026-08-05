from google import genai
import os
from dotenv import load_dotenv

load_dotenv()

key = os.getenv("GEMINI_API_KEY")

print("API KEY:", key)

client = genai.Client(
    api_key=key
)

for model in client.models.list():
    print(model.name)