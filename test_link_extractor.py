from link_extractor import extract_links


def test_relative_to_absolute():

    html = '<a href="/about">About</a>'

    links = extract_links(html, "https://example.com")

    assert links[0]["url"] == "https://example.com/about"


def test_duplicate_removed():

    html = """
    <a href="/a">A</a>
    <a href="/a">A2</a>
    """

    links = extract_links(html, "https://example.com")

    assert len(links) == 1


def test_broken_html():

    html = "<a href='/a'>A"

    links = extract_links(html, "https://example.com")

    assert isinstance(links, list)