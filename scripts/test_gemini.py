from google import genai
from gemini_config import API_KEY

print("✅ API Key Loaded")

client = genai.Client(
    api_key=API_KEY
)

print("✅ Client Created")

try:

    print("🚀 Sending Request...")

    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents="What is IPL?"
    )

    print("\n✅ Response Received:\n")

    print(response.text)

except Exception as e:

    print("\n❌ ERROR:\n")

    print(e)