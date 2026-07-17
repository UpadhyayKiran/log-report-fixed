import json
from pathlib import Path


def load_report():
    with Path("/app/report.json").open() as report:
        return json.load(report)


def test_total_requests():
    """Verifies instruction.md criterion: total_requests is the number of non-empty log entries."""
    assert load_report()["total_requests"] == 6


def test_unique_ips():
    """Verifies instruction.md criterion: unique_ips is the number of distinct client IP addresses."""
    assert load_report()["unique_ips"] == 3


def test_top_path():
    """Verifies instruction.md criterion: top_path is the request path that occurs most often."""
    assert load_report()["top_path"] == "/index.html"
