from google import genai
from gemini_config import API_KEY

client = genai.Client(
    api_key=API_KEY
)

models = [

    "models/gemini-3.8-flash",

    "models/gemini-3.7-flash",

    "models/gemini-3.6-flash",

    "models/gemini-3.5-flash",

    "models/gemini-3.5-flash-lite"
]

response = None

for model_name in models:

    try:

        print(f"\nTrying: {model_name}")

        response = client.models.generate_content(
            model=model_name,
            contents="Reply with only: WORKING"
        )

        print(f"✅ Success: {model_name}")

        print("\nResponse:")
        print(response.text)

        break

    except Exception as e:

        print(f"❌ Failed: {model_name}")

        print(e)

if response is None:

    print("\n❌ All Gemini models failed.")