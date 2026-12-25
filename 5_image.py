"""Ask about a picture:  python 5_image.py photo.jpg "What is in this picture?" """
import base64
import mimetypes
import sys
from pathlib import Path

from gemini import ask, text_of

path = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).parent / "docs" / "shapes.png")
question = sys.argv[2] if len(sys.argv) > 2 else "Which shapes and colours are in this picture?"

print(text_of(ask([
    {"type": "text", "text": question},
    {"type": "image", "mime_type": mimetypes.guess_type(path)[0], "data": base64.b64encode(path.read_bytes()).decode()},
])))
