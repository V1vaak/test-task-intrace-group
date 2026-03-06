from urllib.parse import urlparse


def normalize_url(url: str) -> str:
    """
    Normalize URL:
    - trim spaces
    - add https:// if scheme missing

    For empty string or None return empty string.
    Reason: function acts as normalizer and should not raise errors for missing values.
    """

    if not url:
        return ""

    url = url.strip()

    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    return url


def validate_url(url: str) -> tuple[bool, str]:
    """
    Validate URL for safe request usage.
    """

    if not url:
        return False, "empty url"

    if len(url) > 2048:
        return False, "url too long"

    try:
        parsed = urlparse(url)
    except Exception:
        return False, "invalid url format"

    if parsed.scheme not in ("http", "https"):
        return False, "unsupported scheme"

    if not parsed.netloc:
        return False, "missing host"

    host = parsed.netloc.split(":")[0]

    forbidden_hosts = {"localhost", "127.0.0.1", "0.0.0.0"}

    if host in forbidden_hosts:
        return False, "forbidden host"

    return True, ""