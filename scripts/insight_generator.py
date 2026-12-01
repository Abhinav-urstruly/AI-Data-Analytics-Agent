from google import genai
from gemini_config import API_KEY

import pandas as pd

client = genai.Client(
    api_key=API_KEY
)


def generate_insight(csv_file):

    df = pd.read_csv(csv_file)

    data = df.to_string(index=False)

    prompt = f"""
You are a senior cricket analyst.

Here is the query output:

{data}

Generate:

1. Key Insight
2. Important Observation
3. Summary

Keep response under 120 words.
"""

    models = [

        "models/gemini-3.5-flash-lite",

        "models/gemini-3.5-flash",

        "models/gemini-3.6-flash"
    ]

    for model_name in models:

        try:

            response = client.models.generate_content(
                model=model_name,
                contents=prompt
            )

            return response.text

        except:

            pass

    return "Insight generation failed."


if __name__ == "__main__":

    insight = generate_insight(
        "output/query_result.csv"
    )

    print("\n📊 INSIGHT\n")

    print(insight)

    with open(
        "output/insight_report.txt",
        "w",
        encoding="utf-8"
    ) as f:

        f.write(insight)

    print(
        "\n✅ insight_report.txt saved"
    )