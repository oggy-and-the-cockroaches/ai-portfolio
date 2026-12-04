from __future__ import annotations

import json
import os
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any
from urllib.parse import parse_qs, urlparse

from ai import genai
from portfolio_engine import THEMES, generate_portfolio

BASE_DIR = Path(__file__).resolve().parent
TEMPLATES_DIR = BASE_DIR / "templates"
ASSETS_DIR = BASE_DIR / "assets"


def _parse_form_or_json(
    content_type: str, raw_body: bytes, form_getter: Any = None
) -> dict[str, Any]:
    """Parse either JSON payload or standard HTML form fields into a normalized dict."""
    if "application/json" in (content_type or "").lower():
        data = json.loads(raw_body.decode("utf-8") or "{}")
        return data if isinstance(data, dict) else {}

    if form_getter is not None:
        names = form_getter("project_name[]")
        descs = form_getter("project_desc[]")
        techs = form_getter("project_tech[]")
        urls = form_getter("project_url[]")
        repos = form_getter("project_repo[]")
        projects = []
        for idx, pname in enumerate(names):
            if pname and pname.strip():
                projects.append(
                    {
                        "name": pname,
                        "description": descs[idx] if idx < len(descs) else "",
                        "tech": techs[idx] if idx < len(techs) else "",
                        "url": urls[idx] if idx < len(urls) else "",
                        "repo": repos[idx] if idx < len(repos) else "",
                    }
                )
        return {
            "name": (form_getter("name") or [""])[0],
            "title": (form_getter("title") or [""])[0],
            "tagline": (form_getter("tagline") or [""])[0],
            "location": (form_getter("location") or [""])[0],
            "availability": (form_getter("availability") or [""])[0],
            "about": (form_getter("about") or [""])[0],
            "skills": (form_getter("skills") or [""])[0],
            "theme": (form_getter("theme") or ["obsidian"])[0],
            "accent": (form_getter("accent") or [""])[0],
            "use_ai": (form_getter("use_ai") or ["true"])[0].lower() != "false",
            "contact": {
                "email": (form_getter("email") or [""])[0],
                "linkedin": (form_getter("linkedin") or [""])[0],
                "github": (form_getter("github") or [""])[0],
                "website": (form_getter("website") or [""])[0],
                "twitter": (form_getter("twitter") or [""])[0],
            },
            "projects": projects,
        }

    parsed = parse_qs(raw_body.decode("utf-8"), keep_blank_values=True)
    return _parse_form_or_json("application/x-www-form-urlencoded", b"", parsed.get)


def handle_generate_payload(payload: dict[str, Any]) -> tuple[dict[str, Any], int]:
    """Validate and generate portfolio HTML from parsed request payload."""
    name = str(payload.get("name") or "").strip()
    if not name:
        return {"success": False, "error": "Please provide your full name."}, 400

    use_ai = bool(payload.get("use_ai", True))
    result = generate_portfolio(payload, use_ai=use_ai)
    return result, 200


try:
    from flask import Flask, jsonify, render_template, request, send_from_directory

    app = Flask(__name__)

    @app.route("/")
    def index():
        return render_template("landing.html")

    @app.route("/builder")
    def builder():
        return render_template("builder.html")

    @app.route("/assets/<path:filename>")
    def serve_assets(filename: str):
        return send_from_directory(ASSETS_DIR, filename)

    @app.route("/health")
    def health():
        client = genai()
        return jsonify(
            {
                "status": "ok",
                "ai_configured": client.is_configured,
                "model": client.model,
                "themes": list(THEMES.keys()),
            }
        )

    @app.route("/generate", methods=["POST"])
    @app.route("/api/generate", methods=["POST"])
    def generate():
        try:
            if request.is_json:
                payload = request.get_json(silent=True) or {}
            else:
                payload = _parse_form_or_json(
                    request.content_type or "",
                    b"",
                    request.form.getlist,
                )
            body, status = handle_generate_payload(payload)
            return jsonify(body), status
        except Exception as exc:
            return jsonify({"success": False, "error": f"Unexpected error: {exc}"}), 500

    HAS_FLASK = True

except ModuleNotFoundError:
    HAS_FLASK = False
    app = None  # type: ignore[assignment]


class _FallbackHandler(BaseHTTPRequestHandler):
    """Zero-dependency HTTP server fallback when Flask is not installed."""

    def _send_bytes(self, content: bytes, content_type: str, status: int = 200) -> None:
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(content)))
        self.end_headers()
        self.wfile.write(content)

    def _send_json(self, data: dict[str, Any], status: int = 200) -> None:
        self._send_bytes(
            json.dumps(data).encode("utf-8"),
            "application/json; charset=utf-8",
            status=status,
        )

    def do_GET(self) -> None:  # noqa: N802
        path = urlparse(self.path).path
        if path == "/":
            file_path = TEMPLATES_DIR / "landing.html"
            if file_path.exists():
                self._send_bytes(file_path.read_bytes(), "text/html; charset=utf-8")
                return
        elif path == "/builder":
            file_path = TEMPLATES_DIR / "builder.html"
            if file_path.exists():
                self._send_bytes(file_path.read_bytes(), "text/html; charset=utf-8")
                return
        elif path.startswith("/assets/"):
            rel = path[len("/assets/") :]
            target = (ASSETS_DIR / rel).resolve()
            if target.is_file() and ASSETS_DIR.resolve() in target.parents:
                ctype = "application/javascript" if target.suffix == ".js" else "text/css"
                self._send_bytes(target.read_bytes(), f"{ctype}; charset=utf-8")
                return
        elif path == "/health":
            client = genai()
            self._send_json(
                {
                    "status": "ok",
                    "ai_configured": client.is_configured,
                    "model": client.model,
                    "themes": list(THEMES.keys()),
                }
            )
            return

        self._send_json({"error": "Not found"}, status=HTTPStatus.NOT_FOUND)

    def do_POST(self) -> None:  # noqa: N802
        path = urlparse(self.path).path
        if path not in ("/generate", "/api/generate"):
            self._send_json({"error": "Not found"}, status=HTTPStatus.NOT_FOUND)
            return

        length = int(self.headers.get("Content-Length", "0") or "0")
        raw_body = self.rfile.read(length)
        content_type = self.headers.get("Content-Type", "")
        try:
            payload = _parse_form_or_json(content_type, raw_body)
            body, status = handle_generate_payload(payload)
            self._send_json(body, status=status)
        except Exception as exc:
            self._send_json({"success": False, "error": f"Unexpected error: {exc}"}, status=500)


def run_server(host: str = "127.0.0.1", port: int = 5001) -> None:
    if HAS_FLASK and app is not None:
        app.run(host=host, port=port, debug=os.getenv("FLASK_DEBUG", "false").lower() == "true")
    else:
        server = ThreadingHTTPServer((host, port), _FallbackHandler)
        print(f"Serving AI Portfolio Studio on http://{host}:{port} (stdlib fallback)")
        server.serve_forever()


if __name__ == "__main__":
    port = int(os.getenv("PORT", "5001"))
    run_server(port=port)
