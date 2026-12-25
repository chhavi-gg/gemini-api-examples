"""Let the model use your code. It asks for a function, you run it, it answers."""
import json

from gemini import ask, text_of

SEATS = {"beginners": 4, "advanced": 0}  # Something the model can't know.


def seats_left(group):
    return SEATS.get(group.lower(), "There is no such group")


TOOLS = [{
    "type": "function",
    "name": "seats_left",
    "description": "How many seats are left in a workshop group.",
    "parameters": {"type": "object", "properties": {"group": {"type": "string", "enum": list(SEATS)}}, "required": ["group"]},
}]

history = [{"type": "user_input", "content": "Can three friends still join the beginners workshop?"}]
for _ in range(5):  # Always have a limit.
    steps = ask(history, tools=TOOLS)
    history += steps
    calls = [step for step in steps if step["type"] == "function_call"]
    if not calls:
        print(text_of(steps))
        break
    for call in calls:
        # Only one function exists here. With more, look the name up in a list you wrote yourself.
        result = seats_left(**call["arguments"])
        print(f"(uses {call['name']} {call['arguments']} -> {result})")
        history.append({"type": "function_result", "name": call["name"], "call_id": call["id"],
                        "result": [{"type": "text", "text": json.dumps(result)}]})
