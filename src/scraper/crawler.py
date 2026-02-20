from typing import List, Dict, Set
from urllib.parse import urljoin

from scraper.utils import safe_request
from scraper.parser import parse_listing_page, parse_detail_page

BASE_URL = "https://books.toscrape.com/"


# ---------------------------------
# Get total number of pages
# ---------------------------------
def get_total_pages() -> int:
    url = urljoin(BASE_URL, "catalogue/page-1.html")
    response = safe_request(url)
    if not response:
        return 0

    from bs4 import BeautifulSoup

    soup = BeautifulSoup(response.text, "html.parser")
    pager = soup.find("li", class_="current")

    if not pager:
        return 1

    # example text: "Page 1 of 50"
    text = pager.text.strip().split()
    return int(text[-1])


# ---------------------------------
# Main crawl function
# ---------------------------------
def crawl_books() -> List[Dict]:
    all_books: List[Dict] = []
    seen_upc: Set[str] = set()

    total_pages = get_total_pages()
    print(f"[INFO] Total pages found: {total_pages}")

    for page in range(1, total_pages + 1):
        page_url = urljoin(BASE_URL, f"catalogue/page-{page}.html")
        print(f"[INFO] Crawling page {page}")

        response = safe_request(page_url)
        if not response:
            continue

        summaries = parse_listing_page(response.text)

        for book in summaries:
            detail_resp = safe_request(book["product_url"])
            if not detail_resp:
                continue

            details = parse_detail_page(detail_resp.text)

            # merge dictionaries
            book.update(details)

            upc = book.get("upc", "")

            # deduplication
            if upc and upc in seen_upc:
                continue

            if upc:
                seen_upc.add(upc)

            all_books.append(book)

    print(f"[INFO] Total books collected: {len(all_books)}")
    return all_books