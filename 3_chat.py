"""A chat that remembers. The model doesn't: we send the whole conversation every time."""
from gemini import ask, text_of

history = []
for message in ["I have 2 dogs.", "My neighbour has 3 cats.", "How many paws is that in total?"]:
    history.append({"type": "user_input", "content": message})
    steps = ask(history)
    history += steps  # Keep every step exactly as it came, or the next turn can fail.
    print(f"You:    {message}\nGemini: {text_of(steps)}\n")
