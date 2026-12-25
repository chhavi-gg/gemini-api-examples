"""Ask a question, get an answer."""
from gemini import ask, text_of

print(text_of(ask("Explain what an API is to a 12-year-old, in two sentences.")))
