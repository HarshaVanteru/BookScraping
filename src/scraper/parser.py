from bs4 import BeautifulSoup
from typing import List, Dict, Optional

BASE_URL = "https://books.toscrape.com"


# -----------------------------
# Rating converter
# -----------------------------
def rating_to_number(rating_class: str) -> int:
    """Convert rating text to number."""
    mapping = {
        "One": 1,
        "Two": 2,
        "Three": 3,
        "Four": 4,
        "Five": 5,
    }
    return mapping.get(rating_class, 0)


# -----------------------------
# Parse listing page
# -----------------------------
def parse_listing_page(html: str) -> List[Dict]:
    """Extract book summaries from listing page."""
    soup = BeautifulSoup(html, "html.parser")
    books = []

    articles = soup.find_all("article", class_="product_pod")

    for article in articles:
        # title
        img = article.find("img")
        title = img["alt"].strip() if img else ""

        # rating
        rating_tag = article.find("p", class_="star-rating")
        rating_text = rating_tag["class"][1] if rating_tag else ""
        rating = rating_to_number(rating_text)


        product = article.find("div", class_="product_price")
        price = product.find("p", class_="price_color").text

        price = float(price[2:])

        # availability
        avail_tag = article.find("p", class_="availability")
        availability = 1 if avail_tag and "In stock" in avail_tag.text else 0

        # product URL
        link_tag = article.find("h3").find("a")
        rel_url = link_tag["href"] if link_tag else ""
        product_url = BASE_URL + "/catalogue/" + rel_url.replace("../", "")

        books.append(
            {
                "title": title,
                "price": price,
                "availability": availability,
                "rating": rating,
                "product_url": product_url,
            }
        )

    return books


# -----------------------------
# Parse detail page
# -----------------------------
def parse_detail_page(html: str) -> Dict:
    """Extract detailed book information."""
    soup = BeautifulSoup(html, "html.parser")

    # UPC
    upc = ""
    table = soup.find("table", class_="table table-striped")
    if table:
        rows = table.find_all("tr")
        for row in rows:
            header = row.find("th").text.strip()
            if header == "UPC":
                upc = row.find("td").text.strip()
                break

    # category
    category = ""
    breadcrumb = soup.find("ul", class_="breadcrumb")
    if breadcrumb:
        items = breadcrumb.find_all("li")
        if len(items) >= 3:
            category = items[2].text.strip()

    # description
    description = ""
    desc_header = soup.find("div", id="product_description")
    if desc_header:
        desc_para = desc_header.find_next_sibling("p")
        if desc_para:
            description = desc_para.text.strip()

    return {
        "upc": upc,
        "category": category,
        "description": description,
    }