import json
import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def classify_intent(message: str) -> dict:
    classifier_prompt = f"""Your task is to classify the user's intent.
Choose one label: code, data, writing, career, unclear.
Respond with ONLY a JSON object with keys "intent" and "confidence" (float 0.0-1.0).
No other text. User message: {message}"""

    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": classifier_prompt}],
            temperature=0
        )
        raw = response.choices[0].message.content.strip()
        if "```" in raw:
            raw = raw.split("```")[1]
            if raw.startswith("json"):
                raw = raw[4:]
        result = json.loads(raw.strip())
        if "intent" not in result or "confidence" not in result:
            raise ValueError("Missing keys")
        return result
    except Exception as e:
        print(f"[Classifier Error] {e} — defaulting to 'unclear'")
        return {"intent": "unclear", "confidence": 0.0}