# LLM-Powered Prompt Router

A Python service that classifies user intent and routes requests to specialized AI personas.

## How It Works
1. User message is sent to `classify_intent()` which calls Groq LLM
2. Returns intent label (code/data/writing/career/unclear) + confidence score
3. `route_and_respond()` selects the matching expert system prompt
4. A second LLM call generates a high-quality response
5. All decisions are logged to `route_log.jsonl`

## Setup
1. Install dependencies: `pip install groq python-dotenv`
2. Create `.env` file with: `GROQ_API_KEY=your_key`
3. Run: `python main.py`

## Expert Personas
- Code Expert
- Data Analyst
- Writing Coach
- Career Advisor

## Features
- Intent classification with confidence scores
- Confidence threshold (0.7) — low confidence routes to unclear
- Manual override with @intent prefix (e.g. @code fix this bug)
- JSON Lines logging to route_log.jsonl
- Graceful error handling