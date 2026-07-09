# DecodeBot — Rule-Based AI Chatbot 🤖

**Project 1 — Rule-Based AI Chatbot**
*DecodeLabs Industrial Training Kit | Batch 2026*

A simple rule-based chatbot built using the **Input → Process → Output (IPO)** architecture, demonstrating intent matching, dictionary-based lookup, and graceful fallback handling.

---

## 📌 Overview

This chatbot doesn't use machine learning — it uses **deterministic rule-based logic**. User input is sanitized, matched against a predefined knowledge base of intents, and mapped to a randomized response for a more natural feel.

The project demonstrates why a **dictionary lookup (O(1))** is a far more scalable design choice than a long chain of `if-elif` statements (O(n)) as the number of supported intents grows.

---

## ⚙️ How It Works — The IPO Pipeline

| Stage | Description |
|-------|-------------|
| **1. Input** | Raw user text is captured via `input()` inside a continuous loop |
| **2. Process** | Text is **sanitized** (lowercased + stripped) → matched against the `responses` dictionary (Knowledge Base) → a **fallback** message is returned if no intent matches |
| **3. Output** | A randomly chosen response (where multiple options exist) is printed back to the user |

### Key Design Choices
- **Sanitization first**: normalizing case and whitespace ensures `"Hello"`, `"hello "`, and `"HELLO"` all match the same intent.
- **Dictionary-based Knowledge Base**: `responses.get(clean_input, [FALLBACK])` is an atomic, constant-time lookup instead of a growing if-elif chain.
- **Randomized replies**: intents with multiple response options use `random.choice()` so the bot doesn't feel robotic on repeat visits.
- **Kill command loop**: `EXIT_COMMANDS = {"bye", "exit", "quit"}` breaks the infinite `while True` loop cleanly.

---

## 📁 Project Structure

```
Chatbot-project-01/
├── Chatbot_project_01.py    # Main chatbot script
└── README.md                  # Project documentation
```

---

## 🚀 Getting Started

### Prerequisites
- Python 3.7+ (uses only the built-in `random` module — no external dependencies)

### Run the chatbot
```bash
python3 Chatbot_project_01.py
```

### Example session
```
DecodeBot: Hello! I'm your rule-based AI chatbot. Type 'bye' to exit.

You: hello
DecodeBot: Hey, good to see you!
You: what can you do
DecodeBot: I can chat using predefined rules — try greetings, questions about me, or jokes!
You: tell me a joke
DecodeBot: Why do programmers prefer dark mode? Because light attracts bugs!
You: bye
DecodeBot: Goodbye! Have a great day.
```

---

## 🧩 Supported Intents

| Intent | Example Trigger |
|--------|-----------------|
| Greeting | `hello`, `hi` |
| Status check | `how are you` |
| Identity | `what is your name` |
| Capabilities | `what can you do` |
| Humor | `tell me a joke` |
| Gratitude | `thank you`, `thanks` |
| Exit | `bye`, `exit`, `quit` |

Any unrecognized input triggers the fallback response, prompting the user toward a supported command.

---

## 🛠️ Key Skills Demonstrated

- Rule-based logic design
- Dictionary-based intent mapping (vs. if-elif ladders)
- Input sanitization/normalization
- Randomized response selection
- Loop control with kill commands

---

## 📬 Contact

**DecodeLabs**
📞 +91 89330 06408
✉️ decodelabs.tech@gmail.com
🌎 www.decodelabs.tech
📍 Greater Lucknow, India
