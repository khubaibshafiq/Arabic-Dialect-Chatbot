import json
from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def parse_json_response(response_text):
    """Parse JSON response from Groq, handling markdown formatting."""
    try:
        return json.loads(response_text.strip())
    except json.JSONDecodeError:
        if "```json" in response_text:
            json_str = response_text.split("```json")[1].split("```")[0].strip()
            return json.loads(json_str)
        elif "```" in response_text:
            json_str = response_text.split("```")[1].split("```")[0].strip()
            return json.loads(json_str)
        else:
            raise ValueError(f"Could not parse response as JSON. Response: {response_text[:200]}")

def call_groq(system_prompt, user_message):
    """Call Groq API and return parsed response."""
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        max_tokens=500,
        messages=[
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": user_message
            }
        ]
    )
    
    response_text = response.choices[0].message.content.strip()
    return parse_json_response(response_text)

def validate_dialect(dialect):
    """Validate dialect parameter."""
    valid_dialects = ["hijazi", "najdi", "gulf"]
    return dialect in valid_dialects

def validate_text(text):
    """Validate text parameter."""
    return text.strip() != ""