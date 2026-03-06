import pytest
from fetch_utils import fetch_size


@pytest.mark.asyncio
async def test_fetch_example():

    result = await fetch_size("https://example.com")

    assert "url" in result
    assert "status_code" in result
    assert "content_length" in result
    assert "error" in result