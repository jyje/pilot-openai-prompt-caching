import pytest

import report


def test_dummy(monkeypatch):
    monkeypatch.setenv("OPENAI_API_KEY", "DUMMY_REPLACE_ME")
    with pytest.raises(ValueError, match="placeholder"):
        report.run(1, "live")


def test_estimate():
    if report.MODEL.startswith("text-embedding"):
        assert report.usage(1000)["estimated_usd"] == pytest.approx(0.00002)
    else:
        assert report.usage(1000, 200, 10, writes=100)["estimated_usd"] == pytest.approx(0.0000895)
        assert report.usage(1000, batch=True)["estimated_usd"] == pytest.approx(0.00005)


def test_comparison():
    from unittest.mock import Mock

    client = Mock()
    response = client.responses.create.return_value
    response.output_text = "zone-3"
    response.usage.input_tokens = 2100
    response.usage.input_tokens_details.cached_tokens = 1024
    response.usage.input_tokens_details.cache_write_tokens = 128
    response.usage.output_tokens = 3
    rows = report.execute(2, client, "live", "")["rows"]
    assert len(rows) == 6
    assert rows[0]["group"] != rows[-1]["group"]
    assert rows[0]["cache_write_tokens"] == 128
    assert rows[0]["seconds"] >= 0
