"""Run scripts/verify_connection.py against a local mock API (no network)."""
from __future__ import annotations

import json
import os
import subprocess
import sys
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "scripts" / "verify_connection.py"


class Handler(BaseHTTPRequestHandler):
    auth_ok = True
    models = ["deepseek-v4.1-flash", "qwen3.8-27b"]

    def log_message(self, *args):  # silence test output
        pass

    def _send(self, code: int, payload: dict) -> None:
        body = json.dumps(payload).encode()
        self.send_response(code)
        self.send_header("content-type", "application/json")
        self.send_header("content-length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path.endswith("/models"):
            if not self.auth_ok:
                return self._send(401, {"error": {"code": "invalid_api_key", "message": "Invalid API key provided."}})
            return self._send(200, {"object": "list", "data": [{"id": m} for m in self.models]})
        return self._send(404, {"error": {"message": "not found"}})

    def do_POST(self):
        length = int(self.headers.get("content-length", 0))
        body = json.loads(self.rfile.read(length) or b"{}")
        if not self.auth_ok:
            return self._send(401, {"error": {"code": "invalid_api_key", "message": "Invalid API key provided."}})
        return self._send(
            200,
            {
                "id": "c1",
                "model": body.get("model"),
                "choices": [{"index": 0, "message": {"role": "assistant", "content": "OK"}, "finish_reason": "stop"}],
                "usage": {"prompt_tokens": 6, "completion_tokens": 1, "total_tokens": 7},
            },
        )


def run_verify(args, env_extra, expect_code):
    env = {k: v for k, v in os.environ.items() if k != "PROROUTER_API_KEY"}
    env.update(env_extra)
    proc = subprocess.run(
        [sys.executable, str(SCRIPT), *args],
        capture_output=True,
        text=True,
        env=env,
        timeout=60,
    )
    assert proc.returncode == expect_code, (proc.returncode, proc.stdout, proc.stderr)
    return proc.stdout


def start_server():
    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    base = "http://127.0.0.1:%d/v1" % server.server_address[1]
    return server, base


def test_missing_key_fails():
    out = run_verify([], {}, 1)
    assert "PROROUTER_API_KEY is not set" in out


def test_models_listed_and_model_found():
    server, base = start_server()
    try:
        out = run_verify(["--base-url", base], {"PROROUTER_API_KEY": "pro_sk_live_test"}, 0)
    finally:
        server.shutdown()
    assert "2 listed" in out
    assert "found in the model list" in out


def test_unknown_model_returns_3():
    server, base = start_server()
    try:
        out = run_verify(
            ["--base-url", base, "--model", "not-a-real-model"],
            {"PROROUTER_API_KEY": "pro_sk_live_test"},
            3,
        )
    finally:
        server.shutdown()
    assert "not in the public model list" in out


def test_chat_success():
    server, base = start_server()
    try:
        out = run_verify(
            ["--base-url", base, "--chat"], {"PROROUTER_API_KEY": "pro_sk_live_test"}, 0
        )
    finally:
        server.shutdown()
    assert "accepted a chat completion" in out
    assert "total_tokens" in out


def test_auth_rejected_returns_2():
    server, base = start_server()
    Handler.auth_ok = False
    try:
        out = run_verify(["--base-url", base], {"PROROUTER_API_KEY": "bad_key"}, 2)
    finally:
        Handler.auth_ok = True
        server.shutdown()
    assert "HTTP 401" in out