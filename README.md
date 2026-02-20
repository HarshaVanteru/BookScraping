📚 Books to Scrape — Production Web Scraper

A production-grade web scraper that crawls the entire Books to Scrape catalog and produces a clean, structured, and queryable dataset in both CSV and SQLite formats. The scraper is designed with robustness, modular architecture, and production best practices in mind.

✅ Features
🔎 Complete Catalog Crawling

Automatically discovers and crawls all paginated listing pages

Collects every available book in the catalog (~1000 books)

Handles pagination dynamically without hardcoding page counts

📄 Listing Page Extraction

Extracts the following fields from each book card:

Title – Book name from image alt text

Price – Converted to float after cleaning currency symbol

Availability – Normalized to binary (1 = In stock, 0 = Out of stock)

Rating – Converted from text (One–Five) to numeric scale (1–5)

Product URL – Absolute URL to the book detail page

📘 Detail Page Extraction

Visits each product page to collect enriched metadata:

UPC – Unique product identifier

Category – Book category from breadcrumb navigation

Description – Full product description (handled safely if missing)

🛡 Reliability & Robustness

Retry mechanism with exponential backoff for failed requests

Configurable polite rate limiting between requests

Graceful handling of missing or malformed HTML fields

Safe float conversion for price parsing

Non-crashing design for partial failures

🧹 Data Quality

Deduplication using UPC and product URL

Consistent schema across CSV and SQLite outputs

Clean text normalization and whitespace handling

UTF-8 safe output writing

⚙️ CLI Support

The scraper can be executed via command line:

python -m scraper --out ./data

Configurable output directory

Clear runtime logging

Proper exit codes on failure

🧪 Test Coverage

Unit tests implemented using pytest

Parser functions tested independently

Ensures stability of HTML extraction logic

📦 Output Formats

The pipeline generates:

books.csv — flat file for quick analysis

books.sqlite — structured database for querying

SQLite table includes:

id (PK)

title

price

availability

rating

product_url (unique)

upc

category

description