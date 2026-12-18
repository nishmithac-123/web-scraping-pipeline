# Book Data Scraper – Automated ETL Pipeline

## Project Overview
This project is an automated web scraping pipeline developed using Python. It extracts book information from Books to Scrape and stores the collected data in CSV and JSON formats. It also generates an analytical summary report.

## Technologies Used
- Python
- Requests
- BeautifulSoup
- Pandas
- CSV
- JSON
- Pytest

## Features
- Scrapes book information from 50 web pages.
- Extracts book titles, prices, availability, and ratings.
- Uses custom HTTP headers.
- Implements retry logic for failed requests.
- Includes rate limiting to avoid excessive requests.
- Exports data into CSV and JSON files.
- Generates automated summary statistics.
- Includes automated unit tests.

## Project Structure
```text
web_scraping_pipeline/
├── scraper/
│   ├── scraper.py
│   ├── data_export.py
│   └── report_generator.py
├── data/
│   ├── books.csv
│   └── books.json
├── reports/
│   └── summary_report.txt
├── tests/
│   └── test_scraper.py
├── requirements.txt
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/nishmithac-123/web-scraping-pipeline.git
```

Install the required libraries:

```bash
pip install -r requirements.txt
```

## Run the Project

```bash
python scraper/scraper.py
```

## Run Tests

```bash
python -m pytest -v
```

## Output Files
- `data/books.csv` – Extracted book information in CSV format.
- `data/books.json` – Extracted book information in JSON format.
- `reports/summary_report.txt` – Analytical summary report.

## Data Source
https://books.toscrape.com/

## Expected Result
The pipeline extracts up to 1,000 book records and generates structured datasets and an automated summary report.