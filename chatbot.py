"""Study-help FAQ chatbot using TF-IDF and cosine similarity (standard library only)."""
import json
import math
import re
from collections import Counter
from pathlib import Path

STOPWORDS = {"a", "an", "the", "is", "are", "am", "i", "do", "does", "to", "of",
             "in", "on", "for", "and", "or", "me", "my", "can", "you", "what",
             "how", "it", "be", "should", "s"}
THRESHOLD = 0.25  # below this score the bot says it does not know
FALLBACK = "Sorry, I don't know that yet. Try asking about Python, AI, GitHub or interviews."


def tokenize(text):
    return [w for w in re.findall(r"[a-z0-9]+", text.lower()) if w not in STOPWORDS]


class Chatbot:
    def __init__(self, faqs):
        self.faqs = faqs
        docs = [tokenize(f["question"]) for f in faqs]
        seen = Counter(word for doc in docs for word in set(doc))
        # Rare words get a higher weight than common ones.
        self.idf = {w: math.log((1 + len(docs)) / (1 + n)) + 1 for w, n in seen.items()}
        self.vectors = [self.vectorize(doc) for doc in docs]

    def vectorize(self, words):
        vec = {w: c * self.idf[w] for w, c in Counter(words).items() if w in self.idf}
        length = math.sqrt(sum(v * v for v in vec.values()))
        return {w: v / length for w, v in vec.items()} if length else {}

    def reply(self, message):
        query = self.vectorize(tokenize(message))
        scores = [sum(v * doc.get(w, 0) for w, v in query.items()) for doc in self.vectors]
        best = max(range(len(scores)), key=scores.__getitem__)
        return self.faqs[best]["answer"] if scores[best] >= THRESHOLD else FALLBACK


def load_bot(path=Path(__file__).with_name("faqs.json")):
    return Chatbot(json.loads(Path(path).read_text(encoding="utf-8")))


def main():
    bot = load_bot()
    print("Study Bot: ask me a question. Type 'quit' to exit.")
    while True:
        try:
            message = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if message.lower() in {"quit", "exit", "bye"}:
            break
        if message:
            print("Bot:", bot.reply(message))
    print("Bot: Goodbye!")


if __name__ == "__main__":
    main()
