from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from ai import extract_json_payload, genai
from app import handle_generate_payload
from portfolio_engine import build_final_query, generate_portfolio, normalize_details, render_offline_portfolio


def test_extract_json_payload_handles_fences_and_inner_backticks() -> None:
    raw = '```json\n{"info": null, "code": "<html><body>```code```</body></html>"}\n```'
    parsed = extract_json_payload(raw)
    assert parsed is not None
    assert parsed["info"] is None
    assert "```code```" in parsed["code"]


def test_extract_json_payload_handles_surrounding_text() -> None:
    raw = 'Here is your JSON:\n{"info": null, "code": "<!DOCTYPE html><h1>Hi</h1>"}\nDone!'
    parsed = extract_json_payload(raw)
    assert parsed is not None
    assert parsed["code"] == "<!DOCTYPE html><h1>Hi</h1>"


def test_normalize_details_and_xss_escaping() -> None:
    details = normalize_details(
        {
            "name": "<script>alert(1)</script>",
            "title": "Engineer",
            "theme": "unknown_theme",
            "accent": "not-a-color",
            "skills": "Python, FastAPI",
            "contact": {"email": "a@b.com", "github": "github.com/test"},
            "projects": [{"name": "Proj", "description": "<b>Desc</b>", "tech": "Py", "url": "example.com"}],
        }
    )
    assert details["theme"] == "obsidian"
    assert details["accent"] == "#38bdf8"
    assert details["contact"]["github"] == "https://github.com/test"

    html_out = render_offline_portfolio(details)
    assert "<script>alert(1)</script>" not in html_out
    assert "&lt;script&gt;alert(1)&lt;/script&gt;" in html_out
    assert "<b>Desc</b>" not in html_out


def test_generate_portfolio_falls_back_gracefully_without_key(monkeypatch) -> None:
    monkeypatch.delenv("GEMINI_API", raising=False)
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    result = generate_portfolio({"name": "Ada Lovelace", "title": "Mathematician"}, use_ai=True)
    assert result["success"] is True
    assert result["mode"] == "studio"
    assert "Ada Lovelace" in result["html_code"]


def test_handle_generate_payload_validation(monkeypatch) -> None:
    monkeypatch.delenv("GEMINI_API", raising=False)
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)

    err_body, err_status = handle_generate_payload({"name": ""})
    assert err_status == 400
    assert err_body["success"] is False

    ok_body, ok_status = handle_generate_payload({"name": "Grace Hopper", "title": "Rear Admiral"})
    assert ok_status == 200
    assert ok_body["success"] is True
    assert "Grace Hopper" in ok_body["html_code"]


def test_build_final_query_contains_projects() -> None:
    q = build_final_query(
        {
            "name": "Test User",
            "title": "Dev",
            "projects": [{"name": "Alpha", "description": "Desc", "tech": "Python"}],
        }
    )
    assert "Test User" in q
    assert "Alpha" in q


def test_genai_missing_key(monkeypatch) -> None:
    monkeypatch.delenv("GEMINI_API", raising=False)
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    client = genai()
    assert client.is_configured is False
    assert client.ai("hello") is None
    assert client.last_error is not None
