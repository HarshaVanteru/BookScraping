import pytest
from scraper.parser import (
    rating_to_number,
    parse_listing_page,
    parse_detail_page,
)


# ---------------------------------
# Test rating conversion
# ---------------------------------
def test_rating_to_number():
    assert rating_to_number("One") == 1
    assert rating_to_number("Two") == 2
    assert rating_to_number("Three") == 3
    assert rating_to_number("Four") == 4
    assert rating_to_number("Five") == 5
    assert rating_to_number("Unknown") == 0


# ---------------------------------
# Test listing parser
# ---------------------------------
def test_parse_listing_page_basic():
    html = """
    <html>
      <article class="product_pod">
        <img alt="Test Book"/>
        <p class="star-rating Three"></p>
        <p class="price_color">£51.77</p>
        <p class="availability">In stock</p>
        <h3><a href="../test-book.html">Test</a></h3>
      </article>
    </html>
    """

    books = parse_listing_page(html)

    assert len(books) == 1
    book = books[0]

    assert book["title"] == "Test Book"
    assert book["price"] == 51.77
    assert book["availability"] == 1
    assert book["rating"] == 3
    assert "test-book.html" in book["product_url"]


# ---------------------------------
# Test detail parser
# ---------------------------------
def test_parse_detail_page_basic():
    html = """
    <html>
      <ul class="breadcrumb">
        <li><a>Home</a></li>
        <li><a>Books</a></li>
        <li class="active">Travel</li>
      </ul>

      <table class="table table-striped">
        <tr>
          <th>UPC</th>
          <td>a12345</td>
        </tr>
      </table>

      <div id="product_description"></div>
      <p>This is a test description.</p>
    </html>
    """

    data = parse_detail_page(html)

    assert data["upc"] == "a12345"
    assert data["category"] == "Travel"
    assert data["description"] == "This is a test description."