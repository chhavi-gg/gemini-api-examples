"""Runs every example against a small stand-in for the API, so no key is needed."""
import json
import os
import subprocess
import sys
import threading
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

HERE = Path(__file__).parent
seen = []


def say(text):
    return [{"type": "thought", "signature": "abc"}, {"type": "model_output", "content": [{"type": "text", "text": text}]}]


class StandIn(BaseHTTPRequestHandler):
    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        seen.append((self.path, body))
        if self.headers["x-goog-api-key"] == "wrong":
            return self.reply([{"error": {"message": "API key not valid."}}], 400)
        if "embedContent" in self.path:
            text = body["content"]["parts"][0]["text"]
            return self.reply({"embedding": {"values": [1.0, 0.1] if "feline" in text or "kitten" in text else [0.1, 1.0]}})
        if body.get("stream"):
            events = [{"event_type": "step.start"}, *({"delta": {"type": "text", "text": t}} for t in ["Rain ", "falls"])]
            return self.reply("".join(f"event: x\ndata: {json.dumps(e)}\n\n" for e in events) + "event: done\ndata: [DONE]\n\n")
        last = body["input"][-1] if isinstance(body["input"], list) else {}
        if body.get("tools") and last["type"] == "user_input":
            return self.reply({"steps": [{"type": "function_call", "id": "c1", "name": "seats_left", "arguments": {"group": "beginners"}}]})
        if "response_format" in body:
            return self.reply({"steps": say('{"day":"Thursday","time":"16:00","place":"library","people":["Priya","Sam"],"minutes":60}')})
        return self.reply({"steps": say("Hello from the stand-in")})

    def reply(self, body, status=200):
        data = (body if isinstance(body, str) else json.dumps(body)).encode()
        self.send_response(status)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, *_):
        pass


class ExamplesTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), StandIn)
        threading.Thread(target=cls.server.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()

    def run_example(self, name, key="test"):
        seen.clear()
        settings = {**os.environ, "GEMINI_URL": f"http://127.0.0.1:{self.server.server_port}", "GEMINI_API_KEY": key, "PYTHONUTF8": "1"}
        return subprocess.run([sys.executable, "-B", str(HERE / name)], env=settings, capture_output=True, text=True, encoding="utf-8", timeout=30)

    def test_outputs(self):
        for name, expected in [("1_text.py", "Hello from"), ("2_stream.py", "Rain falls\n"), ("4_json.py", "Thursday at 16:00, library, 60 minutes, with Priya and Sam"),
                               ("5_image.py", "Hello from"), ("6_tools.py", "-> 4)\nHello from")]:
            done = self.run_example(name)
            self.assertEqual(done.returncode, 0, done.stderr)
            self.assertIn(expected, done.stdout, name)

    def test_chat_sends_everything_again(self):
        self.run_example("3_chat.py")
        self.assertEqual([len(body["input"]) for _, body in seen], [1, 4, 7])

    def test_meaning_puts_the_closest_first(self):
        self.assertIn("kitten", self.run_example("7_meaning.py").stdout.splitlines()[0])

    def test_a_wrong_key_gives_a_clear_message(self):
        done = self.run_example("1_text.py", key="wrong")
        self.assertEqual((done.returncode, done.stderr.strip()), (1, "Gemini said no (400): API key not valid."))


if __name__ == "__main__":
    unittest.main()
