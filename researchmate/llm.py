import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY not found. Check your .env file.")

client = Groq(api_key=api_key)

MODEL_NAME = "openai/gpt-oss-120b"

def generate_response(prompt):
    try:
        completion = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[
                {
                    "role": "system",
                    "content": "You are ResearchMate AI 2.0, a helpful and accurate AI research assistant. Explain topics clearly and distinguish verified evidence from uncertainty."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.3,
            max_completion_tokens=2048
        )

        return completion.choices[0].message.content

    except Exception as error:
        return f"AI connection error: {error}"
