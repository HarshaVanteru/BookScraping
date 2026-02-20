import argparse
import sys
from pathlib import Path

from scraper.crawler import crawl_books
from scraper.storage import save_to_csv, save_to_sqlite


def parse_args():
    parser = argparse.ArgumentParser(
        description="Books to Scrape - Production Web Scraper"
    )
    parser.add_argument(
        "--out",
        type=str,
        default="./data",
        help="Output directory for CSV and SQLite files",
    )
    return parser.parse_args()


def main():
    args = parse_args()
    out_dir = args.out

    print("[INFO] Starting full catalog crawl...")

    try:
        books = crawl_books()

        if not books:
            print("[WARN] No books collected.")
            sys.exit(1)

        save_to_csv(books, out_dir)
        save_to_sqlite(books, out_dir)

        print("[SUCCESS] Scraping pipeline completed.")

    except KeyboardInterrupt:
        print("\n[INFO] Interrupted by user.")
        sys.exit(1)

    except Exception as e:
        print(f"[ERROR] Unexpected failure: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()