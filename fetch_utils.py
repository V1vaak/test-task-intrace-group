import httpx


async def fetch_size(url: str) -> dict:

    result = {
        "url": url,
        "status_code": None,
        "content_length": 0,
        "error": None
    }

    try:
        async with httpx.AsyncClient(
            timeout=15,
            follow_redirects=True
        ) as client:

            response = await client.get(url)

            result["status_code"] = response.status_code

            if response.status_code >= 400:
                result["error"] = f"http error {response.status_code}"
                return result

            content = response.content
            result["content_length"] = len(content)

    except httpx.RequestError as e:
        result["error"] = str(e)

    except Exception as e:
        result["error"] = str(e)

    return result