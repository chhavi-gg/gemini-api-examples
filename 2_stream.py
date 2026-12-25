"""Show the answer while it is being written. It feels much faster to the reader."""
import json

from gemini import MODEL, post

body = {"model": MODEL, "store": False, "stream": True, "input": "Write a four-line poem about monsoon rain."}
with post("interactions?alt=sse", body) as response:
    for line in response:
        if not line.startswith(b"data: {"):
            continue
        event = json.loads(line[6:])
        delta = event.get("delta", {})
        if delta.get("type") == "text":
            print(delta["text"], end="", flush=True)
print()
