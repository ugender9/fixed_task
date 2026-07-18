import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")

# Ground truth for the fixed /app/access.log shipped with this task:
#   192.168.0.1 GET /index.html   (1)
#   192.168.0.2 GET /about.html   (1)
#   192.168.0.1 GET /index.html   (2)
#   10.0.0.5    POST /api/login   (1)
#   192.168.0.2 GET /index.html   (3)
#   10.0.0.5    GET /about.html   (2)
# total_requests = 6
# unique_ips     = {192.168.0.1, 192.168.0.2, 10.0.0.5} = 3
# top_path       = /index.html (3 hits, beats /about.html's 2 and /api/login's 1)
EXPECTED_TOTAL_REQUESTS = 6
EXPECTED_UNIQUE_IPS = 3
EXPECTED_TOP_PATH = "/index.html"


def _load_report():
    assert REPORT_PATH.exists(), f"{REPORT_PATH} not found"
    assert REPORT_PATH.stat().st_size > 0, f"{REPORT_PATH} is empty"
    with open(REPORT_PATH) as f:
        return json.load(f)


def test_report_is_json_object():
    """report.json parses as a JSON object (not a list, string, etc.)."""
    data = _load_report()
    assert isinstance(data, dict), "report.json must contain a JSON object"


def test_report_has_required_keys():
    """report.json has all three required fields."""
    data = _load_report()
    for key in ("total_requests", "unique_ips", "top_path"):
        assert key in data, f"missing required key: {key}"


def test_total_requests_correct():
    """total_requests matches the true number of log lines."""
    data = _load_report()
    assert data["total_requests"] == EXPECTED_TOTAL_REQUESTS, (
        f"expected total_requests={EXPECTED_TOTAL_REQUESTS}, "
        f"got {data.get('total_requests')!r}"
    )


def test_unique_ips_correct():
    """unique_ips matches the true number of distinct client IPs."""
    data = _load_report()
    assert data["unique_ips"] == EXPECTED_UNIQUE_IPS, (
        f"expected unique_ips={EXPECTED_UNIQUE_IPS}, got {data.get('unique_ips')!r}"
    )


def test_top_path_correct():
    """top_path matches the most frequently requested path."""
    data = _load_report()
    assert data["top_path"] == EXPECTED_TOP_PATH, (
        f"expected top_path={EXPECTED_TOP_PATH!r}, got {data.get('top_path')!r}"
    )
