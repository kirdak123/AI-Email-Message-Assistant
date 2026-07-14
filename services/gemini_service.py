import os

from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

MODEL_NAME = "gemini-3.5-flash"


def rewrite_message(message: str, tone: str) -> str:
    prompt = f"""
Rewrite the following message in a {tone} tone.

Rules:
- Correct grammar.
- Keep the meaning.
- Make it professional.
- Return only the rewritten message.

Message:
{message}
"""

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt,
    )

    return response.text