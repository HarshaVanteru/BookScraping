import time
import requests
from typing import Optional

DEFAULT_HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0 Safari/537.36"
    )
}


def safe_request(
    url: str,
    retries: int = 3,
    backoff: float = 1.0,
    timeout: int = 10,
    delay: float = 1.0,
) -> Optional[requests.Response]:
    """
    Make HTTP request with retry, exponential backoff, and polite delay.
    Returns Response or None if all retries fail.
    """

    for attempt in range(1, retries + 1):
        try:
            response = requests.get(url, headers=DEFAULT_HEADERS, timeout=timeout)

            if response.status_code == 200:
                # polite rate limiting
                time.sleep(delay)
                return response

            else:
                print(f"[WARN] Status {response.status_code} for {url}")

        except requests.RequestException as e:
            print(f"[ERROR] Attempt {attempt} failed for {url}: {e}")

        # exponential backoff
        sleep_time = backoff * (2 ** (attempt - 1))
        time.sleep(sleep_time)

    print(f"[FAIL] All retries failed for {url}")
    return None