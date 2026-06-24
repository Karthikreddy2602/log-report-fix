import json
from pathlib import Path


def test_report_exists():
    assert Path("/app/report.json").exists(), "no report.json found"


def test_report_contents():
    with open("/app/report.json") as f:
        data = json.load(f)

    assert data["total_requests"] == 6
    assert data["unique_ips"] == 3
    assert data["top_path"] == "/index.html"
