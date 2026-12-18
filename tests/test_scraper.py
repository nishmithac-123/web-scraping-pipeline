import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scraper"))

from scraper import extract_books


def test_extract_books():
    html = """
    <article class="product_pod">
        <p class="star-rating Three"></p>
        <h3>
            <a href="book.html" title="Test Book">Test Book</a>
        </h3>
        <p class="price_color">£25.00</p>
        <p class="availability">In stock</p>
    </article>
    """

    books = extract_books(html)

    assert len(books) == 1
    assert books[0]["title"] == "Test Book"
    assert books[0]["price"] == "£25.00"
    assert "In stock" in books[0]["availability"]
    assert books[0]["rating"] == "Three"


def test_extract_books_empty_page():
    html = "<html><body></body></html>"

    books = extract_books(html)

    assert books == []