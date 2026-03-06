from url_utils import normalize_url, validate_url


def test_normalize_add_scheme():
    assert normalize_url("example.com") == "https://example.com"


def test_normalize_trim():
    assert normalize_url("  https://a.com  ") == "https://a.com"


def test_validate_good_url():
    ok, _ = validate_url("https://example.com")
    assert ok is True


def test_validate_localhost_blocked():
    ok, _ = validate_url("https://127.0.0.1")
    assert ok is False


def test_validate_scheme_blocked():
    ok, _ = validate_url("ftp://files.com")
    assert ok is False