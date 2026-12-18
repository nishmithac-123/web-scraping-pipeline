import pandas as pd
import re
from pathlib import Path


def generate_report():

    file_path = Path("data/books.csv")

    df = pd.read_csv(file_path)

    # Convert book prices into numeric values
    df["price_numeric"] = df["price"].astype(str).apply(
        lambda price: float(re.sub(r"[^0-9.]", "", price))
    )

    total_books = len(df)
    average_price = df["price_numeric"].mean()
    minimum_price = df["price_numeric"].min()
    maximum_price = df["price_numeric"].max()

    rating_counts = df["rating"].value_counts()
    availability_counts = df["availability"].value_counts()

    report = f"""
BOOK DATA SCRAPING - SUMMARY REPORT
===================================

Total Books Scraped: {total_books}

PRICE ANALYSIS
--------------
Average Price: £{average_price:.2f}
Minimum Price: £{minimum_price:.2f}
Maximum Price: £{maximum_price:.2f}

RATING DISTRIBUTION
------------------
{rating_counts.to_string()}

AVAILABILITY DETAILS
--------------------
{availability_counts.to_string()}
"""

    report_path = Path("reports/summary_report.txt")
    report_path.parent.mkdir(parents=True, exist_ok=True)

    report_path.write_text(report, encoding="utf-8")

    print("\nSummary report generated successfully!")
    print(f"Report saved at: {report_path}")


if __name__ == "__main__":
    generate_report()