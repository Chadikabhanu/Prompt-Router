import os
from groq import Groq
from prompts import SYSTEM_PROMPTS
from dotenv import load_dotenv

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

CONFIDENCE_THRESHOLD = 0.7

def route_and_respond(message: str, intent: dict) -> str:
    label = intent.get("intent", "unclear")
    confidence = intent.get("confidence", 0.0)

    if confidence < CONFIDENCE_THRESHOLD:
        label = "unclear"

    for key in SYSTEM_PROMPTS:
        if message.startswith(f"@{key}"):
            label = key
            message = message[len(f"@{key}"):].strip()
            print(f"[Manual Override] Routing to: {label}")
            break

    system_prompt = SYSTEM_PROMPTS.get(label, SYSTEM_PROMPTS["unclear"])

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": message}
        ],
        temperature=0.7
    )
    return response.choices[0].message.content.strip()