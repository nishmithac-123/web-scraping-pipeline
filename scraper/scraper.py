import requests
from bs4 import BeautifulSoup
import time
import pandas as pd
import re
import csv
import json
from pathlib import Path


BASE_URL = "https://books.toscrape.com/catalogue/page-{}.html"

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
}

MAX_RETRIES = 3


def fetch_website(url):
    """Fetch website with retry logic."""

    for attempt in range(1, MAX_RETRIES + 1):
        try:
            response = requests.get(
                url,
                headers=HEADERS,
                timeout=15
            )
            response.raise_for_status()
            return response.text

        except requests.RequestException as error:
            print(f"Attempt {attempt} failed: {error}")

            if attempt < MAX_RETRIES:
                time.sleep(2)

    print(f"Failed to retrieve: {url}")
    return None


def extract_books(html):
    """Extract book details from HTML."""

    soup = BeautifulSoup(html, "html.parser")
    books = []

    for book in soup.select("article.product_pod"):
        books.append({
            "title": book.h3.a["title"],
            "price": book.select_one(".price_color").text.strip(),
            "availability": book.select_one(".availability").text.strip(),
            "rating": book.select_one(".star-rating")["class"][1]
        })

    return books


def scrape_all_pages():
    """Scrape all 50 pages."""

    all_books = []

    for page in range(1, 51):
        url = BASE_URL.format(page)

        print(f"Scraping page {page}...")

        html = fetch_website(url)

        if html:
            books = extract_books(html)
            all_books.extend(books)
            print(f"Extracted {len(books)} books.")
        else:
            print(f"Skipping page {page}.")

        time.sleep(1)

    return all_books


def save_to_csv(books):
    """Save books into CSV."""

    Path("data").mkdir(exist_ok=True)

    with open("data/books.csv", "w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["title", "price", "availability", "rating"]
        )
        writer.writeheader()
        writer.writerows(books)

    print("CSV file saved successfully: data/books.csv")


def save_to_json(books):
    """Save books into JSON."""

    with open("data/books.json", "w", encoding="utf-8") as file:
        json.dump(books, file, indent=4, ensure_ascii=False)

    print("JSON file saved successfully: data/books.json")


def generate_report():
    """Generate analytical summary report."""

    df = pd.read_csv("data/books.csv")

    df["price_numeric"] = df["price"].astype(str).apply(
        lambda price: float(re.sub(r"[^0-9.]", "", price))
    )

    report = f"""
BOOK DATA SCRAPING - SUMMARY REPORT
===================================

Total Books Scraped: {len(df)}

PRICE ANALYSIS
--------------
Average Price: £{df['price_numeric'].mean():.2f}
Minimum Price: £{df['price_numeric'].min():.2f}
Maximum Price: £{df['price_numeric'].max():.2f}

RATING DISTRIBUTION
------------------
{df['rating'].value_counts().to_string()}

AVAILABILITY DETAILS
--------------------
{df['availability'].value_counts().to_string()}
"""

    Path("reports").mkdir(exist_ok=True)

    with open("reports/summary_report.txt", "w", encoding="utf-8") as file:
        file.write(report)

    print("\nSummary report generated successfully!")
    print("Report saved at: reports/summary_report.txt")


def main():
    books = scrape_all_pages()

    print("\nScraping completed!")
    print(f"Total books extracted: {len(books)}")

    if books:
        save_to_csv(books)
        save_to_json(books)
        generate_report()

        print("\nData export and report generation completed successfully!")
    else:
        print("No books were extracted. Report was not generated.")


if __name__ == "__main__":
    main()