"""
Project 1: Rule-Based AI Chatbot
DecodeLabs Industrial Training Kit - 2026

Architecture: IPO Model (Input -> Process -> Output)
- Sanitization: lowercase + strip whitespace
- Knowledge Base: dictionary (O(1) lookup) instead of if-elif ladder (O(n))
- Fallback: default response for unmatched input
- Exit: continuous while loop broken by a kill command
"""

import random

# ---------- PROCESS: Knowledge Base (Intent -> Responses) ----------
responses = {
    "hello": ["Hi there!", "Hello!", "Hey, good to see you!"],
    "hi": ["Hello!", "Hi!"],
    "how are you": ["I'm just a bunch of if-else logic, but I'm doing great!", "Running smoothly, thanks for asking!"],
    "what is your name": ["I'm DecodeBot, your rule-based AI assistant.", "Call me DecodeBot!"],
    "what can you do": ["I can chat using predefined rules — try greetings, questions about me, or jokes!"],
    "tell me a joke": ["Why do programmers prefer dark mode? Because light attracts bugs!",
                        "Why did the AI go to therapy? It had too many unresolved dependencies."],
    "thank you": ["You're welcome!", "Anytime!"],
    "thanks": ["No problem!", "Happy to help!"],
    "bye": ["Goodbye! Have a great day."],
    "exit": ["Session terminated. Goodbye!"],
    "quit": ["Shutting down. See you next time!"],
}

EXIT_COMMANDS = {"bye", "exit", "quit"}
FALLBACK = "I do not understand that yet. Try saying 'hello' or ask what I can do!"


def sanitize(raw_input: str) -> str:
    """Normalize input: lowercase + strip leading/trailing whitespace."""
    return raw_input.lower().strip()


def get_response(clean_input: str) -> str:
    """Dictionary-based intent lookup with fallback (atomic .get() operation)."""
    options = responses.get(clean_input, [FALLBACK])
    return random.choice(options) if isinstance(options, list) else options


def chat():
    print("DecodeBot: Hello! I'm your rule-based AI chatbot. Type 'bye' to exit.\n")

    while True:  # The Heartbeat: infinite loop until kill command
        raw_input_text = input("You: ")
        clean_input = sanitize(raw_input_text)

        if clean_input in EXIT_COMMANDS:
            print(f"DecodeBot: {get_response(clean_input)}")
            break  # Kill Command

        reply = get_response(clean_input)
        print(f"DecodeBot: {reply}")


if __name__ == "__main__":
    chat()
