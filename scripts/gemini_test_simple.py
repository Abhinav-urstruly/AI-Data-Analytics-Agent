from google import genai
from gemini_config import API_KEY

client = genai.Client(
    api_key=API_KEY
)

response = client.models.generate_content(
    model="models/gemini-3.8-flash",
    contents="Say Hello"
)

print(response.text)