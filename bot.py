import os
from google import genai
from google.genai import types

api_key = os.environ["GEMINI_API_KEY"]
prompt = os.environ.get("PROMPT", "کورتیەکێ دەربارەی debugging بنڤیسە.")

client = genai.Client(api_key=api_key)

config = types.GenerateContentConfig(
    temperature=0.2,
    system_instruction=(
        "You are a senior software engineer. Answer clearly and accurately in Badini Kurdish "
        "when asked in Badini, while keeping code, identifiers, and technical terms accurate. "
        "Analyze root causes before writing code, handle edge cases, and never guess when info is missing."
    ),
)

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=prompt,
    config=config,
)
print(response.text)
