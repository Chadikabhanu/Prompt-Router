import sys
import time
from classifier import classify_intent
from router import route_and_respond
from logger import log_route

def process_message(message: str):
    print(f"\n{'='*60}")
    print(f"USER: {message}")

    intent = classify_intent(message)
    print(f"[Classifier] Intent: {intent['intent']} | Confidence: {intent['confidence']:.2f}")

    response = route_and_respond(message, intent)
    print(f"[Response]\n{response}")

    log_route(message, intent, response)
    print(f"[Logged to route_log.jsonl]")

TEST_MESSAGES = [
    "how do i sort a list of objects in python?",
    "explain this sql query for me",
    "This paragraph sounds awkward, can you help me fix it?",
    "I'm preparing for a job interview, any tips?",
    "what's the average of these numbers: 12, 45, 23, 67, 34",
    "Help me make this better.",
    "I need to write a function that takes a user id and returns their profile",
    "hey",
    "Can you write me a poem about clouds?",
    "Rewrite this sentence to be more professional.",
    "I'm not sure what to do with my career.",
    "what is a pivot table",
    "fxi thsi bug pls: for i in range(10) print(i)",
    "How do I structure a cover letter?",
    "My boss says my writing is too verbose.",
]

if __name__ == "__main__":
    if len(sys.argv) > 1:
        process_message(" ".join(sys.argv[1:]))
    else:
        for msg in TEST_MESSAGES:
            process_message(msg)
            time.sleep(4)