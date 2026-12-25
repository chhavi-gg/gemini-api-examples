"""Talks to the Gemini API with nothing but Python's own library, so you can see every request."""
import json
import os
import sys
import urllib.error
import urllib.request

BASE = os.environ.get("GEMINI_URL", "https://generativelanguage.googleapis.com/v1beta")
MODEL = os.environ.get("GEMINI_MODEL", "gemini-helium")

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")  # So emoji also work when you save the output to a file on Windows.


def post(path, body):
    key = os.environ.get("GEMINI_API_KEY")
    if not key:
        sys.exit("Set GEMINI_API_KEY first. Get a key at https://aistudio.google.com/apikey")
    request = urllib.request.Request(f"{BASE}/{path}", json.dumps(body).encode(), {
        "Content-Type": "application/json",
        "x-goog-api-key": key,  # In a header, so the key never ends up in a web address or a log.
        "Api-Revision": "2026-05-20",
    })
    try:
        return urllib.request.urlopen(request, timeout=90)
    except urllib.error.HTTPError as error:
        try:
            details = json.load(error)
            details = details[0] if isinstance(details, list) else details  # Some addresses wrap it in a list.
            reason = details["error"]["message"]
        except (ValueError, KeyError, IndexError, TypeError):
            reason = error.reason
        sys.exit(f"Gemini said no ({error.code}): {reason}")


def ask(input, **more):
    """Send one request and return the steps the model took."""
    with post("interactions", {"model": MODEL, "store": False, "input": input, **more}) as response:
        return json.load(response)["steps"]


def text_of(steps):
    return "".join(part["text"] for step in steps if step["type"] == "model_output"
                   for part in step["content"] if part["type"] == "text")
