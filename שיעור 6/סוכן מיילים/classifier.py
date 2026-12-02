import os

from dotenv import load_dotenv
from google import genai

# Read GEMINI_API_KEY from the .env file
load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

MODEL = "gemini-3.7-flash"


def classify_email(email, labels):
    """Ask Gemini which category an email belongs to.
    `labels` is the list of categories from config.yaml (each has name + description).
    Returns the category name."""
    # Build the list of categories for the prompt
    category_lines = "\n".join(f"- {c['name']}: {c['description']}" for c in labels)

    prompt = f"""Classify the following email into exactly one of these categories:
{category_lines}

Email:
From: {email['from']}
Subject: {email['subject']}
Snippet: {email['snippet']}"""

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt,
        config={
            # Structured output: the answer must be one of the category names
            "response_mime_type": "text/x.enum",
            "response_schema": {
                "type": "STRING",
                "enum": [c["name"] for c in labels],
            },
        },
    )
    return response.text.strip()
