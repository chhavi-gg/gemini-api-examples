# Gemini API Examples

![Seven steps, from asking a question to search by meaning](docs/cover.jpg)

Seven small Python programs, one for each thing you'll need most. Nothing to install, so you can see exactly what is sent.

| Before you start | |
| --- | --- |
| **Who it's for** | People already building, who need the code for one task |
| **Know first** | Simple Python |
| **Why it matters** | Most AI apps are these seven calls put together in different ways |
| **At the end** | Seven small pieces you can copy into your own project |
| **Time and cost** | About 15 minutes each. Needs a Gemini key, and use may cost money |

| File | What you learn |
| --- | --- |
| [1_text.py](1_text.py) | Ask a question |
| [2_stream.py](2_stream.py) | Show the answer as it is written |
| [3_chat.py](3_chat.py) | Keep a conversation going |
| [4_json.py](4_json.py) | Turn a messy message into clean data |
| [5_image.py](5_image.py) | Ask about a picture |
| [6_tools.py](6_tools.py) | Let the model use your code |
| [7_meaning.py](7_meaning.py) | Search by meaning |

## Start

1. [Get a key](https://aistudio.google.com/apikey).
2. Set it. On Mac or Linux: `export GEMINI_API_KEY="your key"`. In PowerShell: `$env:GEMINI_API_KEY = "your key"`
3. Run `python 1_text.py`

Usage can cost money. Check the [price list](https://ai.google.dev/gemini-api/docs/pricing) first.

## Keep your key safe

Never put it in a file you upload, or in a web page. Anyone who finds it can spend your money. If it leaks, delete it and make a new one.

## Models change

These use `gemini-helium` and the Interactions API, which were current on 25 December 2026. For another model, set `GEMINI_MODEL`. The [model list](https://ai.google.dev/gemini-api/docs/models) shows what is available.

For a real app, Google's own library handles retries and more. Learn the shape here, then switch.

## Three ideas to try

- **Easy:** Join files 4 and 5: a photo of a poster becomes clean data.
- **Medium:** Join files 3 and 6: a chat that can look something up.
- **Harder:** Use file 7 to search your own notes by meaning, and compare it with a normal word search.

## Where this is used at work

Developers use small tested examples like these when they add one AI feature to an app that already exists.

## Next step

This is a place to look things up, not a course. To learn in order, start with [Ten Gemini Projects](https://github.com/chhavi-gg/ten-gemini-projects) or [the AI path](https://github.com/chhavi-gg/agentic-ai-learning-path).

## Check your changes

```bash
python -m unittest
```

The tests use a small stand-in server built from the official documentation, so they need no key and cost nothing. They can't tell you if Google changes the real API.

[MIT licence](LICENSE)
