import json
import os

def load_report():
    with open("/app/report.json") as f:
        return json.load(f)

def test_report_json_file():
    """Success criterion 1: Write the JSON report to /app/report.json containing total_requests, unique_ips, and top_path."""
    assert os.path.exists("/app/report.json")
    data = load_report()
    assert "total_requests" in data
    assert "unique_ips" in data
    assert "top_path" in data

def test_total_requests():
    """Success criterion 2: Count the total number of request entries in /app/access.log."""
    assert load_report()["total_requests"] == 6

def test_unique_ips():
    """Success criterion 3: Count the number of unique client IP addresses in /app/access.log."""
    assert load_report()["unique_ips"] == 3

def test_top_path():
    """Success criterion 4: Determine the most frequently requested request path in /app/access.log."""
    assert load_report()["top_path"] == "/index.html"