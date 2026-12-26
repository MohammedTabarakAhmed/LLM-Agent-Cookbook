import httpx
import pytest

import app


class FakeResponse:
    def __init__(self, status_code=200, payload=None, text=""):
        self.status_code = status_code
        self._payload = payload or {}
        self.text = text
        self.is_error = status_code >= 400

    def json(self):
        return self._payload


def test_clean_input_removes_control_characters_and_checks_length():
    assert app.clean_input("hello\nworld") == "helloworld"
    with pytest.raises(app.InputError, match="non-empty"):
        app.clean_input("\n\t")
    with pytest.raises(app.InputError, match="500 characters"):
        app.clean_input("x" * 501)


def test_calculator_accepts_basic_arithmetic_and_rejects_code():
    assert app.safe_calculate("(12 + 4) / 2") == "8"
    for expression in (
        "__import__('os').system('id')",
        "open('/etc/passwd').read()",
        "lambda: 1",
        "x + 1",
        "2 ** 10000",
    ):
        with pytest.raises(app.InputError):
            app.safe_calculate(expression)


def test_lookup_only_reads_the_bundled_reference(monkeypatch):
    reads = []
    original_read_text = type(app.REFERENCE_FILE).read_text

    def track_read(path, *args, **kwargs):
        reads.append(path)
        return original_read_text(path, *args, **kwargs)

    monkeypatch.setattr(type(app.REFERENCE_FILE), "read_text", track_read)
    result = app.lookup_reference("/etc/passwd")
    assert result == "No matching passage was found in the bundled reference."
    assert reads == [app.REFERENCE_FILE]


def test_session_and_daily_request_limits(monkeypatch):
    monkeypatch.setattr(app, "_counter_day", "")
    monkeypatch.setattr(app, "_counter", 0)
    monkeypatch.setenv("MAX_DAILY_REQUESTS", "200")
    state = {}
    for request in range(10):
        app.record_model_request(state, now=1000 + request)
    with pytest.raises(app.RateLimitError, match="10 model requests per hour"):
        app.record_model_request(state, now=1010)

    monkeypatch.setattr(app, "_counter_day", "")
    monkeypatch.setattr(app, "_counter", 0)
    monkeypatch.setenv("MAX_DAILY_REQUESTS", "1")
    app.record_model_request({}, now=86400)
    with pytest.raises(app.RateLimitError, match="daily request limit"):
        app.record_model_request({}, now=86401)


@pytest.mark.parametrize(
    ("status", "body", "message"),
    [
        (401, "", "invalid, expired, revoked"),
        (403, "", "invalid, expired, revoked"),
        (429, "", "free usage limit"),
        (404, "", "GROQ_MODEL"),
        (400, "model not found", "GROQ_MODEL"),
        (503, "", "temporarily unavailable"),
    ],
)
def test_provider_error_mapping(status, body, message):
    assert message.casefold() in app.provider_error_message(status, body).casefold()


def test_groq_timeout_maps_to_retry_message(monkeypatch):
    monkeypatch.setenv("GROQ_API_KEY", "test-key")

    def timeout(*args, **kwargs):
        raise httpx.TimeoutException("provider details are not shown")

    monkeypatch.setattr(app.httpx, "post", timeout)
    with pytest.raises(app.ProviderError, match="timed out.*Please retry"):
        app.call_groq([], session_state={})


def test_groq_http_errors_are_mapped_without_provider_body(monkeypatch):
    monkeypatch.setenv("GROQ_API_KEY", "test-key")
    monkeypatch.setattr(
        app.httpx,
        "post",
        lambda *args, **kwargs: FakeResponse(401, text="private provider response"),
    )
    with pytest.raises(app.ProviderError, match="invalid, expired, revoked") as error:
        app.call_groq([], session_state={})
    assert "private provider response" not in str(error.value)


def test_demo_kill_switch_makes_no_external_call(monkeypatch):
    monkeypatch.setenv("GROQ_API_KEY", "test-key")
    monkeypatch.setenv("DEMO_ENABLED", "false")
    monkeypatch.setattr(app.httpx, "post", lambda *args, **kwargs: pytest.fail("unexpected network call"))
    with pytest.raises(app.ProviderError, match="demo is paused"):
        app.call_groq([], session_state={})


def test_only_two_read_only_tools_are_exposed():
    names = {tool["function"]["name"] for tool in app.TOOLS}
    assert names == {"calculator", "reference_lookup"}
    assert all("path" not in str(tool).casefold() for tool in app.TOOLS)


def test_agent_trace_contains_tool_io_and_final_check(monkeypatch):
    monkeypatch.setenv("GROQ_API_KEY", "test-key")
    replies = iter(
        [
            {
                "choices": [
                    {
                        "message": {
                            "content": None,
                            "tool_calls": [
                                {
                                    "id": "call-1",
                                    "function": {"name": "calculator", "arguments": '{"expression":"2 + 3"}'},
                                }
                            ],
                        }
                    }
                ]
            },
            {"choices": [{"message": {"content": "The result is 5.", "tool_calls": []}}]},
        ]
    )
    monkeypatch.setattr(app, "call_groq", lambda *args, **kwargs: next(replies))
    answer, trace = app.run_agent("What is 2 + 3?", {})
    assert answer == "The result is 5."
    tool = next(item for item in trace if item["kind"] == "tool")
    assert tool["tool_name"] == "calculator"
    assert tool["input"] == {"expression": "2 + 3"}
    assert tool["output"] == "5"
    assert trace[-1]["title"] == "Answer checks"
