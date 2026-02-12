import requests
from tenacity import retry, stop_after_attempt, wait_fixed, retry_if_exception_type

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0.0.0 Safari/537.36"
    ),
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.9",
    "Connection": "keep-alive",
}


class FetchError(Exception):
    pass


@retry(
    stop=stop_after_attempt(3),
    wait=wait_fixed(2),
    retry=retry_if_exception_type(FetchError),
)
def fetch_webpage(url: str) -> str:
    try:
        response = requests.get(
            url,
            headers=HEADERS,
            timeout=10,
        )

        # Explicit handling
        if response.status_code == 403:
            raise FetchError("403 Forbidden: Request blocked by site")

        response.raise_for_status()
        return response.text

    except requests.RequestException as e:
        raise FetchError(str(e))
