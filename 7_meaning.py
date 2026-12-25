"""Search by meaning, not by matching words. "Feline" finds "cat"."""
import json
import math

from gemini import post

EMBEDDER = "gemini-embedding-2"
TEXTS = ["How to look after a kitten", "Fixing a flat bicycle tyre", "Easy tomato soup"]


def numbers(text):
    """Turns text into a long list of numbers. Similar meanings get similar numbers."""
    body = {"model": f"models/{EMBEDDER}", "content": {"parts": [{"text": text}]}}
    with post(f"models/{EMBEDDER}:embedContent", body) as response:
        return json.load(response)["embedding"]["values"]


def likeness(a, b):
    return sum(x * y for x, y in zip(a, b)) / (math.hypot(*a) * math.hypot(*b))


query = numbers("task: search result | query: feline care")
scores = [(likeness(query, numbers(f"title: none | text: {text}")), text) for text in TEXTS]
for score, text in sorted(scores, reverse=True):
    print(f"{score:.2f}  {text}")
