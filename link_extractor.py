from bs4 import BeautifulSoup
from urllib.parse import urljoin


def extract_links(html: str, base_url: str) -> list[dict]:
    """
    Extract unique links from HTML.
    """

    if not html:
        return []

    try:
        soup = BeautifulSoup(html, "html.parser")
    except Exception:
        return []

    results = []
    seen = set()

    for a in soup.find_all("a", href=True):

        href = a.get("href")

        if not href or href == "#":
            continue

        absolute_url = urljoin(base_url, href)

        if absolute_url in seen:
            continue

        text = a.get_text(" ", strip=True)
        text = " ".join(text.split())

        results.append(
            {
                "url": absolute_url,
                "text": text or ""
            }
        )

        seen.add(absolute_url)

    return results