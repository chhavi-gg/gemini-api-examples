"""Turn a messy message into data your code can use."""
import json

from gemini import ask, text_of

MESSAGE = "hey can we meet thursday 4pm at the library? bring priya and sam, need about an hour"
SCHEMA = {
    "type": "object",
    "properties": {
        "day": {"type": "string"},
        "time": {"type": "string", "description": "24-hour time, such as 16:00"},
        "place": {"type": "string"},
        "people": {"type": "array", "items": {"type": "string"}},
        "minutes": {"type": "integer"},
    },
    "required": ["day", "time", "place", "people", "minutes"],
}

steps = ask(f"Find the meeting details:\n{MESSAGE}",
            response_format={"type": "text", "mime_type": "application/json", "schema": SCHEMA})
meeting = json.loads(text_of(steps))
print(f"{meeting['day']} at {meeting['time']}, {meeting['place']}, {meeting['minutes']} minutes, with {' and '.join(meeting['people'])}")
