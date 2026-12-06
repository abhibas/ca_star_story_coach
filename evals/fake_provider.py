"""A tiny fake model provider, so failures can be made to happen on command.

Used by evals/run_evals.py and by tests. To try it by hand, from the project folder:
    .venv/bin/python evals/fake_provider.py fail_once_503
then set LLM_BASE_URL=http://127.0.0.1:8099/v1 in a shell (not in .env) and run ask.py.

Modes:
    ok             always answers with a valid coach reply
    fail_once_503  first request gets 503 (provider overloaded), later ones are answered
    always_503     every request gets 503
    rate_429       every request gets 429 (rate limit)
    bad_key_401    every request gets 401 (wrong key)
    hang           never answers within the client's patience (sleeps)
    empty          answers 200 with no choices
"""

import json
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

MODES = ("ok", "fail_once_503", "always_503", "rate_429", "bad_key_401", "hang", "empty")

# What the real model would return for the first sentence of the ten-turn script.
GOOD_REPLY = json.dumps({
    "parts": {"situation": "thin", "task": "missing", "action": "missing", "result": "missing"},
    "sentences": [{"id": 1, "part": "situation"}],
    "questions": [{"part": "result", "question": "What changed after that?"}],
})


def _completion(content):
    return {
        "id": "fake", "object": "chat.completion", "created": 0, "model": "fake",
        "choices": [{"index": 0, "message": {"role": "assistant", "content": content}, "finish_reason": "stop"}],
        "usage": {"prompt_tokens": 100, "completion_tokens": 50, "total_tokens": 150},
    }


def make_server(mode, hang_seconds=60, port=0):
    """Start the fake provider on localhost in a background thread.

    Returns (server, base_url). server.requests_seen counts requests received.
    Call server.shutdown() when done.
    """
    assert mode in MODES, f"unknown mode {mode}"

    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args):  # keep the console quiet
            pass

        def do_POST(self):
            self.rfile.read(int(self.headers.get("Content-Length", 0)))
            server.requests_seen += 1
            number = server.requests_seen
            if mode == "hang":
                time.sleep(hang_seconds)
            if mode == "always_503" or (mode == "fail_once_503" and number == 1):
                return self._send(503, {"error": {"message": "overloaded"}})
            if mode == "rate_429":
                return self._send(429, {"error": {"message": "rate limit"}})
            if mode == "bad_key_401":
                return self._send(401, {"error": {"message": "bad key"}})
            if mode == "empty":
                return self._send(200, {**_completion(""), "choices": []})
            self._send(200, _completion(GOOD_REPLY))

        def _send(self, code, body):
            data = json.dumps(body).encode()
            try:
                self.send_response(code)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(data)))
                self.end_headers()
                self.wfile.write(data)
            except (BrokenPipeError, ConnectionResetError):
                pass  # the client gave up waiting

    server = ThreadingHTTPServer(("127.0.0.1", port), Handler)
    server.daemon_threads = True
    server.requests_seen = 0
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server, f"http://127.0.0.1:{server.server_address[1]}/v1"


if __name__ == "__main__":
    chosen = sys.argv[1] if len(sys.argv) > 1 else "ok"
    srv, url = make_server(chosen, port=8099)
    print(f"Fake provider in mode {chosen} at {url}. Press Ctrl+C to stop.")
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        srv.shutdown()
