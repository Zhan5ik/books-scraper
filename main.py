from scraper import scrape_all_books
from exporter import save_to_csv


def main():

    # max_pages=None -> scrape all available pages
    # max_pages=5 -> scrape only the first 5 pages

    books = scrape_all_books(max_pages=10)

    print(f"Total books collected: {len(books)}")

    save_to_csv(books)


if __name__ == "__main__":
    main()