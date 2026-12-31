# Study Bot: FAQ Chatbot in Python

A command-line chatbot that answers study questions about Python, AI, GitHub and interviews.
It matches your question to the closest stored question using TF-IDF and cosine similarity.
No external libraries or API keys are needed.

## Run
    python chatbot.py

## Test
    python -m unittest

## Add your own questions
Edit `faqs.json`.

## Limits
It only knows the questions in `faqs.json` and matches words, not meaning.
